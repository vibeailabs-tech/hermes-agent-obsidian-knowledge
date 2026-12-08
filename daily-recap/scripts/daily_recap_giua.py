#!/usr/bin/env python3
"""Noon fire. Forces the midday window even if the machine wakes up late."""

import os
import runpy
from pathlib import Path

os.environ["DAILY_RECAP_MODE"] = "giua"
runpy.run_path(str(Path(__file__).with_name("daily_recap_gather.py")), run_name="__main__")
