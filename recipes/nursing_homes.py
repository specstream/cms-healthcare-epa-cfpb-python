"""US nursing homes from CMS: ownership, beds, star ratings, fines and citations with harm over 3 years.

    python recipes/nursing_homes.py
    python recipes/nursing_homes.py --list /data/nursing-homes/state/florida/fined
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/nursing-homes', ['Name', 'City', 'State', 'Ownership type', 'Certified beds', 'Overall rating', 'Fines, last 3 years', 'Fine total, last 3 years', 'Citations with harm or jeopardy'])
