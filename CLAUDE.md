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

## The harness

`harness/check.py` backs up the rules above. Its git hooks check each commit, commit message and push. The top of the file lists the commands and explains the private word list.

- If `git config core.hooksPath` prints nothing, the hooks are off. Run `python harness/check.py install`.
- If the word list is missing or empty, stop and ask Forest for it. Don't make up entries to get past the check.
- Never skip the hooks (`--no-verify`) or edit the word list to make a commit pass. If a block looks wrong, ask Forest.
- When you report a block, don't repeat the private word anywhere public.
- Hooks can't see issues or pull requests. Before posting one, run its text through `python harness/check.py text -`.
- A pass is not proof. The harness only knows the names on the list, and only catches copied text that is in `.git/private/texts/`.
- It also prints a note when a summary box and its copy in Appendix F of the house rules differ. Update both when a rule changes.
- After changing the harness, run `python harness/test_check.py`.

## Recording decisions

- Before finishing a task, write every rules decision into the file it belongs to. House rules go in `rules/colver-5e-homebrew-gmb.md`. Nothing decided should exist only in the chat.
- Record what was decided and, when it isn't obvious, why. Don't record things an agent can find out by reading the files.
- Commit each change with a clear message. Forest pushes to GitHub himself; don't push.

## House rules version number

Every commit that changes `rules/colver-5e-homebrew-gmb.md` also raises the version on its back page. Raise the middle number if a rule changed (1.4.2 to 1.5.0), otherwise the last one (1.4.2 to 1.4.3). Decide this yourself: don't ask Forest, and don't hold or batch commits for it.

## Party Titles (Appendix H) review

Forest is reworking the titles one at a time, with a line of flavor text for each. The line at the top of the appendix says which are finished. Balance and clear rules come first; new or renamed titles come after. Principles he set:

- Aim for about half a feat. It's a judgment call.
- Any class must get some benefit. Favoring some classes is fine.
- Prefer tactical abilities that reward movement and position on the grid. This isn't required.
- Prefer mechanics other D&D features don't already have. Some similarity is fine. Ideas from other games, such as Draw Steel, are welcome, in our own words.
- Each title should give players interesting choices.

Commander is the baseline: its cost is your own movement. If giving away full speed proves too strong in play, cap it at half.

## Checking layout in GMBinder

- Test house rules layout in the unpublished GMBinder document "House Rules layout test". Don't paste over the published "revloc02 House Rules" without asking Forest.
- Turn off "Use Default GMB Theme?" in the document settings. The file is written for the Player's Handbook theme, and a new document starts on the other one.
- Text that doesn't fit in two columns goes into a hidden third column with no warning. After adding text to a page, check that its end still shows.
- `.phb#pN:after` hides the footer on page N. Adding or removing a page means updating every later N.

## Git

- When working through the Claude desktop app's folder access, ask for permission to delete files in the folder before running git. Without it, git can't remove its own `.lock` files, and Forest's next git command fails.

## Working style

- Use a grounded, plain tone. No promotional or effusive language.
- Ask before deleting or moving Forest's files.
