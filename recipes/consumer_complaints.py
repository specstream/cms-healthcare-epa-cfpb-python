"""Companies with consumer complaints to the CFPB: counts by year, timely responses, relief, top product and issue.

    python recipes/consumer_complaints.py
    python recipes/consumer_complaints.py --list /data/consumer-complaints/product/mortgage
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

# A product list such as /data/consumer-complaints/product/mortgage counts that product's complaints, so it has its own
# columns; the table shows whichever of these the list has.
recipe('/data/consumer-complaints', [
    'Company', 'Product',
    'Complaints, last 12 months', 'Complaints about the product, last 12 months',
    'Complaints, last 3 years', 'Complaints about the product, last 3 years',
    'Responded on time (%)', 'Closed with relief (%)', 'Top product', 'Top issue',
])
