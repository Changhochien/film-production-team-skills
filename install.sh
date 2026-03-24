#!/bin/bash
# Install film production skills to project

INSTALL_DIR="${1:-.}"

if [ ! -d "$INSTALL_DIR/.claude" ]; then
  echo "Creating .claude directory..."
  mkdir -p "$INSTALL_DIR/.claude"
fi

if [ ! -d "$INSTALL_DIR/.claude/skills" ]; then
  echo "Creating skills directory..."
  mkdir -p "$INSTALL_DIR/.claude/skills"
fi

echo "Installing film production skills to $INSTALL_DIR/.claude/skills/"

for skill in film-director film-producer film-first-ad film-production-manager film-script-supervisor film-editor film-dp film-gaffer film-sound-mixer film-team-orchestrator; do
  if [ -d "$(dirname "$0")/$skill" ]; then
    cp -r "$(dirname "$0")/$skill" "$INSTALL_DIR/.claude/skills/"
    echo "  Installed: $skill"
  fi
done

echo ""
echo "Installation complete! Restart Claude Code to use skills."
