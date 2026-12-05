#!/bin/bash
# Reassemble the SIGHT ONNX weights from their .partNN chunks.
# Usage: bash join_weights.sh   (run from anywhere; writes next to itself)
set -e
cd "$(dirname "$0")"
cat p-turbo.onnx.part* > p-turbo.onnx
echo "988d7b349819624474a4a2fbfc7182a6  p-turbo.onnx" | md5sum -c -
cat p-turbo-int8.onnx.part* > p-turbo-int8.onnx
echo "bc52e59bb72d06d3d647739733e67725  p-turbo-int8.onnx" | md5sum -c -
cat p-max.onnx.part* > p-max.onnx
echo "c46c9d00f23efc72a9a376b45e3c0d48  p-max.onnx" | md5sum -c -
cat x-max.onnx.part* > x-max.onnx
echo "6aeaaae2c3593790862812db1f4659a0  x-max.onnx" | md5sum -c -
cat x-turbo.onnx.part* > x-turbo.onnx
echo "aca437d8f3dbb042fb5d469606e8438f  x-turbo.onnx" | md5sum -c -
cat x-turbo-int8.onnx.part* > x-turbo-int8.onnx
echo "f8f6599635bbcbed1f415060aa1b8771  x-turbo-int8.onnx" | md5sum -c -
cat sight-2.0-legacy.onnx.part* > sight-2.0-legacy.onnx
echo "9099bb6cf6d14df1f8d7d06476910404  sight-2.0-legacy.onnx" | md5sum -c -
echo "All weights reassembled and md5-verified."
