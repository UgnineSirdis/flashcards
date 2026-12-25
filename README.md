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
