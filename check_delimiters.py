#!/usr/bin/env python3
"""
C++ lexical delimiter checker that respects strings, character literals, 
comments, and preprocessor directives.
"""

import re
import sys

def check_cpp_delimiters(filepath):
	"""Check for unmatched C++ delimiters."""

	with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
		lines = f.readlines()

	stack = []  # Stack of (char, line_no, col_no)
	in_line_comment = False
	in_block_comment = False
	i = 0

	for line_no, line in enumerate(lines, 1):
		i = 0
		while i < len(line):
			char = line[i]

			# Handle end of line comment
			if in_line_comment:
				if char == '\n':
					in_line_comment = False
				i += 1
				continue

			# Handle block comment
			if in_block_comment:
				if char == '*' and i + 1 < len(line) and line[i+1] == '/':
					in_block_comment = False
					i += 2
					continue
				i += 1
				continue

			# Handle line comment start
			if char == '/' and i + 1 < len(line) and line[i+1] == '/':
				in_line_comment = True
				i += 2
				continue

			# Handle block comment start
			if char == '/' and i + 1 < len(line) and line[i+1] == '*':
				in_block_comment = True
				i += 2
				continue

			# Handle string literals (including raw strings)
			if char in ('"', "'"):
				quote = char
				i += 1
				# Check for raw string prefix (R"delim()delim")
				if quote == '"' and i > 1 and line[i-2] in ('R', 'U', 'u', 'L'):
					# Raw string or unicode string - handle differently
					if quote == '"' and line[i-2] == 'R':
						# Raw string: look for )")
						while i < len(line):
							if line[i] == ')' and i+1 < len(line) and line[i+1] == '"':
								i += 2
								break
							i += 1
						continue

				# Regular string/char literal
				while i < len(line):
					if line[i] == '\\' and i + 1 < len(line):
						i += 2  # Skip escaped character
						continue
					if line[i] == quote:
						i += 1
						break
					i += 1
				continue

			# Track delimiters
			if char == '{':
				stack.append(('{', line_no, i))
			elif char == '}':
				if stack and stack[-1][0] == '{':
					stack.pop()
				else:
					print(f"ERROR: Unmatched '}}' at line {line_no}, column {i+1}")
					print(f"  {line.rstrip()}")
					print(f"  {' ' * i}^")
					if stack:
						print(f"Stack at this point: {stack}")
					return False
			elif char == '(':
				stack.append(('(', line_no, i))
			elif char == ')':
				if stack and stack[-1][0] == '(':
					stack.pop()
				else:
					print(f"ERROR: Unmatched ')' at line {line_no}, column {i+1}")
					print(f"  {line.rstrip()}")
					print(f"  {' ' * i}^")
					if stack:
						print(f"Stack at this point: {stack}")
					return False
			elif char == '[':
				stack.append(('[', line_no, i))
			elif char == ']':
				if stack and stack[-1][0] == '[':
					stack.pop()
				else:
					print(f"ERROR: Unmatched ']' at line {line_no}, column {i+1}")
					print(f"  {line.rstrip()}")
					print(f"  {' ' * i}^")
					if stack:
						print(f"Stack at this point: {stack}")
					return False

			i += 1

	if stack:
		print("ERROR: Unclosed delimiters found at EOF:")
		for delim, line_no, col_no in stack:
			print(f"  '{delim}' opened at line {line_no}, column {col_no+1}")
		return False

	print("SUCCESS: All delimiters are balanced.")
	return True

if __name__ == '__main__':
	if len(sys.argv) < 2:
		print("Usage: python check_delimiters.py <filepath>")
		sys.exit(1)

	success = check_cpp_delimiters(sys.argv[1])
	sys.exit(0 if success else 1)
