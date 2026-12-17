#!/bin/bash
# Build the image and push it to Docker Hub.
# Usage: ./build_and_push.sh engemmanuel1
set -e

DOCKER_USER="${1:?Usage: ./build_and_push.sh engemmanuel1}"
IMAGE_NAME="${DOCKER_USER}/data-apps:AEHCV0"

# Run from the folder that holds this script
cd "$(dirname "$0")"

docker build -t "$IMAGE_NAME" .
docker push "$IMAGE_NAME"

echo "Pushed $IMAGE_NAME"
