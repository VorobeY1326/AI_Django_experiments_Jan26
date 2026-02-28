# Git Create Commit

## Overview

Create a short, focused commit message and commit staged changes.

## Steps

1. **Review changes**
   - Check the diff: `git diff --cached` (if changes are staged) or `git diff` (if unstaged)
   - Understand what changed and why

2. **Check for issue key (optional)**
   - Check the branch name for an issue key (Linear, Jira, GitHub issue, etc.)
   - This is optional—commits can be made without an issue key

3. **Stage changes (if not already staged)**
   - Run: `git add -A`

4. **Create and validate short commit message**
   - Based on the changes, create a consise commit message explaining the changes. By default, make it one-liner, except for complex changes.
   - Ask the user to validate the message or propose a different one

4. **Commit**
   - Run `git commit` with the message agreed
   - Example: `git commit -m "fix(auth): Handle expired token refresh"`
   - Example with issue key: `git commit -m "PROJ-123: fix(auth): Handle expired token refresh"`

## Template

- `git commit -m "<type>(<scope>): <short summary>"`
- With issue key: `git commit -m "<issue-key>: <type>(<scope>): <short summary>"`

## Rules

- **Length:** <= 72 characters (except for complex changes, then could be additional lines with details)
- **Imperative mood:** Use "fix", "add", "update" (not "fixed", "added", "updated")
- **Capitalize:** First letter of summary should be capitalized
- **No period:** Don't end the subject line with a period
- **Describe why:** Not just what—"fix stuff" is meaningless
