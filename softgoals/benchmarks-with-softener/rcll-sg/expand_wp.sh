#!/usr/bin/env bash
# Expand the workpiece objects of a PDDL problem and add the workpiece chain facts.
#
# Usage:
#   ./expand_workpieces.sh problem.pddl                 # result on stdout
#   ./expand_workpieces.sh problem.pddl new-problem.pddl  # result in a new file
#
# Edits made:
#   1. "wp1  - workpiece"  ->  "wp1 wp2 ... wp16 - workpiece"   (in :objects)
#   2. right after "(:init" adds (next-free-wp wp1) and (next-wp wpI wpI+1) facts
#   3. for wp2..wp16 also adds the six "empty workpiece" facts (base, cap and
#      ring1-3 colors set to *_NONE, plus wp-unused)

set -euo pipefail

N=16   # number of workpieces

in="${1:?Usage: $0 problem.pddl [output.pddl]}"
out="${2:-}"

[[ -f "$in" ]] || { echo "error: $in not found" >&2; exit 1; }

# Build "wp1 wp2 ... wpN" and "(next-wp wp1 wp2) ... (next-wp wpN-1 wpN)"
wps=""
nexts=""
for ((i = 1; i <= N; i++)); do
  wps+="wp$i "
  if ((i < N)); then
    nexts+="(next-wp wp$i wp$((i + 1))) "
  fi
done
wps="${wps% }"
nexts="${nexts% }"

# Backslash + newline: a line break inside a sed replacement (works in GNU and BSD sed)
nl=$'\\\n'

# Six facts per workpiece for wp2..wpN (wp1 is excluded), one per line.
# Each fact starts with a line break + indent, so it can be appended to $nexts.
facts=""
for ((i = 2; i <= N; i++)); do
  for spec in "wp-base-color BASE_NONE" "wp-cap-color CAP_NONE" \
              "wp-ring1-color RING_NONE" "wp-ring2-color RING_NONE" \
              "wp-ring3-color RING_NONE"; do
    read -r pred val <<< "$spec"
    facts+="${nl}  ($pred wp$i $val)"
  done
  facts+="${nl}  (wp-unused wp$i)"
done

obj_pattern='(^|[[:space:]])wp1[[:space:]]+-[[:space:]]+workpiece'

grep -Eq "$obj_pattern" "$in" || echo "warning: 'wp1 - workpiece' not found in $in" >&2
grep -q '(:init' "$in"        || echo "warning: '(:init' not found in $in" >&2

run_sed() {
  sed -E \
    -e "s/${obj_pattern}/\1${wps} - workpiece/" \
    -e "s/\(:init/(:init${nl}  (next-free-wp wp1)${nl}  ${nexts}${facts}/" \
    "$in"
}

if [[ -n "$out" ]]; then
  run_sed > "$out"
else
  run_sed
fi