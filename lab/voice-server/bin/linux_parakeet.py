"""OpenAI-compatible Pocket transcription using Parakeet TDT v3 on Linux, CPU or NVIDIA GPU."""
import argparse
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryFile
import threading

from fastapi import File, Form, HTTPException, UploadFile
from fastapi.responses import PlainTextResponse, Response
import numpy as np
import sherpa_onnx
import uvicorn

from transcription_app import create_app

MODEL = 'parakeet-tdt-0.6b-v3'
SAMPLE_RATE = 16000
CHUNK_SAMPLES = 30 * SAMPLE_RATE
SUPPORTED_MODELS = {
    'whisper-1', 'gpt-4o-mini-transcribe', 'gpt-4o-transcribe',
    'mlx-community/parakeet-tdt-0.6b-v3', MODEL,
}


def require_cuda():
    # sherpa-onnx only logs a warning and runs on the CPU when CUDA cannot load.
    loaded = Path('/proc/self/maps').read_text()
    if 'libonnxruntime_providers_cuda' not in loaded or 'libcudnn' not in loaded:
        raise RuntimeError('CUDA was requested but Parakeet loaded on the CPU.')


def build_app(model_directory: Path, threads: int, provider: str = 'cpu', precision: str = 'int8'):
    suffix = '.int8.onnx' if precision == 'int8' else '.onnx'
    recognizer = sherpa_onnx.OfflineRecognizer.from_transducer(
        encoder=str(model_directory / f'encoder{suffix}'),
        decoder=str(model_directory / f'decoder{suffix}'),
        joiner=str(model_directory / f'joiner{suffix}'),
        tokens=str(model_directory / 'tokens.txt'),
        num_threads=threads,
        model_type='nemo_transducer',
        provider=provider,
    )
    if provider == 'cuda':
        # The first runs on a GPU are slow; take that cost before serving.
        for seconds in (3, 30, 3):
            stream = recognizer.create_stream()
            stream.accept_waveform(SAMPLE_RATE, np.zeros(seconds * SAMPLE_RATE, dtype=np.float32))
            recognizer.decode_stream(stream)
        require_cuda()
    decode_lock = threading.Lock()

    def transcribe(
        file: UploadFile = File(...),
        model: str = Form('whisper-1'),
        response_format: str = Form('json'),
    ):
        if model not in SUPPORTED_MODELS:
            raise HTTPException(422, 'Use a supported transcription model.')
        segments = []
        sample_count = 0
        with TemporaryFile() as decoded:
            file.file.seek(0)
            try:
                subprocess.run(
                    ['ffmpeg', '-nostdin', '-loglevel', 'error', '-protocol_whitelist', 'fd,pipe',
                     '-fd', '0', '-i', 'fd:', '-map', '0:a:0',
                     '-ac', '1', '-ar', str(SAMPLE_RATE), '-f', 'f32le', 'pipe:1'],
                    stdin=file.file,
                    stdout=decoded,
                    stderr=subprocess.DEVNULL,
                    check=True,
                    timeout=30,
                )
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
                raise HTTPException(422, 'Could not decode the supplied audio.') from None
            decoded.seek(0)
            with decode_lock:
                while block := decoded.read(CHUNK_SAMPLES * 4):
                    samples = np.frombuffer(block, dtype='<f4')
                    stream = recognizer.create_stream()
                    stream.accept_waveform(SAMPLE_RATE, samples)
                    recognizer.decode_stream(stream)
                    text = stream.result.text.strip()
                    start = sample_count
                    sample_count += samples.size
                    if text:
                        segments.append({
                            'id': len(segments), 'start': start / SAMPLE_RATE,
                            'end': sample_count / SAMPLE_RATE, 'text': text,
                        })
        if not sample_count:
            raise HTTPException(422, 'The supplied audio has no samples.')
        transcript = ' '.join(segment['text'] for segment in segments)
        if response_format == 'text':
            return PlainTextResponse(transcript)
        result = {'text': transcript}
        if response_format in {'ndjson', 'verbose_json'}:
            result.update(duration=sample_count / SAMPLE_RATE, segments=segments)
        if response_format == 'ndjson':
            return Response(json.dumps(result) + '\n', media_type='application/x-ndjson')
        return result

    return create_app(transcribe, MODEL)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=18766)
    args = parser.parse_args()
    uvicorn.run(
        build_app(
            Path(os.environ['PARAKEET_ONNX_DIR']), int(os.environ.get('PARAKEET_THREADS', '4')),
            os.environ.get('PARAKEET_PROVIDER', 'cpu'), os.environ.get('PARAKEET_PRECISION', 'int8'),
        ),
        host=args.host, port=args.port,
    )
