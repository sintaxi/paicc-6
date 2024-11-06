#!/bin/bash

# Default to patch if no argument provided
BUMP_TYPE=${1:-patch}

# Validate bump type
if [[ ! "$BUMP_TYPE" =~ ^(patch|minor|major)$ ]]; then
    echo "Error: Bump type must be 'patch', 'minor', or 'major'"
    echo "Usage: $0 [patch|minor|major]"
    exit 1
fi

# Check for pyproject.toml in current directory
if [[ ! -f "pyproject.toml" ]]; then
    echo "Error: pyproject.toml not found in current directory"
    exit 1
fi

# Run aider command
aider --model "gpt-4o" \
    --no-auto-commits \
    --no-suggest-shell-commands \
    --message "$BUMP_TYPE bump pyproject.toml version number." \
    --read "README.md" \
    "pyproject.toml"
