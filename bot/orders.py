from binance.exceptions import BinanceAPIException, BinanceRequestException
import logging
from bot.client import get_client

logger = logging.getLogger("trading_bot.orders")

def place_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None, mode: str = "mock"):
    try:
        logger.info(f"[{mode.upper()} MODE] Preparing to place {order_type} {side} order for {quantity} {symbol}")
        
        client = get_client(mode)
        
        order_params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }
        
        if order_type == "LIMIT":
            order_params["timeInForce"] = "GTC"
            order_params["price"] = price
        elif order_type == "STOP_MARKET":
            order_params["stopPrice"] = stop_price
            
        logger.info(f"[{mode.upper()} MODE] Placing order request: {order_params}")
        
        # Use futures_create_order for USDT-M Futures (supported by both Real and Mock clients)
        response = client.futures_create_order(**order_params)
        
        logger.info(f"[{mode.upper()} MODE] Order response received: {response}")
        return response
        
    except BinanceAPIException as e:
        logger.error(f"[{mode.upper()} MODE] Binance API Error: {e.message} (Code: {e.code})")
        raise
    except BinanceRequestException as e:
        logger.error(f"[{mode.upper()} MODE] Binance Request Error: {e}")
        raise
    except Exception as e:
        logger.error(f"[{mode.upper()} MODE] Unexpected Error during order placement: {e}")
        raise
