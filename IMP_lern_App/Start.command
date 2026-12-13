#!/bin/zsh
# Doppelklick startet den lokalen Lernserver und oeffnet die Website.
cd "$(dirname "$0")"
exec python3 serve.py
