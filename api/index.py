# Vercel entry point: serves the Flask API (backend/run.py) under /api.
import os
import sys

BACKEND = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "backend")
sys.path.insert(0, BACKEND)
os.chdir(BACKEND)

from run import app  # noqa: E402,F401
