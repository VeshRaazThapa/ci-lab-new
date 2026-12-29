#!/bin/sh
# Starts an image, waits for its HEALTHCHECK and removes the container again.
# Usage: check-image.sh [docker run options] IMAGE
set -eu

container=$(docker create "$@")
trap 'docker rm --force "$container" >/dev/null' EXIT
docker start "$container" >/dev/null

seconds=0
while [ "$seconds" -lt 90 ]; do
  state=$(docker inspect --format '{{.State.Status}} {{.State.Health.Status}}' "$container")
  case $state in
    "running healthy") echo "healthy after ${seconds}s"; exit 0 ;;
    "running starting") sleep 1; seconds=$((seconds + 1)) ;;
    *) break ;;
  esac
done

docker logs "$container"
echo "not healthy after ${seconds}s: $state" >&2
exit 1
