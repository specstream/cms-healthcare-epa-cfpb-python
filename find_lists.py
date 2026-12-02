"""Find SpecStream lists by words, with their row counts and prices. Free, no key.

    python find_lists.py "hazardous materials carriers texas"
    python find_lists.py texas --family hospitals
"""

import argparse

from specstream_lists import find_lists

parser = argparse.ArgumentParser(description="Find SpecStream ready lists by words")
parser.add_argument("words", nargs="+")
parser.add_argument("--family", default="", help="one family only: hospitals, nursing-homes, environmental-compliance, consumer-complaints")
args = parser.parse_args()
for found in find_lists(" ".join(args.words), family=args.family, limit=15):
    print(f"{found['rows']:>9,}  ${found['price_usd']:>9,.2f}  {found['page']}")
print("\nRead one with any recipe: --list <path>. Every path is also a page at https://specstream.ai<path>")
