#!/bin/sh
set -eu

# SCARAB multi-agent skill & agent installer (POSIX sh, zero dependencies).
# Installs skills/<skill-id>/ and agents/<agent-id>.md into Dragonfly,
# OpenCode, Claude Code, Antigravity, Codex, or custom destinations.

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
SKILLS_SRC="$SCRIPT_DIR/skills"
AGENTS_SRC="$SCRIPT_DIR/agents"

TARGET=""
SCOPE="project"
MODE="symlink"
KIND="all"
SINGLE_SKILL=""
SINGLE_AGENT=""
DEST_OVERRIDE=""
FORCE=0
DRY_RUN=0

usage() {
  cat <<'EOF'
Usage: ./install.sh [OPTIONS]

Install SCARAB skills and/or agents into a coding agent's config directory.

Options:
  --target TARGET   dragonfly | opencode | claude | antigravity | codex | all
                    (required unless --dest is specified)
  --scope SCOPE     project | global (default: project)
  --mode MODE       symlink | copy (default: symlink)
  --kind KIND       skills | agents | all (default: all)
  --skill ID        Install only one skill directory (implies --kind skills)
  --agent ID        Install only one agent file (without .md; implies --kind agents)
  --dest PATH       Explicit destination directory (overrides --target/--scope;
                    requires --kind skills or --kind agents, defaults to skills)
  --force           Replace existing skills/agents at destination
  --dry-run         Print actions without modifying the filesystem
  -h, --help        Show this help message

Default destination paths (skills):
  dragonfly:    project=.agents/skills     global=~/.agents/skills
  opencode:     project=.opencode/skills   global=~/.config/opencode/skills
  claude:       project=.claude/skills     global=~/.claude/skills
  antigravity:  project=.agents/skills     global=~/.gemini/config/skills
  codex:        project=.agents/skills     global=~/.agents/skills

Default destination paths (agents):
  dragonfly:    project=.dragonfly/agents  global=~/.config/dragonfly/agents
  opencode:     project=.opencode/agents   global=~/.config/opencode/agents
  claude:       project=.claude/agents     global=~/.claude/agents
  antigravity:  (skills only; skipped)
  codex:        (skills only; skipped)
EOF
}

die() {
  printf 'error: %s\n' "$1" >&2
  exit 1
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --target)
      [ "$#" -ge 2 ] || die "--target requires a value"
      TARGET="$2"
      shift 2
      ;;
    --scope)
      [ "$#" -ge 2 ] || die "--scope requires a value"
      SCOPE="$2"
      shift 2
      ;;
    --mode)
      [ "$#" -ge 2 ] || die "--mode requires a value"
      MODE="$2"
      shift 2
      ;;
    --kind)
      [ "$#" -ge 2 ] || die "--kind requires a value"
      KIND="$2"
      shift 2
      ;;
    --skill)
      [ "$#" -ge 2 ] || die "--skill requires a value"
      SINGLE_SKILL="$2"
      KIND="skills"
      shift 2
      ;;
    --agent)
      [ "$#" -ge 2 ] || die "--agent requires a value"
      SINGLE_AGENT="$2"
      KIND="agents"
      shift 2
      ;;
    --dest)
      [ "$#" -ge 2 ] || die "--dest requires a value"
      DEST_OVERRIDE="$2"
      shift 2
      ;;
    --force)
      FORCE=1
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      die "unknown option: $1 (see --help)"
      ;;
  esac
done

case "$SCOPE" in
  project|global) ;;
  *) die "invalid --scope '$SCOPE' (expected project or global)" ;;
esac

case "$MODE" in
  symlink|copy) ;;
  *) die "invalid --mode '$MODE' (expected symlink or copy)" ;;
esac

case "$KIND" in
  skills|agents|all) ;;
  *) die "invalid --kind '$KIND' (expected skills, agents, or all)" ;;
esac

if [ -n "$DEST_OVERRIDE" ] && [ "$KIND" = "all" ]; then
  KIND="skills"
fi

resolve_skills_dest() {
  client="$1"
  if [ "$SCOPE" = "project" ]; then
    case "$client" in
      dragonfly)   printf '%s\n' ".agents/skills" ;;
      opencode)    printf '%s\n' ".opencode/skills" ;;
      claude)      printf '%s\n' ".claude/skills" ;;
      antigravity) printf '%s\n' ".agents/skills" ;;
      codex)       printf '%s\n' ".agents/skills" ;;
      *) die "invalid --target '$client'" ;;
    esac
  else
    case "$client" in
      dragonfly)   printf '%s\n' "$HOME/.agents/skills" ;;
      opencode)    printf '%s\n' "$HOME/.config/opencode/skills" ;;
      claude)      printf '%s\n' "$HOME/.claude/skills" ;;
      antigravity) printf '%s\n' "$HOME/.gemini/config/skills" ;;
      codex)       printf '%s\n' "$HOME/.agents/skills" ;;
      *) die "invalid --target '$client'" ;;
    esac
  fi
}

resolve_agents_dest() {
  client="$1"
  if [ "$SCOPE" = "project" ]; then
    case "$client" in
      dragonfly)   printf '%s\n' ".dragonfly/agents" ;;
      opencode)    printf '%s\n' ".opencode/agents" ;;
      claude)      printf '%s\n' ".claude/agents" ;;
      antigravity|codex) printf '\n' ;;
      *) die "invalid --target '$client'" ;;
    esac
  else
    case "$client" in
      dragonfly)   printf '%s\n' "$HOME/.config/dragonfly/agents" ;;
      opencode)    printf '%s\n' "$HOME/.config/opencode/agents" ;;
      claude)      printf '%s\n' "$HOME/.claude/agents" ;;
      antigravity|codex) printf '\n' ;;
      *) die "invalid --target '$client'" ;;
    esac
  fi
}

add_unique() {
  list="$1"
  candidate="$2"
  [ -n "$candidate" ] || { printf '%s' "$list"; return 0; }
  case " $list " in
    *" $candidate "*) printf '%s' "$list" ;;
    *) printf '%s' "${list:+$list }$candidate" ;;
  esac
}

install_one() {
  src="$1"
  dst="$2"
  dst_parent=$(dirname -- "$dst")

  if [ -e "$dst" ] || [ -L "$dst" ]; then
    if [ "$FORCE" -ne 1 ]; then
      printf 'skip (exists, use --force to replace): %s\n' "$dst"
      return 0
    fi
    if [ "$DRY_RUN" -eq 1 ]; then
      printf '[dry-run] rm -rf %s\n' "$dst"
    else
      rm -rf -- "$dst"
    fi
  fi

  if [ "$DRY_RUN" -eq 1 ]; then
    printf '[dry-run] mkdir -p %s\n' "$dst_parent"
    if [ "$MODE" = "symlink" ]; then
      printf '[dry-run] ln -s %s %s\n' "$src" "$dst"
    else
      printf '[dry-run] cp -R %s %s\n' "$src" "$dst"
    fi
    return 0
  fi

  mkdir -p -- "$dst_parent"
  if [ "$MODE" = "symlink" ]; then
    ln -s -- "$src" "$dst"
  else
    cp -R -- "$src" "$dst"
  fi
  printf 'installed (%s): %s -> %s\n' "$MODE" "$dst" "$src"
}

if [ -z "$DEST_OVERRIDE" ] && [ -z "$TARGET" ]; then
  die "either --target or --dest is required (see --help)"
fi

CLIENTS=""
if [ -z "$DEST_OVERRIDE" ]; then
  case "$TARGET" in
    all)
      CLIENTS="dragonfly opencode claude antigravity codex"
      ;;
    dragonfly|opencode|claude|antigravity|codex)
      CLIENTS="$TARGET"
      ;;
    *)
      die "invalid --target '$TARGET' (expected dragonfly, opencode, claude, antigravity, codex, or all)"
      ;;
  esac
fi

if [ "$KIND" = "skills" ] || [ "$KIND" = "all" ]; then
  [ -d "$SKILLS_SRC" ] || die "skills source directory not found: $SKILLS_SRC"
  if [ -n "$SINGLE_SKILL" ]; then
    [ -d "$SKILLS_SRC/$SINGLE_SKILL" ] || die "skill not found: $SINGLE_SKILL"
    SKILL_LIST="$SINGLE_SKILL"
  else
    SKILL_LIST=""
    for d in "$SKILLS_SRC"/*; do
      [ -d "$d" ] || continue
      name=$(basename "$d")
      SKILL_LIST="${SKILL_LIST:+$SKILL_LIST }$name"
    done
  fi
  [ -n "$SKILL_LIST" ] || die "no skills found under $SKILLS_SRC"

  SKILL_DESTS=""
  if [ -n "$DEST_OVERRIDE" ]; then
    SKILL_DESTS="$DEST_OVERRIDE"
  else
    for c in $CLIENTS; do
      SKILL_DESTS=$(add_unique "$SKILL_DESTS" "$(resolve_skills_dest "$c")")
    done
  fi

  for dest in $SKILL_DESTS; do
    for skill in $SKILL_LIST; do
      install_one "$SKILLS_SRC/$skill" "$dest/$skill"
    done
  done
fi

if [ "$KIND" = "agents" ] || [ "$KIND" = "all" ]; then
  [ -d "$AGENTS_SRC" ] || die "agents source directory not found: $AGENTS_SRC"
  if [ -n "$SINGLE_AGENT" ]; then
    [ -f "$AGENTS_SRC/$SINGLE_AGENT.md" ] || die "agent not found: $SINGLE_AGENT"
    AGENT_LIST="$SINGLE_AGENT"
  else
    AGENT_LIST=""
    for f in "$AGENTS_SRC"/*.md; do
      [ -f "$f" ] || continue
      name=$(basename "$f" .md)
      AGENT_LIST="${AGENT_LIST:+$AGENT_LIST }$name"
    done
  fi
  [ -n "$AGENT_LIST" ] || die "no agents found under $AGENTS_SRC"

  AGENT_DESTS=""
  if [ -n "$DEST_OVERRIDE" ]; then
    AGENT_DESTS="$DEST_OVERRIDE"
  else
    for c in $CLIENTS; do
      d=$(resolve_agents_dest "$c")
      AGENT_DESTS=$(add_unique "$AGENT_DESTS" "$d")
    done
  fi

  for dest in $AGENT_DESTS; do
    for agent in $AGENT_LIST; do
      install_one "$AGENTS_SRC/$agent.md" "$dest/$agent.md"
    done
  done
fi
