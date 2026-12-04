#!/usr/bin/env bash
# Mirror docs/wiki/ to the repository's GitHub Wiki (.wiki.git) on demand.
# Always previews the diff and requires explicit interactive confirmation before pushing.
# Usage: scripts/sync-wiki.sh [--dry-run] [--delete] [--wiki-url URL] [-m MESSAGE] [-h|--help]
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
src="$root/docs/wiki"
dry_run=false
delete_extra=false
wiki_url=""
commit_msg=""

usage() {
  cat <<'EOF'
Usage: scripts/sync-wiki.sh [OPTIONS]

Copy docs/wiki/ (Markdown files and subdirectories) into the repository's
GitHub Wiki (.wiki.git) using a temporary clone. Existing wiki pages not in
docs/wiki/ (such as Home.md) are preserved unless --delete is passed. Shows
git status and a diff preview, and requires typing 'yes' interactively before
committing and pushing.

Options:
  --dry-run           Clone, sync, and show the diff without committing or pushing
  --delete            Also delete wiki pages that do not exist under docs/wiki/
  --wiki-url URL      Override the target .wiki.git URL (default: derived from origin)
  -m, --message MSG   Custom commit message for the wiki commit
  -h, --help          Show this help message and exit
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run)
      dry_run=true
      shift
      ;;
    --delete)
      delete_extra=true
      shift
      ;;
    --wiki-url)
      [[ $# -ge 2 ]] || { echo "Error: --wiki-url requires an argument." >&2; exit 2; }
      wiki_url="$2"
      shift 2
      ;;
    -m|--message)
      [[ $# -ge 2 ]] || { echo "Error: $1 requires an argument." >&2; exit 2; }
      commit_msg="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Error: unknown option '$1'." >&2
      usage >&2
      exit 2
      ;;
  esac
done

# 1. Verify docs/wiki/ exists and has at least one Markdown file.
if [[ ! -d "$src" ]]; then
  echo "Error: $src does not exist. Create wiki pages in docs/wiki/ first." >&2
  exit 1
fi

md_count="$(find "$src" -type f -name '*.md' | wc -l | tr -d ' ')"
if [[ "$md_count" -eq 0 ]]; then
  echo "Error: $src contains no .md files to sync." >&2
  exit 1
fi

# 2. Derive .wiki.git URL from origin remote if not provided.
if [[ -z "$wiki_url" ]]; then
  origin_url="$(git -C "$root" remote get-url origin 2>/dev/null || true)"
  if [[ -z "$origin_url" ]]; then
    echo "Error: could not determine 'origin' remote URL. Pass --wiki-url explicitly." >&2
    exit 1
  fi
  wiki_url="${origin_url%.git}.wiki.git"
fi

# 3. Clone the wiki into a temporary directory.
tmpdir="$(mktemp -d)"
trap 'rm -rf "$tmpdir"' EXIT
wiki_dir="$tmpdir/wiki"

echo "Cloning wiki from: $wiki_url"
if ! git clone --quiet "$wiki_url" "$wiki_dir" 2>"$tmpdir/clone.err"; then
  cat "$tmpdir/clone.err" >&2
  cat >&2 <<EOF

Error: failed to clone $wiki_url.
Hint:
  - If this repository's GitHub Wiki has never been initialized, open the Wiki tab
    on GitHub and create an initial page first so the .wiki.git repository exists.
  - Otherwise, check your network connection and Git/SSH credentials.
EOF
  exit 1
fi

# 4. Sync docs/wiki/ into the temporary wiki clone (preserving .git, and preserving
#    existing wiki pages like Home.md unless --delete is explicitly passed).
if command -v rsync >/dev/null 2>&1; then
  if [[ "$delete_extra" == true ]]; then
    rsync -a --delete --exclude='.git' "$src/" "$wiki_dir/"
  else
    rsync -a --exclude='.git' "$src/" "$wiki_dir/"
  fi
else
  if [[ "$delete_extra" == true ]]; then
    find "$wiki_dir" -mindepth 1 -maxdepth 1 ! -name '.git' -exec rm -rf {} +
  fi
  cp -R "$src/." "$wiki_dir/"
fi

# 5. Preview changes.
echo
echo "=== Wiki status ==="
status_out="$(git -C "$wiki_dir" status --short)"
if [[ -z "$status_out" ]]; then
  echo "Wiki is already up to date with docs/wiki/."
  exit 0
fi
printf '%s\n' "$status_out"

echo
echo "=== Diff summary ==="
git -C "$wiki_dir" diff --stat

echo
echo "=== Diff preview ==="
git -C "$wiki_dir" diff

untracked="$(git -C "$wiki_dir" ls-files --others --exclude-standard)"
if [[ -n "$untracked" ]]; then
  echo
  echo "=== New files to add ==="
  printf '%s\n' "$untracked"
fi

if [[ "$dry_run" == true ]]; then
  echo
  echo "Dry run complete. No commit or push was performed."
  exit 0
fi

# 6. Require explicit interactive confirmation before committing and pushing.
if [[ ! -t 0 ]]; then
  echo >&2
  echo "Error: refusing to push in non-interactive mode. Run interactively or pass --dry-run." >&2
  exit 1
fi

echo
printf "Type 'yes' to commit and push these changes to %s: " "$wiki_url"
IFS= read -r reply
if [[ "$reply" != "yes" ]]; then
  echo "Aborted. Nothing was committed or pushed."
  exit 1
fi

# 7. Commit and push.
if [[ -z "$commit_msg" ]]; then
  src_sha="$(git -C "$root" rev-parse --short HEAD 2>/dev/null || echo "working-tree")"
  commit_msg="Sync docs/wiki from ${src_sha}"
fi

git -C "$wiki_dir" add -A
git -C "$wiki_dir" commit -m "$commit_msg"
git -C "$wiki_dir" push origin HEAD

echo "Wiki synced successfully to $wiki_url."
