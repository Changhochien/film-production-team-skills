# Film Production Team Skills for Claude Code

AI-powered film production pipeline with skills for every stage from concept to delivery.

## Skills (13 Total)

### Pre-Production
| Skill | Purpose |
|-------|---------|
| [film-script-generator](film-script-generator/) | Write screenplays, scenes, dialogue |
| [film-producer](film-producer/) | Budget, scheduling, oversight |
| [film-production-manager](film-production-manager/) | Logistics, resources, vendors |

### Production
| Skill | Purpose |
|-------|---------|
| [film-director](film-director/) | Scene blocking, shot composition |
| [film-dp](film-dp/) | Cinematography, lighting design |
| [film-first-ad](film-first-ad/) | Call sheets, daily scheduling |
| [film-gaffer](film-gather/) | Lighting setup, electrical |
| [film-sound-mixer](film-sound-mixer/) | Audio recording, boom |
| [film-script-supervisor](film-script-supervisor/) | Continuity, dialogue tracking |

### Post-Production
| Skill | Purpose |
|-------|---------|
| [film-editor](film-editor/) | Editing, assembly, color |
| [film-image-generator](film-image-generator/) | Scene images, concept art |
| [film-video-generator](film-video-generator/) | Video clips, motion content |

### Orchestration
| Skill | Purpose |
|-------|---------|
| [film-team-orchestrator](film-team-orchestrator/) | Full pipeline coordination |

## Installation

### Option 1: npx skills CLI (Recommended)

```bash
# Install all skills to Claude Code
npx skills add YOUR_GITHUB_USER/film-production-team-skills --agent claude-code
```

### Option 2: Clone to Global Skills

```bash
git clone https://github.com/YOUR_GITHUB_USER/film-production-team-skills.git ~/.claude/skills/film-production-team
```

### Option 3: Copy to Project

```bash
cp -r film-* /path/to/project/.claude/skills/
```

## The Pipeline

```
CONCEPT → SCRIPT → SCENES → IMAGES → VIDEO → EDIT → DELIVER
```

### Full Pipeline Example

```bash
# 1. Generate script
/script: A heist film where specialists steal a painting

# 2. Create shot lists
/block [scene]

# 3. Generate reference images
/image: Cinematic shot of warehouse confrontation

# 4. Generate video clips
/video: Two figures in tense standoff, cinematic lighting

# 5. Assemble timeline
/assemble [clips]

# 6. Final edit
/final-cut
```

## Quick Commands

| Command | Skill | Purpose |
|---------|-------|---------|
| `/script [logline]` | film-script-generator | Write screenplay |
| `/scene [description]` | film-script-generator | Generate scene |
| `/block [scene]` | film-director | Scene blocking |
| `/coverage [scene]` | film-director | Shot coverage |
| `/image [prompt]` | film-image-generator | Generate image |
| `/video [prompt]` | film-video-generator | Generate video |
| `/call-sheet [date]` | film-first-ad | Create call sheet |
| `/edl [sequence]` | film-editor | Edit decision list |
| `/assemble [clips]` | film-editor | Build timeline |
| `/meeting [date]` | film-team-orchestrator | Team coordination |

## Python Scripts

Each skill includes automation scripts:

| Script | Skill | Purpose |
|--------|-------|---------|
| `generate_call_sheet.py` | film-first-ad | Generate call sheets |
| `generate_shot_list.py` | film-director | Create shot lists |
| `budget_tracker.py` | film-producer | Track expenses |

```bash
# Generate a call sheet
python film-first-ad/scripts/generate_call_sheet.py \
  --date "2024-01-15" \
  --scenes "1,2,3" \
  --location "INT. WAREHOUSE - DAY"

# Track a budget expense
python film-producer/scripts/budget_tracker.py \
  --add \
  --category "Cinematography" \
  --item "Camera Rental" \
  --amount 5000
```

## Progressive Disclosure

Each skill has:
- **SKILL.md** - Core instructions (~500 lines)
- **references/** - Detailed guides (on demand)
- **scripts/** - Automation tools
- **templates/** - Document templates

## Integration with MiniMax

Generate images and videos using MiniMax:

```bash
# Use slash commands in Claude Code
/image: Cinematic warehouse scene, film noir lighting
/video: Tense confrontation, slow motion, 10 seconds
```

## GitHub Setup

```bash
# Create repo at https://github.com/new
# Name: film-production-team-skills

# Push to GitHub
git remote add origin https://github.com/YOUR_USER/film-production-team-skills.git
git push -u origin main
```

## Validation

```bash
./validate-skills.sh
```

## Skills Structure

```
film-production-team-skills/
├── film-director/
│   ├── SKILL.md
│   ├── references/
│   │   ├── image-prompts.md
│   │   ├── shot-types.md
│   │   └── coverage-patterns.md
│   ├── scripts/
│   │   └── generate_shot_list.py
│   └── templates/
│       ├── scene-template.md
│       └── shot-list-template.md
├── film-script-generator/
│   └── ...
├── film-image-generator/
│   └── ...
├── film-video-generator/
│   └── ...
└── ... (all 13 skills)
```

## License

MIT
