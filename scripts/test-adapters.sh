#!/bin/sh
set -eu

source_root=${1:-"$HOME/.agents"}
test_root=$(mktemp -d "${TMPDIR:-/tmp}/agent-adapters.XXXXXX")
trap 'rm -rf "$test_root"' EXIT HUP INT TERM

make_fixture() {
  name=$1
  root="$test_root/$name"
  mkdir -p "$root/agents"
  cp "$source_root/adapters.yaml" "$root/agents/"
  cp -R "$source_root/prompts" "$source_root/commands" "$root/agents/"
  mkdir -p "$root/agents/skills"
  for skill in "$source_root"/skills/*; do
    if [ -f "$skill/SKILL.md" ]; then cp -R "$skill" "$root/agents/skills/"; fi
  done
  printf '%s\n' 'Body fidelity: Arc<Mutex<T>>; <id>; &; $ARGUMENTS.' >> "$root/agents/prompts/oracle.md"
  printf '%s\n' '# Test instructions' > "$root/agents/AGENTS.md"
  printf '%s\n' '---' 'description: "Special: # safe"' '---' '' 'Special command.' \
    > "$root/agents/commands/special.md"
}

run_generator() {
  name=$1
  mode=$2
  root="$test_root/$name"
  AGENTS_ROOT="$root/agents" ADAPTER_HOME="$root/home" \
    uv run --script "$source_root/scripts/generate_adapters.py" \
    "$root/agents/adapters.yaml" "$mode"
}

run_config() {
  name=$1
  config=$2
  mode=$3
  root="$test_root/$name"
  AGENTS_ROOT="$root/agents" ADAPTER_HOME="$root/home" \
    uv run --script "$source_root/scripts/generate_adapters.py" "$config" "$mode"
}

run_validator() {
  name=$1
  root="$test_root/$name"
  AGENTS_ROOT="$root/agents" ADAPTER_HOME="$root/home" \
    uv run --script "$source_root/scripts/generate_adapters.py" \
    "$root/agents/adapters.yaml" --validate-skills
}

make_fixture first
make_fixture second
run_generator first --apply >/dev/null
run_generator first --check >/dev/null
run_validator first >/dev/null
run_generator second --apply >/dev/null

diff -r "$test_root/first/home" "$test_root/second/home" >/dev/null
cmp "$test_root/first/agents/generated-adapters.yaml" \
  "$test_root/second/agents/generated-adapters.yaml" >/dev/null
test "$(readlink "$test_root/first/home/.claude/CLAUDE.md")" = "../../agents/AGENTS.md"
test ! -e "$test_root/first/home/.claude/skills"
test ! -e "$test_root/first/home/.claude/commands/research.md"
grep "^description: 'Special: # safe'$" \
  "$test_root/first/home/.config/opencode/commands/special.md" >/dev/null
if rg -F '<!-- Generated from ~/.agents; edit the canonical source instead. -->' \
  "$test_root/first/home" >/dev/null; then
  echo 'legacy marker remains in generated output' >&2
  exit 1
fi
test ! -e "$test_root/first/home/.codex/prompts/research.md"

mkdir -p "$test_root/first/home/.claude/commands"
printf '%s\n' collision > "$test_root/first/home/.claude/commands/oracle.md"
if run_generator first --check >/dev/null 2>&1; then
  echo 'ordinary adapter check missed a skill/command collision' >&2
  exit 1
fi
if run_validator first >/dev/null 2>&1; then
  echo 'skill/command collision check unexpectedly passed' >&2
  exit 1
fi
rm "$test_root/first/home/.claude/commands/oracle.md"
run_generator first --check >/dev/null

oracle="$test_root/first/home/.claude/agents/oracle.md"
grep '^tools: Read, Grep, Glob, WebSearch, WebFetch, Skill$' "$oracle" >/dev/null
grep '^tools: Read, Write, Edit, Bash, Glob, Grep, Skill, WebSearch, WebFetch$' \
  "$test_root/first/home/.claude/agents/ai-apple-engineer.md" >/dev/null
grep '^tools: Read, Grep, Glob, Write, Edit, WebSearch, WebFetch, Skill, Bash$' \
  "$test_root/first/home/.claude/agents/ai-architect.md" >/dev/null
grep '^tools: Read, Write, Edit, Bash, Glob, Grep, Skill$' \
  "$test_root/first/home/.claude/agents/apple-engineer.md" >/dev/null
for reviewer in apple-reviewer ml-reviewer full-reviewer; do
  grep '^tools: Read, Glob, Grep, Skill$' \
    "$test_root/first/home/.claude/agents/$reviewer.md" >/dev/null
  if sed -n '2,/^---$/p' \
    "$test_root/first/home/.junie/agents/$reviewer.md" | \
    grep '^- shell$' >/dev/null; then
    echo "$reviewer retained Junie shell access" >&2
    exit 1
  fi
  grep -A3 '^permissions:$' \
    "$test_root/first/home/.config/opencode/agents/$reviewer.md" | \
    grep '^  shell: deny$' >/dev/null
done
grep '^tools: Read, Glob, Grep, Bash, Skill$' \
  "$test_root/first/home/.claude/agents/python-reviewer.md" >/dev/null
grep -A3 '^permissions:$' "$test_root/first/home/.config/opencode/agents/oracle.md" | \
  grep '^  shell: deny$' >/dev/null
grep -A6 '^tools:$' "$test_root/first/home/.junie/agents/python-reviewer.md" | \
  grep '^\- shell$' >/dev/null

# Deliberate metacharacters in a fixture prove prompt body fidelity, independent
# of editorial wording in real skill descriptions.
grep -F 'Body fidelity: Arc<Mutex<T>>; <id>; &; $ARGUMENTS.' "$oracle" >/dev/null

make_fixture invalid-web
sed 's/^web: true$/web: invalid/' \
  "$test_root/invalid-web/agents/prompts/ai-apple-engineer.md" \
  > "$test_root/invalid-web/agents/prompts/ai-apple-engineer.md.new"
mv "$test_root/invalid-web/agents/prompts/ai-apple-engineer.md.new" \
  "$test_root/invalid-web/agents/prompts/ai-apple-engineer.md"
if run_generator invalid-web --check >/dev/null 2>&1; then
  echo 'non-boolean web capability was accepted' >&2
  exit 1
fi

make_fixture unmanaged
mkdir -p "$test_root/unmanaged/home/.claude/agents"
printf '%s\n' unmanaged > "$test_root/unmanaged/home/.claude/agents/oracle.md"
if run_generator unmanaged --apply >/dev/null 2>&1; then
  echo 'unmanaged marker-free file was adopted' >&2
  exit 1
fi
test "$(cat "$test_root/unmanaged/home/.claude/agents/oracle.md")" = unmanaged
test ! -e "$test_root/unmanaged/agents/generated-adapters.yaml"

manifest="$test_root/first/agents/generated-adapters.yaml"
manifest_before=$(cksum "$manifest")
librarian="$test_root/first/home/.claude/agents/librarian.md"
librarian_before=$(cksum "$librarian")
printf '%s\n' edited >> "$oracle"
if run_generator first --apply >/dev/null 2>&1; then
  echo 'edited owned file was overwritten' >&2
  exit 1
fi
test "$manifest_before" = "$(cksum "$manifest")"
test "$librarian_before" = "$(cksum "$librarian")"
cp "$test_root/second/home/.claude/agents/oracle.md" "$oracle"

cp "$manifest" "$manifest.valid"
sed 's/version: 1/version: 2/' "$manifest.valid" > "$manifest"
if run_generator first --check >/dev/null 2>&1; then
  echo 'malformed manifest was accepted' >&2
  exit 1
fi
mv "$manifest.valid" "$manifest"

outside_config="$test_root/first/agents/adapters-outside.yaml"
sed "s#  claude: ~/.claude/agents#  claude: $test_root/outside#" \
  "$test_root/first/agents/adapters.yaml" > "$outside_config"
if run_config first "$outside_config" --check >/dev/null 2>&1; then
  echo 'target outside ADAPTER_HOME was accepted' >&2
  exit 1
fi
test ! -e "$test_root/outside/oracle.md"

rm "$manifest"
if run_generator first --check >/dev/null 2>&1; then
  echo 'missing manifest was not reported as drift' >&2
  exit 1
fi
run_generator first --apply >/dev/null
cmp "$manifest" "$test_root/second/agents/generated-adapters.yaml" >/dev/null

cp "$manifest" "$test_root/old-manifest.yaml"
cp "$oracle" "$test_root/old-oracle.md"
printf '%s\n' 'Canonical oracle change.' >> "$test_root/first/agents/prompts/oracle.md"
printf '%s\n' 'Canonical librarian change.' >> "$test_root/first/agents/prompts/librarian.md"
run_generator first --apply >/dev/null
cp "$oracle" "$test_root/desired-oracle.md"
cp "$manifest" "$test_root/desired-manifest.yaml"
cp "$test_root/old-manifest.yaml" "$manifest"
cp "$test_root/old-oracle.md" "$oracle"
run_generator first --apply >/dev/null
cmp "$oracle" "$test_root/desired-oracle.md" >/dev/null
cmp "$manifest" "$test_root/desired-manifest.yaml" >/dev/null

rm "$test_root/first/agents/prompts/librarian.md"
run_generator first --apply >/dev/null
test ! -e "$test_root/first/home/.claude/agents/librarian.md"
test ! -e "$test_root/first/home/.junie/agents/librarian.md"
test ! -e "$test_root/first/home/.config/opencode/agents/librarian.md"
if rg -F '/librarian.md:' "$manifest" >/dev/null; then
  echo 'stale manifest entries remain' >&2
  exit 1
fi
run_generator first --check >/dev/null

make_fixture scoped
# Generate an old-layout manifest before retiring only its three owned wrappers.
sed '/command_directories:/a\
  codex: ~/.codex/prompts
' "$test_root/scoped/agents/adapters.yaml" > "$test_root/scoped/agents/legacy.yaml"
run_config scoped "$test_root/scoped/agents/legacy.yaml" --apply >/dev/null
printf '%s\n' 'unrelated user edit' >> "$test_root/scoped/home/.claude/agents/oracle.md"
cp "$test_root/scoped/home/.claude/agents/oracle.md" "$test_root/scoped/oracle-before.md"
AGENTS_ROOT="$test_root/scoped/agents" ADAPTER_HOME="$test_root/scoped/home" \
  uv run --script "$source_root/scripts/generate_adapters.py" \
  "$test_root/scoped/agents/adapters.yaml" --apply --target codex >/dev/null
for command in research plan implement; do
  test ! -e "$test_root/scoped/home/.codex/prompts/$command.md"
done
# An unselected Codex command is also preserved, despite no remaining renderer.
test -f "$test_root/scoped/home/.codex/prompts/special.md"
grep 'home/.codex/prompts/special.md:' "$test_root/scoped/agents/generated-adapters.yaml" >/dev/null
cmp "$test_root/scoped/oracle-before.md" "$test_root/scoped/home/.claude/agents/oracle.md" >/dev/null
AGENTS_ROOT="$test_root/scoped/agents" ADAPTER_HOME="$test_root/scoped/home" \
  uv run --script "$source_root/scripts/generate_adapters.py" \
  "$test_root/scoped/agents/adapters.yaml" --check --target codex >/dev/null
mkdir -p "$test_root/scoped/agents/skills/synced/account/duplicate"
cp "$test_root/scoped/agents/skills/oracle/SKILL.md" "$test_root/scoped/agents/skills/synced/account/duplicate/SKILL.md"
if run_validator scoped >/dev/null 2>&1; then
  echo 'nested synced skill tree was accepted' >&2
  exit 1
fi

echo 'adapter behavioral tests passed'
