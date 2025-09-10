#!/bin/bash
set -Eeuo pipefail

COMPONENT_NAME=wall-e

ls -lah .

set +eu
source install/setup.bash
set -eu

echo "Launching ${COMPONENT_NAME}"
ros2 launch ${COMPONENT_NAME} ${COMPONENT_NAME}.launch.py
