import os
import random
import time
import logging
from typing import Any, Dict
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger("trading_bot.client")

class MockBinanceClient:
    def __init__(self):
        logger.info("[MOCK MODE] Initializing MockBinanceClient")

    def futures_create_order(self, **kwargs) -> Dict[str, Any]:
        logger.info(f"[MOCK MODE] Simulating futures_create_order with params: {kwargs}")
        
        # Simulate network delay
        time.sleep(0.5)
        
        order_id = random.randint(100000000, 999999999)
        symbol = kwargs.get("symbol", "UNKNOWN")
        side = kwargs.get("side", "UNKNOWN")
        order_type = kwargs.get("type", "UNKNOWN")
        quantity = kwargs.get("quantity", 0)
        
        # Determine average price based on order type
        if order_type == "LIMIT":
            avg_price = kwargs.get("price", 0)
            status = "NEW"
            executed_qty = 0
        elif order_type == "STOP_MARKET":
            avg_price = 0
            status = "NEW"
            executed_qty = 0
        else:
            # Simulate market price for MARKET order
            avg_price = round(random.uniform(10000, 60000), 2) if "BTC" in symbol else round(random.uniform(100, 3000), 2)
            status = "FILLED"
            executed_qty = quantity
            
        response = {
            "orderId": order_id,
            "status": status,
            "executedQty": str(executed_qty),
            "avgPrice": str(avg_price),
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "timeInForce": kwargs.get("timeInForce", "GTC"),
            "reduceOnly": False,
            "closePosition": False,
            "positionSide": "BOTH",
        }
        
        if order_type == "STOP_MARKET":
            response["stopPrice"] = str(kwargs.get("stopPrice", 0))
        
        logger.info(f"[MOCK MODE] Mock order response generated: {response}")
        return response

class RealBinanceClient:
    def __init__(self):
        logger.info("[REAL MODE] Initializing RealBinanceClient")
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not self.api_key or not self.api_secret:
            logger.error("[REAL MODE] API keys not found in environment variables.")
            raise ValueError("Missing BINANCE_API_KEY or BINANCE_API_SECRET in .env for real mode")
            
        try:
            self.client = Client(self.api_key, self.api_secret, testnet=True)
            logger.info("[REAL MODE] Binance client initialized successfully for Testnet.")
        except Exception as e:
            logger.error(f"[REAL MODE] Failed to initialize Binance client: {e}")
            raise

    def futures_create_order(self, **kwargs) -> Dict[str, Any]:
        logger.info(f"[REAL MODE] Sending futures_create_order request to API: {kwargs}")
        return self.client.futures_create_order(**kwargs)

def get_client(mode: str):
    if mode == "mock":
        return MockBinanceClient()
    elif mode == "real":
        return RealBinanceClient()
    else:
        raise ValueError(f"Unknown mode: {mode}")
