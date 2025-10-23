#!/bin/bash
source ../venv/bin/activate
python ../backend/ingest.py
python ../backend/embed.py
python ../backend/rag_engine.py
