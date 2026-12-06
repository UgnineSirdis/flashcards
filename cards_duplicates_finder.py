#! /usr/bin/env python3
import argparse
import re
import sys
import unicodedata


debug = False


def parse_args():
	parser = argparse.ArgumentParser(prog='cards_duplicates_finder', description='Finds cards duplicates')
	parser.add_argument('-f', '--file', help='File with cards')
	args = parser.parse_args()
	return args


def valid_card_key(s: str):
	return s not in [
		'', 'ב', 'ב-', 'על', 'על-', 'עם', 'עם-', 'אל', 'אל-', 'ל', 'ל-', 'בין', 'לי', 'בכל', 'לא', 'מ', 'מ-', 'את', 'את-', 'אין', 'מה']


def remove_brackets_at_the_end(s: str):
	striped = s.strip()
	if not striped:
		return striped
	if striped[-1] == ')':
		open_bracket_pos = len(striped) - 1
		while open_bracket_pos >= 0:
			open_bracket_pos -= 1
			if striped[open_bracket_pos] == '(':
				break
		if open_bracket_pos > 0:
			return striped[:open_bracket_pos].strip()
	return striped


class Card:
	def __init__(self, key: str, value: str, line: int):
		self.key = key
		self.value = value
		self.line = line
		self.calc_keys_for_matching()

	def get_normalized_key(self):
		nfd_norm = unicodedata.normalize('NFD', remove_brackets_at_the_end(self.key))
		filtered = "".join([c for c in nfd_norm if not unicodedata.combining(c)])
		return filtered

	def calc_keys_for_matching(self):
		splitted = re.split('\\W|\\(|\\)', self.get_normalized_key())
		stripped = [s.strip() for s in splitted]
		self.keys = [s for s in stripped if valid_card_key(s)]

	def __str__(self):
		s = f'#{self.line}: {self.key} -> {self.value}'
		if debug:
			s += f'\n\tKeys: {self.keys}'
		return s


def find_duplicates(filename: str):
	print(f'Trying to find duplicates in file {filename}')
	cards = dict()
	with open(filename, 'r') as cards_file:
		line_number = 0
		for line in cards_file:
			line_number += 1
			line = line.strip()
			if len(line) == 0:
				continue  # empty line

			splitted = line.split('\t')
			if len(splitted) != 2:
				print(f'Line {line_number}: more that one tab in line')
				continue

			card = Card(splitted[0], splitted[1], line_number)
			for k in card.keys:
				existing_cards = cards.get(k)
				if existing_cards:
					found = False
					for c in existing_cards:
						if c.line == card.line:
							found = True
							break
					if not found:
						cards[k].append(card)
				else:
					cards[k] = [card]

	for k, matched_cards in cards.items():
		if len(matched_cards) > 1:
			print('\nThe following cards can match:')
			for c in matched_cards:
				print(c)


def main():
	args = parse_args()
	find_duplicates(args.file)


if __name__ == '__main__':
	try:
		main()
	except Exception as e:
		sys.stderr.write('ERROR: ' + str(e) + '\n')
		from traceback import format_exc
		sys.stderr.write(format_exc() + "\n")
		sys.exit(1)