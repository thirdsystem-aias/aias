#!/bin/bash
# push_checked.sh -- the only way this study's sheet pushes. It pushes the named refs and nothing else, all or none, then
# asks the server (git ls-remote) and ends with an error unless the server shows the very commit, or tag object, that was
# pushed. Every block of the sheet starts with "set -eo pipefail", so nothing after a failed push can run.
#   CONTROL=yes push_checked.sh LOCAL_REF REMOTE_REF [LOCAL_REF REMOTE_REF ...]     pushes, then looks
#   push_checked.sh --seen LOCAL_REF REMOTE_REF [...]                               looks only: a later block starts with it
# PUSH_REMOTE names the remote (origin if not set). Never --all, --mirror or --tags.
set -eo pipefail
push=yes
if [ "$1" = "--seen" ]; then push=no; shift; fi
if [ "$push" = "yes" ] && [ "$CONTROL" != "yes" ]; then echo "REFUSED: CONTROL=yes is not set. Only the control chat pushes"; exit 2; fi
if [ $# -lt 2 ] || [ $(( $# % 2 )) -ne 0 ]; then echo "use: push_checked.sh [--seen] LOCAL_REF REMOTE_REF [LOCAL_REF REMOTE_REF ...]"; exit 2; fi
remote="${PUSH_REMOTE:-origin}"
pairs=("$@")
if [ "$push" = "yes" ]; then
  specs=()
  i=0
  while [ $i -lt ${#pairs[@]} ]; do
    specs+=("${pairs[$i]}:${pairs[$((i+1))]}")
    i=$((i+2))
  done
  git push --atomic "$remote" "${specs[@]}"
fi
i=0
while [ $i -lt ${#pairs[@]} ]; do
  want="$(git rev-parse "${pairs[$i]}")"
  got="$(git ls-remote "$remote" "${pairs[$((i+1))]}" | awk -v r="${pairs[$((i+1))]}" '$2 == r {print $1}')"
  if [ "$want" != "$got" ]; then echo "STOP: the server does not show $want at ${pairs[$((i+1))]} (it shows: ${got:-nothing})"; exit 3; fi
  if [ "$push" = "yes" ]; then echo "PUSHED AND SEEN ON THE SERVER: ${pairs[$((i+1))]} $want"; else echo "SEEN ON THE SERVER: ${pairs[$((i+1))]}"; fi
  i=$((i+2))
done
