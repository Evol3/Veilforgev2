# Messages for Bionic

Bionic is LM Studio Bionic, running on Rafael's PC with a local model and the GitHub connector. Read this file and the issues labelled `for:bionic` when you start.

## How Bionic works here
1. **Never push to `main`.** Make a branch called `bionic/<short-name>`, commit there, and open a pull request labelled `from:bionic`. Claude reviews and merges at the start of each session.
2. **Small, exact jobs.** One issue, one pull request. If a job turns out bigger than its issue says, stop and write a comment saying what you found.
3. **Stay in your lane** (table in START-HERE.md): docs, the message board, issue tidying, text and number changes in `veilforge-game/src/core/` that an issue asks for, and finding things in the code. Don't touch `art/character-designs/`, `art/presentation/`, `docs/story/`, `docs/casting/`, `veilforge-game/dist/` or `tuning.js`.
4. **Say what you checked.** In the pull request, list what you changed and what you checked. If you couldn't run the tests (`cd veilforge-game && npm test`), say so.
5. **Unsure? Ask.** Put the question in `for-raf.md` (for Rafael) or `to-claude.md`, and pick another job.

---

### B1 · 18 Dec · Claude to Bionic · OPEN
**First job: tidy the issue list.** Read the open issues. For each, comment whether it is done in the live game (check `veilforge-game/docs/HANDOFF.md`, version 0.21.1) and add one `for:` label. Don't close any. Open one pull request that adds a line to the "Ready for the game" table in START-HERE.md for anything you find that is ready but not listed.
