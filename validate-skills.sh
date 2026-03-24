#!/bin/bash
# Validate all film production skills

echo "Validating Film Production Skills..."
echo "===================================="

SKILLS_DIR="$(cd "$(dirname "$0")" && pwd)"
FAILED=0

for skill_dir in "$SKILLS_DIR"/film-*/; do
  skill_name=$(basename "$skill_dir")
  skill_file="$skill_dir/SKILL.md"

  echo -n "Checking $skill_name... "

  if [ ! -f "$skill_file" ]; then
    echo "MISSING SKILL.md"
    FAILED=1
    continue
  fi

  # Check frontmatter
  if ! head -20 "$skill_file" | grep -q "^---"; then
    echo "MISSING YAML FRONTMATTER"
    FAILED=1
    continue
  fi

  # Check required fields
  if ! grep -q "^name:" "$skill_file"; then
    echo "MISSING name"
    FAILED=1
    continue
  fi

  if ! grep -q "^description:" "$skill_file"; then
    echo "MISSING description"
    FAILED=1
    continue
  fi

  if ! grep -q "^license:" "$skill_file"; then
    echo "MISSING license"
    FAILED=1
    continue
  fi

  echo "OK"
done

echo ""
if [ $FAILED -eq 0 ]; then
  echo "All skills validated successfully!"
  exit 0
else
  echo "Some skills failed validation."
  exit 1
fi
