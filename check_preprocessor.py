#!/usr/bin/env python3
"""
C++ preprocessor conditional checker.
"""

import re
import sys

def check_preprocessor_conditionals(filepath):
	"""Check for balanced #if/#ifdef/#ifndef and #endif."""

	with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
		lines = f.readlines()

	stack = []  # Stack of (directive, line_no, condition)
	in_line_comment = False
	in_block_comment = False

	for line_no, line in enumerate(lines, 1):
		stripped = line.lstrip()

		# Skip if we're in a block comment that started on a previous line
		# (Note: this is a simplified check)
		if in_block_comment:
			if '*/' in stripped:
				in_block_comment = False
			continue

		if '/*' in stripped:
			if '*/' not in stripped:
				in_block_comment = True
				continue

		# Check for preprocessor directives (even if in comments)
		if stripped.startswith('/*'):
			# Check if line like: /*#ifdef or /*#else
			if re.match(r'/\*\s*#\s*(if|ifdef|ifndef|else|elif|endif)', stripped):
				# This might be a disabled/commented preprocessor directive
				# Skip it
				continue

		if not stripped.startswith('#'):
			continue

		# Remove comments from the directive line
		if '//' in stripped:
			stripped = stripped[:stripped.index('//')]

		stripped = stripped.strip()

		# Match preprocessor directives
		match = re.match(r'#\s*(if|ifdef|ifndef|elif|else|endif|elifdef|elifndef)', stripped)
		if not match:
			continue

		directive = match.group(1).lower()

		if directive in ('if', 'ifdef', 'ifndef', 'elifdef', 'elifndef'):
			stack.append((directive, line_no, stripped[:50]))
		elif directive in ('elif', 'else'):
			if not stack:
				print(f"ERROR: #{directive} without matching #if at line {line_no}")
				print(f"  {line.rstrip()}")
				return False
			# #elif and #else stay on the stack (they match #if above)
		elif directive == 'endif':
			if not stack:
				print(f"ERROR: #endif without matching #if at line {line_no}")
				print(f"  {line.rstrip()}")
				return False
			stack.pop()

	if stack:
		print("ERROR: Unclosed preprocessor conditionals:")
		for directive, line_no, text in stack:
			print(f"  #{directive} at line {line_no}: {text}")
		return False

	print("SUCCESS: All preprocessor conditionals are balanced.")
	return True

if __name__ == '__main__':
	if len(sys.argv) < 2:
		print("Usage: python check_preprocessor.py <filepath>")
		sys.exit(1)

	success = check_preprocessor_conditionals(sys.argv[1])
	sys.exit(0 if success else 1)
