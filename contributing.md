# Contribution Guidelines

Thanks for helping make this list better. Please make sure your pull request meets these guidelines:

- **One suggestion per pull request.** Search previous suggestions before making a new one to avoid duplicates.
- **It has to be free, with public source.** Anyone must be able to read, run and change it at no cost, at least for non-commercial use. Say so in the entry when the license is viral (GPL, AGPL or other share-alike terms), non-commercial or otherwise restricted. Commercial products, hosted services, open clients for a closed paid service, and projects that grant no license don't qualify. Papers, benchmarks, guides, videos and inspiration are exempt from the license rule, but they have to be about voice, personal, proactive or home assistants, not agents in general.
- **It has to talk back.** An agent on this list has to answer you out loud in some way, whether from its own app, a phone call or a pair of glasses. Taking dictation isn't enough, however popular the project is.
- **It has to serve the hallmarks:** voice, hands-free operation (including spoken approvals and cancel), a visual presence that shows state and work, and oversight of other agents. Jarvis Agents must be strong on at least two of voice, visual presence and oversight, including voice or oversight. Mission Control entries must be strong on oversight, and you have to be able to talk to them: a dashboard for coding agents doesn't count on its own. Building blocks must be made for assistants you talk to, see or put in your home. General-purpose tools that could go into any AI project, such as model servers, open models, agent frameworks, memory layers, plain transcription and browser automation, belong in other lists.
- **Show evidence, not marketing.** Link the code files, docs or demo that prove each pillar you claim, and propose a scorecard row, including its "Watch out" caveats, for new Jarvis Agents. Claims that exist only in a README will be checked against the code.
- **Disclose risks.** Say whether the project turns off coding-agent permission checks, sends telemetry, or needs a paid cloud service.
- **Young projects start on the [Watch List](watch-list.md).** We re-test them about every 90 days and say so in the entry if something is broken. They graduate once they show sustained activity and more than one maintainer. A Jarvis project with more than 1,000 GitHub stars skips the Watch List whatever it scores, but keeps its honest score.
- **It still works.** Going quiet isn't a reason to leave something out, because some projects are finished. If there have been no commits in the last year, show that it still installs and runs with current versions of whatever it depends on. Archived repositories don't qualify. Retired projects of historical importance go in [history.md](history.md).
- **It's good.** This is a curation, not a directory. Explain in the pull request why it belongs, for example by comparison with what's already listed.
- **Format.** `- [Name](link) - Description.` The description starts with a capital letter, ends with a period, and says what makes the project useful for a Jarvis, such as offline, low-latency, open hardware or memory. Skip marketing language.
- **Placement.** Add it to the end of the right category. Propose a new category in an issue first.
- **Lint.** Run `npx awesome-lint` and fix any errors.
- Keep the wording and style consistent with the rest of the list.
- Check your spelling and grammar.

Hands-on test results are especially welcome. Follow the [testing methodology](methodology.md), say what you ran and on what, and attach transcripts or screenshots. The "Suggest an agent" issue template asks for the same evidence.

Found a broken link, a project that has been archived or renamed, or a claim that is out of date? Please open an issue or a pull request. Those fixes are just as valuable as new entries.
