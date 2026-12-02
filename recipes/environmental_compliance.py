"""US facilities with EPA ECHO enforcement actions and penalties over five years, by state and industry.

    python recipes/environmental_compliance.py
    python recipes/environmental_compliance.py --list /data/environmental-compliance/state/texas
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/environmental-compliance', ['Facility', 'City', 'State', 'Industry', 'Programs', 'Compliance status', 'Penalties, five years', 'Latest penalty amount', 'Latest enforcement action'])
