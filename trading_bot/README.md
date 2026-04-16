
## Note on Testnet Access

While working on this, Binance Futures testnet was redirecting to the main Binance login (accounts.binance.com), which requires identity verification in my region.

As a result, I wasn’t able to consistently obtain API keys for live execution. The code is complete and designed to work with Binance Futures Testnet APIs.

Sample logs are included to illustrate the expected behavior for MARKET and LIMIT orders.

# Simple Binance Futures Testnet Bot

Built this mini binance bot, tried to keep it simple and not flawed

## Setup

- Python 3.x
- pip install -r requirements.txt

Create a `.env` file:


It places MARKET and LIMIT orders on Binance Futures **testnet** using a small CLI.

---

## Setup

Make sure you have Python 3 installed.

Install dependencies:

```
pip install -r requirements.txt
```

Create a `.env` file in the root:

```
API_KEY=your_testnet_key
API_SECRET=your_testnet_secret
```

You can get these from Binance Futures Testnet.

---

## How to run

### Market order

```
python cli.py --symbol BTCUSDT --side BUY --otype MARKET --quantity 0.001
```

### Limit order

```
python cli.py --symbol BTCUSDT --side SELL --otype LIMIT --quantity 0.001 --price 60000
```

---

## What it does

* Places MARKET and LIMIT orders
* Supports both BUY and SELL
* Basic input validation (nothing fancy)
* Logs requests + responses to `trades.log`
* Prints a short summary in CLI

---

## Example output

```
placing order on testnet... hope it fills 

--- result ---
orderId: 12345678
status: NEW
executedQty: 0.0
avgPrice: n/a

done (check log if something looks off)
```

---

## Notes

* Using Binance **Futures Testnet**, not real money
* Didn’t include every possible parameter cause of time shortage
* Logging is intentionally simple for readability

---

## Known gaps

* No retry logic yet (will fail on network hiccups)
* Not handling symbol precision / step size properly
* CLI could be cleaner (argparse is a bit basic)

---

## If I had more time

* Switch CLI to something like Typer
* Add stop-loss / take-profit orders
* Better error messages from Binance responses
* Maybe a small UI or dashboard

---

## Structure (quick)

```
bot/
  client.py     # binance client
  utils.py      # validation and logging
cli.py          # start point
```

---
## Bonus

Added support for STOP (stop-limit style) orders.

Example:

python cli.py --symbol BTCUSDT --side BUY --otype STOP --quantity 0.001 --price 60000

## Known gaps

- no retry logic yet (will fail on network hiccups)
- not handling precision/step size properly for all symbols


---