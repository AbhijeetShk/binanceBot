import argparse
import os
from dotenv import load_dotenv

from bot.client import BinanceClient
from bot.utils import check_inputs, logger

load_dotenv()
api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET")

# if not api_key or not api_secret:
#     raise RuntimeError("API keys missing (did you forget .env?)")

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")

    client = BinanceClient(api_key, api_secret)

    try:
        check_inputs(args.side, args.type, args.quantity, args.price)

        print("\nplacing order ->")
        logger.info(f"req: {vars(args)}")
# keeping this simple for now, binance has way more params but not needed here
        params = {
            "symbol": args.symbol,
            "side": args.side,
            "type": args.type,
            "quantity": args.quantity,
        }

        if args.type == "LIMIT":
            params["price"] = args.price
            params["timeInForce"] = "GTC"
        elif args.type == "STOP":
            params["price"] = args.price
            params["stopPrice"] = args.price
            params["timeInForce"] = "GTC"

        res = client.order(params)

        logger.info(f"res: {res}")

        print("\n result ->")
        print("orderId:", res.get("orderId"))
        print("status:", res.get("status"))
        print("executedQty:", res.get("executedQty"))
        print("avgPrice:", res.get("avgPrice", "n/a"))

        print("\n done")

    except Exception as e:
        logger.error(str(e))
        print("\n error:", str(e))


if __name__ == "__main__":
    main()