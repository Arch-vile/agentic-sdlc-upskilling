#!/bin/sh
# Presence check only: no YAML parser, timestamp validation, or auto-fixes.
# Scan tracked Markdown, including unchanged files. Read working-tree content.
if [ "${1-}" != "--files" ]; then
    cd "$(git rev-parse --show-toplevel)" || exit 0
    git ls-files -z -- '*.md' '*.mdx' |
        xargs -0 sh scripts/check-okf.sh --files
    exit 0
fi
shift

for file do
    # Skip deleted files and symlink aliases of other documents.
    [ -f "$file" ] && [ ! -L "$file" ] || continue
    if ! awk '
        { sub(/\r$/, "") }
        NR == 1 { if ($0 != "---") exit; next }
        $0 == "---" { closed = 1; exit }
        /^generated:[[:space:]]*$/ { generated = 1; next }
        generated && /^[^[:space:]#]/ { generated = 0 }
        generated && /^[[:space:]]+by:[[:space:]]*[^[:space:]#]/ { by = 1 }
        generated && /^[[:space:]]+at:[[:space:]]*[^[:space:]#]/ { at = 1 }
        END { exit !(closed && by && at) }
    ' "$file"; then
        printf 'WARNING: %s: missing OKF generated.by / generated.at front matter.\n' "$file" >&2
        printf '  See .agents/skills/markdown-writer/SKILL.md; preserve human verification and never invent it.\n' >&2
    fi
done

# Advisory only: missing metadata must never block a commit.
exit 0
