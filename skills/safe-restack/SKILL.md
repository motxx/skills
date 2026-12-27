---
name: safe-restack
description: Preserve every PR's content when squashing commits or rebasing a stacked PR chain. Use for stack maintenance and when deciding whether to rewrite history for a fix to a stacked PR under review.
---

# Restack without changing content

Check whether review has started on each affected PR, including children whose history would change. For ordinary fixes during review, add a follow-up commit. Rewrite reviewed history only on explicit request, and explain which reviews and commit links may be affected first. Before review, if a fix would benefit from history cleanup, propose it separately and wait for agreement. An explicit request to rewrite the affected branches already supplies that agreement.

1. Record each branch's local/remote SHA, PR base, and open/closed state. Require a clean working tree; save backup refs before rewriting.
2. Work bottom-up. After rewriting a parent, move its child with `git rebase --onto <new-parent> <saved-old-parent> <child>`. Keep meaningful commit boundaries unless asked to squash.
3. For each rewritten branch without intentional edits, require `git diff --exit-code <backup> <new-head>` to pass. A conflict-free rebase alone proves nothing. Check ancestry with `git merge-base --is-ancestor` and inspect each PR's base diff.
4. If intentional edits accompany the restack, verify those edits separately and require all other files to match. Do not silently include newer main changes.
5. Push within existing authorization, using an explicit old remote SHA in each `--force-with-lease=refs/heads/<branch>:<sha>`; prefer `--atomic` for multiple refs. Investigate a rejected lease instead of overriding it.
6. Verify GitHub base/head values. Check each affected PR’s title, description, dependency diagram, and commit links against the new stack. Update only what the user authorized and report any remaining stale references. Leave closed test PRs untouched unless requested.

If hooks reference another worktree, run the same check with the correct root before bypassing only that broken hook. Identical trees do not need repeated live tests solely because commit IDs changed; inspect CI for the new SHAs.
