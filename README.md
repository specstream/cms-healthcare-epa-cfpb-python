# CMS hospitals and nursing homes, EPA enforcement and CFPB complaints in Python

Python recipes for four US regulator datasets, kept by [SpecStream](https://specstream.ai/data/hospitals?src=gh-cms-epa-cfpb), the live web data engine: Medicare hospitals with their star ratings and payment penalties, CMS nursing homes with their fines and harm citations, EPA ECHO facilities with enforcement actions and penalties, and the companies consumers complain about to the CFPB. Every row carries the official page it was read from. Standard library only, no key for the free sample.

| Dataset | Rows on December 2, 2026 | Period | Page |
|---|---|---|---|
| US hospitals | 5,435 | Medicare records as of October 26, 2026 | [/data/hospitals](https://specstream.ai/data/hospitals) |
| US nursing homes | 14,686 | facilities as of October 1, 2026; fines and citations over 3 years | [/data/nursing-homes](https://specstream.ai/data/nursing-homes) |
| Facilities with EPA enforcement actions and penalties | 58,155 | November 16, 2021 to November 15, 2026 | [/data/environmental-compliance](https://specstream.ai/data/environmental-compliance) |
| Companies with consumer complaints to the CFPB | 5,422 | complaints received November 30, 2023 to November 30, 2026 | [/data/consumer-complaints](https://specstream.ai/data/consumer-complaints) |

Each recipe prints its list's live count first, so you see today's number.

## Run

```bash
git clone https://github.com/specstream/cms-healthcare-epa-cfpb-python
cd cms-healthcare-epa-cfpb-python

python recipes/hospitals.py                  # no key, no install
python recipes/nursing_homes.py
python recipes/environmental_compliance.py
python recipes/consumer_complaints.py
```

```
Companies with consumer complaints to the CFPB: 5,422 rows, complaints received by the CFPB from November 30, 2023 to November 30, 2026
https://specstream.ai/data/consumer-complaints

Company                                 Complaints, last 12 months  Complaints, last 3 years  Responded on time (%)  Closed with relief (%)  ...
TransUnion Intermediate Holdings, Inc.  2361928                     4636507                   99.9                   55
Equifax, Inc.                           2036689                     4343513                   99.9                   51.7
```

Without a key, each prints the 10 newest rows. Narrow any dataset by state, rating, ownership, industry or product:

```bash
python find_lists.py texas --family hospitals
#       470  $    23.50  /data/hospitals/state/texas
#       192  $    15.00  /data/hospitals/state/texas/excess-readmissions
python find_lists.py florida --family nursing-homes
#       694  $    34.70  /data/nursing-homes/state/florida
#       259  $    15.00  /data/nursing-homes/state/florida/fined
python find_lists.py texas --family environmental-compliance
#     3,707  $   117.07  /data/environmental-compliance/state/texas
#       204  $    15.00  /data/environmental-compliance/industry/2111-oil-and-gas-extraction/texas
python find_lists.py mortgage --family consumer-complaints
#     1,255  $    62.75  /data/consumer-complaints/product/mortgage
#       649  $    32.45  /data/consumer-complaints/product/mortgage/issue/trouble-during-payment-process

python recipes/hospitals.py --list /data/hospitals/rating/one-star
python recipes/nursing_homes.py --list /data/nursing-homes/state/florida/fined
python recipes/environmental_compliance.py --list /data/environmental-compliance/state/texas
python recipes/consumer_complaints.py --list /data/consumer-complaints/product/mortgage
```

With a key, pull the rows and write a CSV:

```bash
export SPECSTREAM_API_KEY=your_key
python recipes/nursing_homes.py --list /data/nursing-homes/rating/one-star --rows --max-cents 0      # only prices them
python recipes/nursing_homes.py --list /data/nursing-homes/rating/one-star --rows --max-cents 2000 --csv one-star.csv
```

## A weekly feed

```bash
# cron: every Monday at 8
0 8 * * 1  cd /path/to/cms-healthcare-epa-cfpb-python && SPECSTREAM_API_KEY=... python recipes/environmental_compliance.py --list /data/environmental-compliance/state/texas --rows --new-only --max-cents 300 --csv new-epa-actions.csv
```

Each run takes only the rows your key has not had. An environmental consultant sees each newly penalized facility in their state once; a healthcare staffing firm or a senior care operator works the nursing homes with fines; a fintech compliance team or a debt buyer tracks the companies drawing complaints by product.

## The rows, in code

```python
from specstream_lists import describe, sample, find_lists, rows, write_csv

describe("/data/nursing-homes")                          # rows, columns, period, last update
sample("/data/hospitals")                                # the 10 newest rows, free
find_lists("texas", family="environmental-compliance")   # sub-lists by state and industry
rows("/data/consumer-complaints", max_cents=0)           # only prices the rows waiting
rows("/data/environmental-compliance", max_cents=500, new_only=True)   # only the rows your key has not had
```

`specstream_lists.py` is one file, standard library only, Python 3.9+. `rows` reads `SPECSTREAM_API_KEY` (Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace)) and never spends more than `max_cents`. A row costs 5¢ the first time your account takes it, and a row it had comes again free. The same file also has `web_search()` and `extract()` for the live web.

## Prices

| | Price |
|---|---|
| Free sample and list search | free, no key |
| Rows by API | 5¢ a row the first time, free after |
| A whole list as CSV or Excel, from its page | 5¢ a row for the first 2,000 rows and 1¢ after, $15 at least |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |
| Free credit when you sign up | $2, which is 2,000 fast searches, no card |
| Fast web search / Extract API | $1 per 1,000 searches / $0.80 per 1,000 pages |

## Links

* Hospitals: [specstream.ai/data/hospitals](https://specstream.ai/data/hospitals)
* Nursing homes: [specstream.ai/data/nursing-homes](https://specstream.ai/data/nursing-homes)
* EPA enforcement: [specstream.ai/data/environmental-compliance](https://specstream.ai/data/environmental-compliance)
* CFPB complaints: [specstream.ai/data/consumer-complaints](https://specstream.ai/data/consumer-complaints)
* For healthcare staffing: [specstream.ai/for/healthcare-staffing](https://specstream.ai/for/healthcare-staffing)
* For environmental engineering: [specstream.ai/for/environmental-engineering](https://specstream.ai/for/environmental-engineering)
* For fintech and consumer lending: [specstream.ai/for/fintech-consumer-lending](https://specstream.ai/for/fintech-consumer-lending)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Related data and plans

* Open sample with a DOI: [FDA warning letters December 2024 to November 2026](https://zenodo.org/records/24814053)
* Vendor due diligence for health and finance teams: [due diligence answers](https://specstream.ai/compliance-ddq) and [NIS2 vendor monitoring](https://specstream.ai/nis2-vendor-monitoring)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Live web search and page text inside Clay tables: [specstream.ai/integrations/clay](https://specstream.ai/integrations/clay)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT. The data keeps the terms of its official source.
