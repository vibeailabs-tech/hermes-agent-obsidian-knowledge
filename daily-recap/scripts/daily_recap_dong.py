#!/usr/bin/env python3
"""Midnight fire. Closes the calendar day that just ended."""

import os
import runpy
from pathlib import Path

os.environ["DAILY_RECAP_MODE"] = "dong"
runpy.run_path(str(Path(__file__).with_name("daily_recap_gather.py")), run_name="__main__")
