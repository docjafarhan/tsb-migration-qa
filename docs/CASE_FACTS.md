# TSB Bank, April 2018: case facts

Main source: Financial Conduct Authority (FCA) final notice to TSB Bank plc, December 2022
([notice](https://www.fca.org.uk/publication/final-notices/tsb-bank-plc-2022.pdf),
[FCA announcement](https://www.fca.org.uk/news/press-releases/tsb-fined-48m-operational-resilience-failings)).

## What it cost

| Fact | Figure |
|---|---|
| Customers | About 5.2 million; a significant proportion were affected |
| Return to normal | December 2018, about eight months later |
| Complaints | 225,492 between April 22, 2018 and April 7, 2019 (paragraph 4.26) |
| Paid to customers | £32,705,762 (paragraph 4.26) |
| Fines | £48.65 million: £29.75 million FCA, £18.9 million Prudential Regulation Authority |

## What went wrong, and the test for it

| Finding | Source | Test |
|---|---|---|
| The two data centres were meant to be identical but were set up differently in places | [TSB's response, reported by ITPro](https://www.itpro.com/business-strategy/digital-transformation/354155/tsbs-it-disaster-pinned-on-big-bang-approach-to) | B01 |
| On April 23, only about 10% of internet banking logins succeeded | FCA 4.9 | B02 |
| Only about 25% of the planned telephone line capacity was available | FCA 4.11 | B03 |
| Closely linked customers could see each other's data; 440 were affected | FCA 4.7 | B04 |
| Testing across both data centres together was cut in February 2018. The FCA says it would likely have found the fault that took online banking down | FCA 2.14 | B05 |

## Points to state carefully

- The customer data itself moved successfully. The new platform failed right after the move.
- An independent review by the law firm Slaughter and May blamed testing only one data centre. TSB disagreed
  with parts of that review ([ITPro](https://www.itpro.com/business-strategy/digital-transformation/354155/tsbs-it-disaster-pinned-on-big-bang-approach-to),
  [Data Center Dynamics](https://www.datacenterdynamics.com/en/news/major-tsb-banking-outage-be-blamed-failure-test-data-center-ahead-it-migration/)).
- The 25% figure was for telephone lines. The practice app applies the idea to online sign-ins.

## How the practice app differs

Harbour Bank is fictional and much simpler. These tests catch the same types of fault. They do not prove
what would have happened at TSB.
