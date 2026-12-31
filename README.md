# Bank Migration Tests: Lessons from TSB

In April 2018, TSB Bank in the UK moved its customers to a new IT system. The data moved successfully, but the new
system failed straight away. TSB took until December to return to normal and was fined £48.65 million. This project
rebuilds the same types of fault in a small practice app and tests for them, in Python with Playwright and Pytest.

> Harbour Bank and its customers are made up. This project is not connected to or endorsed by TSB Bank, and it does
> not claim that these tests would have prevented the failure.

![The bank has gone live although Data centre B was never tested](docs/app.png)

## Results

The same tests run on two copies of the app: one with the faults left in, and one with them repaired
(Chromium, December 30, 2026).

| Copy | Result |
|---|---|
| Faulty | 5 failed, 2 passed: every fault is caught |
| Fixed | 7 passed |

| ID | What happened at TSB | What the test checks |
|---|---|---|
| B01 | The two data centres were set up differently in places | Both show the same settings |
| B02 | On April 23, only about 10% of internet banking logins succeeded | A customer can sign in at each data centre |
| B03 | Only about 25% of the planned phone line capacity was available | All 12 planned customers can be signed in at once |
| B04 | Closely linked customers could see each other's data | A customer sees only their own account |
| B05 | Testing across both data centres together was cut | The bank cannot go live until both are tested |

On B05, the regulator said the cut test would likely have found the fault that took online banking down.

The practice app applies the capacity problem in B03 to online sign-ins instead of phone lines.
Sources are in [docs/CASE_FACTS.md](docs/CASE_FACTS.md), mainly the Financial Conduct Authority's 2022 notice.

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest -v --build faulty
pytest -v --build fixed
```

To open the app yourself, run `python app.py` (faulty) or `python app.py fixed`, then go to
http://127.0.0.1:5072. Sign in as `casey` with the password `demo-only-pass`.

## About this project

I completed this as guided training in test automation. The app, the test setup, the sign-in helper, the case
research and test B00 were prepared with an AI assistant (Claude). I completed tests B01 to B05 with step-by-step
guidance.

Jafar Al Sharab (Doc J)
