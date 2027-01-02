#!/data/data/com.termux/files/usr/bin/bash
set -e
pkg update -y
pkg install -y python
mkdir -p "$HOME/LocalAI"
echo "Bridge files are in the LocalAI-Agent GitHub repository."
echo "Copy bridge/bridge.py into ~/LocalAI/bridge.py, then run:"
echo "python ~/LocalAI/bridge.py"
