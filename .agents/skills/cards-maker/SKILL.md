---
name: cards-maker
description: Review changed English and Hebrew Anki vocabulary cards in this repository. Correct text and TSV formatting, supply missing Russian translations, verify duplicate candidates, and commit and push the reviewed card files after approval.
---

# Cards Maker

Work from the repository root. The card files are `cards/english_cards.txt`, `cards/hebrew_cards.txt`, and `cards/hebrew_cards_ulpan.txt`.

## Prepare the cards for review

1. Run `git diff --no-ext-diff --no-textconv --no-color --unified=0 --inter-hunk-context=0 HEAD -- cards/english_cards.txt cards/hebrew_cards.txt cards/hebrew_cards_ulpan.txt`. This compares the working copies with `HEAD`, including staged and unstaged changes. Use the added lines and their working-tree line numbers to identify new and edited cards. Preserve deletions and order. Treat an existing row reappearing solely because its final newline changed as a formatting change. If there are no card changes, say so and stop.
2. Edit only those new or changed cards. Correct clear spelling, grammar, and translation errors with minimal edits. Retain the user's wording and meaning wherever valid. If the Russian translation is absent or empty, supply an idiomatic translation for the most likely sense, using the card's context when available.
   - English: fix clear errors in the word, expression, or Russian translation. Preserve valid spelling variants, phrasing, and the existing style.
   - Hebrew: read [the Hebrew card rules](references/hebrew.md) and use them for both Hebrew files.
3. Save each touched file as UTF-8 text with exactly one literal TAB between the nonempty source term and Russian translation on each card row. Remove blank rows introduced by the current edits and ensure the last row ends with an LF (`\n`). Preserve the bytes of existing unaffected rows apart from adding the final LF if needed. Report any pre-existing format issue that would require editing an unaffected row.
4. Run the applicable duplicate checker commands after editing. A file outside the diff may be read as a comparison source.

   ```sh
   python3 cards_duplicates_finder.py --changed -f cards/english_cards.txt
   python3 cards_duplicates_finder.py --changed -f cards/hebrew_cards.txt -f cards/hebrew_cards_ulpan.txt
   ```

   Compare each changed card with its candidates. Check the full expression, intended sense, grammatical form, and preposition where applicable. Confirm a duplicate only if both entries teach the same vocabulary in the same sense. A shared word, similar spelling, or similar translation is insufficient. Report confirmed duplicates with both file and line locations, and identify false positives and any uncertain matches. Keep candidate rows in the files unless the user asks to remove them.
5. Recheck the diff and the TSV format. Show the full batch of new or edited cards in file order, including cards that required no edits. Use one copyable plain-text block with literal tabs per file. Separately list each edit with its file and line, what changed, and why, including format-only changes. If no edits were needed, say so. Include the duplicate findings.

## Review and publish

1. Post the completed review in commentary, then call `functions.request_user_input_async` to show a single question with these choices.

   - Question: **Publish the current card changes?** This will commit and push the card files, including any edits you made during review.
   - Choices: **Publish**, **Keep editing**.

   A tool response of `accepted: true` acknowledges the request. Wait for the user's submitted choice to arrive as a separate message. While the choice is pending, keep the turn open and wait with `clock.sleep` in intervals of up to 60 seconds. When an interval expires, wait again. Answer any questions about the review in commentary and resume waiting. Send a final response only after the user submits a choice or explicitly cancels the review.

   A submitted **Publish** authorizes the commit and push. Continue directly to step 2. **Keep editing** leaves the review open. Apply any further changes the user requests and present the updated review before showing the choices again. If the interactive tool is unavailable or fails to open the prompt, leave the card files saved locally and tell the user publication is pending an interactive confirmation.
2. After approval, read the live diff and use the working-tree versions as the final content. Preserve all manual edits. Check the format without modifying any content. If a manually edited row fails the format check, report the file and line and pause. If there is nothing to commit, report that and stop.
3. Identify the current branch and its configured upstream remote and branch. Fetch the upstream and check that it points to the current `HEAD` before making the card commit, so the push publishes only this commit and can fast-forward. If the branch has no upstream or the two tips differ, report the specific issue and preserve the local work.
4. Commit the changed card paths with `git commit --only -m "Update Anki vocabulary cards" -- <changed card paths>`. This uses the current working copies for those paths and preserves unrelated staged changes. Push the new commit to the configured upstream branch with an explicit refspec (`git push <remote> <new commit SHA>:<upstream full branch ref>`). Report the commit and push result. If the commit succeeds and the push fails, preserve the commit and report the failure. Retry a recoverable push failure using the same commit, without creating a second commit or forcing the push.
