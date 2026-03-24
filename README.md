# Film Production Team Skills for Claude Code

A collection of AI agents/skills for managing a film production team using Claude Code.

## Skills

| Skill | Purpose |
|-------|---------|
| [film-director](film-director/) | Scene blocking, actor coaching, shot composition |
| [film-producer](film-producer/) | Budget, scheduling, team oversight |
| [film-first-ad](film-first-ad/) | Call sheets, daily scheduling, logistics |
| [film-production-manager](film-production-manager/) | Resources, vendors, logistics |
| [film-script-supervisor](film-script-supervisor/) | Continuity, dialogue tracking |
| [film-editor](film-editor/) | Post-production, pacing, EDL |
| [film-dp](film-dp/) | Cinematography, lighting, visual style |
| [film-gaffer](film-gaffer/) | Lighting setup, electrical, grip |
| [film-sound-mixer](film-sound-mixer/) | Audio recording, boom, sound |
| [film-team-orchestrator](film-team-orchestrator/) | Team coordination, meetings |

## Installation

### Option 1: npx skills CLI (Recommended)

Install via Vercel's skills CLI:

```bash
# Install all skills to Claude Code
npx skills add YOUR_GITHUB_USER/film-production-team-skills --agent claude-code

# Install specific skill
npx skills add YOUR_GITHUB_USER/film-production-team-skills/film-director --agent claude-code
```

**First time setup:**
1. Create GitHub repo: https://github.com/new
2. Push to GitHub:
```bash
git remote add origin https://github.com/YOUR_GITHUB_USER/film-production-team-skills.git
git push -u origin main
```
3. Run install command above

### Option 2: Clone to Global Skills

```bash
git clone https://github.com/YOUR_GITHUB_USER/film-production-team-skills.git ~/.claude/skills/film-production-team
```

### Option 3: Copy to Project

```bash
cp -r film-director /path/to/project/.claude/skills/
# Repeat for each skill
```

### Option 4: Use with bmad-party-mode

```
/party-mode film-director, film-producer, film-first-ad
```

## Usage

Each skill activates when relevant. For example:

- "Block scene 5" → activates film-director
- "Create call sheet for tomorrow" → activates film-first-ad
- "Track budget for lighting" → activates film-producer

### Quick Commands

Each skill provides slash commands:

| Command | Skill | Description |
|---------|-------|-------------|
| `/block [scene]` | film-director | Generate blocking notes |
| `/call-sheet [date]` | film-first-ad | Create call sheet |
| `/budget [category]` | film-producer | Track budget |
| `/continuity [scene]` | film-script-supervisor | Continuity report |
| `/shot [scene]` | film-dp | Shot design |
| `/lighting [scene]` | film-gaffer | Lighting setup |
| `/sound-report [scene]` | film-sound-mixer | Sound report |
| `/edl [sequence]` | film-editor | Edit decision list |
| `/meeting [date]` | film-team-orchestrator | Meeting agenda |

## Collaboration

Agents work together:

```
film-director → film-dp (visual vision)
film-director → film-first-ad (schedule)
film-producer → film-production-manager (resources)
film-team-orchestrator → all (coordination)
```

## Validation

Run skill validation:

```bash
cd film-production-team-skills
./validate-skills.sh
```

## License

MIT
