# Anki Vocabulary Flashcards

This repository stores English and Hebrew vocabulary for Anki, with Russian translations. The card files are UTF-8 plain text with tab-separated fields.

## Card files

- English vocabulary ([`cards/english_cards.txt`](cards/english_cards.txt))
- Hebrew vocabulary ([`cards/hebrew_cards.txt`](cards/hebrew_cards.txt))
- Hebrew vocabulary from ulpan ([`cards/hebrew_cards_ulpan.txt`](cards/hebrew_cards_ulpan.txt))

## Import into Anki

1. In Anki Desktop, choose **File → Import** and open the `.txt` file you want to import.
2. Select the destination deck and choose **Basic** as the note type.
3. Set the field separator to **Tab** and map the first column to **Front** and the second column to **Back**.
4. Check the preview and click **Import**.

See the [Anki manual on importing text files](https://docs.ankiweb.net/manual/importing/text-files) for details.

## Add a card

Add one card per line to the appropriate file. Type the English or Hebrew word or phrase first, insert a single tab character, then type the Russian translation. Save the file as UTF-8 plain text.

```text
apple	яблоко
שלום	привет
```

## Add cards with Cards Maker

1. Open this repository in Codex Desktop. Add each new English or Hebrew word or phrase on its own line in the appropriate [card file](#card-files). If you know the Russian translation, put it after a single tab. You can also enter just the word or phrase and let the skill translate it. Save your edits and leave them uncommitted.
2. In the Codex message box, type `@` and select `cards-maker`. Ask it to review your new cards. If the skill picker does not appear, send `Use the cards-maker skill to review my new cards.`
3. Review the proposed cards, the list of corrections, and the duplicate findings. The skill checks only new or edited cards against the existing vocabulary and applies the [Hebrew card rules](.agents/skills/cards-maker/references/hebrew.md) where relevant. Make any final edits directly in the card files.
4. Select **Publish** in the review prompt and submit your choice. If the prompt is unavailable, confirm in chat. The skill commits the current card files with your final edits and pushes the commit to the configured upstream branch.
