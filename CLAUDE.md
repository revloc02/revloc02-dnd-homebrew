# Notes for Claude

**This repo is PUBLIC** (`revloc02-dnd-homebrew`). Once something is pushed, assume it can't be taken back.

Forest works on this repo across many separate Claude sessions. Each session starts without the others' context, so anything decided in a session must end up here.

## Never put these here

This covers files, commit messages, branch names, issues and pull requests.

- Real names of Forest's players or family, or anything else private about them.
- Anything from his private campaign repo, or hints about it: plots, villains, secrets, play logs, transcripts. The players may read this repo.
- Text or pictures copied from published books or other people's websites. Write it fresh, or give a page reference or a link.
- Email addresses.

If you aren't sure whether something is safe, ask Forest before committing it.

## Recording decisions

- Before finishing a task, write every rules decision into the file it belongs to. House rules go in `rules/colver-5e-homebrew-gmb.md`. Nothing decided should exist only in the chat.
- Record what was decided and, when it isn't obvious, why. Don't record things an agent can find out by reading the files.
- Commit each change with a clear message. Forest pushes to GitHub himself; don't push.

## Git

- When working through the Claude desktop app's folder access, ask for permission to delete files in the folder before running git. Without it, git can't remove its own `.lock` files, and Forest's next git command fails.

## Working style

- Use a grounded, plain tone. No promotional or effusive language.
- Ask before deleting or moving Forest's files.
