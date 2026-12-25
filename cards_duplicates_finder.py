#! /usr/bin/env python3
import argparse
import re
import subprocess
import sys
import unicodedata


debug = False


def parse_args():
	parser = argparse.ArgumentParser(prog='cards_duplicates_finder', description='Finds cards duplicates')
	parser.add_argument('-f', '--file', action='append', required=True,
		help='Card file to search. Repeat to compare files in the same language.')
	parser.add_argument('--changed', action='store_true',
		help='Only report matches involving a line added or modified since HEAD.')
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
	def __init__(self, key: str, value: str, line: int, filename: str):
		self.key = key
		self.value = value
		self.line = line
		self.filename = filename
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


def changed_lines(filename: str):
	result = subprocess.run(
		['git', '--literal-pathspecs', 'diff', '--no-ext-diff', '--no-textconv',
		 '--no-color', '--ignore-space-at-eol', '--unified=0', '--inter-hunk-context=0',
		 'HEAD', '--', filename],
		check=True, capture_output=True, encoding='utf-8',
	)
	lines = set()
	for match in re.finditer(r'^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@', result.stdout, re.MULTILINE):
		start = int(match[1])
		count = int(match[2] or '1')
		lines.update(range(start, start + count))
	return lines


def find_duplicates(filenames: list, only_changed: bool):
	changed = {filename: changed_lines(filename) for filename in filenames} if only_changed else {}
	cards_by_key = {}
	show_filename = len(filenames) > 1
	for filename in filenames:
		print(f'Trying to find duplicates in file {filename}')
		with open(filename, encoding='utf-8') as cards_file:
			for line_number, line in enumerate(cards_file, start=1):
				if not line.strip():
					continue
				fields = line.rstrip('\r\n').split('\t')
				if len(fields) != 2:
					if not only_changed or line_number in changed[filename]:
						print(f'{filename}:{line_number}: expected exactly one tab')
					continue
				card = Card(fields[0], fields[1], line_number, filename)
				for key in dict.fromkeys(card.keys):
					cards_by_key.setdefault(key, []).append(card)

	for matched_cards in cards_by_key.values():
		if len(matched_cards) < 2:
			continue
		if only_changed and not any(card.line in changed[card.filename] for card in matched_cards):
			continue
		print('\nThe following cards can match:')
		for card in matched_cards:
			prefix = f'{card.filename}:' if show_filename else ''
			print(f'{prefix}{card}')


def main():
	args = parse_args()
	find_duplicates(list(dict.fromkeys(args.file)), args.changed)


if __name__ == '__main__':
	try:
		main()
	except Exception as e:
		sys.stderr.write('ERROR: ' + str(e) + '\n')
		from traceback import format_exc
		sys.stderr.write(format_exc() + "\n")
		sys.exit(1)
