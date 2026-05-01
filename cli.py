import argparse
import sys
import logging
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, FloatPrompt, Confirm
from bot.logging_config import setup_logging
from bot.validators import validate_symbol, validate_side, validate_type, validate_quantity, validate_price, validate_stop_price
from bot.orders import place_order

console = Console()

def execute_order(symbol, side, order_type, quantity, price, stop_price, mode):
    logger = logging.getLogger("trading_bot")
    try:
        # Validation
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)
        stop_price = validate_stop_price(stop_price, order_type)
        
        # Display Request Table
        req_table = Table(title=f"Order Request ({mode.upper()} MODE)", show_header=False, style="cyan")
        req_table.add_row("Symbol", symbol)
        req_table.add_row("Side", f"[bold {'green' if side=='BUY' else 'red'}]{side}[/]")
        req_table.add_row("Type", order_type)
        req_table.add_row("Quantity", str(quantity))
        if order_type == "LIMIT":
            req_table.add_row("Price", str(price))
        if order_type == "STOP_MARKET":
            req_table.add_row("Stop Price", str(stop_price))
            
        console.print(req_table)
        
        # Execution
        logger.info(f"Starting CLI order execution in {mode.upper()} mode")
        response = place_order(symbol, side, order_type, quantity, price, stop_price, mode=mode)
        
        # Display Response Table
        console.print("\n[bold green][SUCCESS] Order Placed Successfully![/bold green]")
        
        res_table = Table(title="Order Response", show_header=True, header_style="bold magenta", style="magenta")
        res_table.add_column("Key")
        res_table.add_column("Value")
        
        res_table.add_row("Order ID", str(response.get('orderId')))
        res_table.add_row("Status", str(response.get('status')))
        res_table.add_row("Executed Qty", str(response.get('executedQty')))
        res_table.add_row("Avg Price", str(response.get('avgPrice')))
        if response.get('stopPrice'):
             res_table.add_row("Stop Price", str(response.get('stopPrice')))
        
        console.print(res_table)
        
    except ValueError as ve:
        logger.error(f"Validation Error: {ve}")
        console.print(f"\n[bold red][ERROR] Validation Error:[/bold red] {ve}")
        sys.exit(1)
    except Exception as e:
        console.print(f"\n[bold red][ERROR] Failed to place order. See trading_bot.log for details.[/bold red]")
        sys.exit(1)

def run_interactive():
    console.print(Panel("[bold cyan]Binance Futures Trading Bot[/bold cyan]\nInteractive Mode", expand=False))
    
    symbol = Prompt.ask("Enter Symbol", default="BTCUSDT").upper()
    side = Prompt.ask("Enter Side", choices=["BUY", "SELL"], default="BUY").upper()
    order_type = Prompt.ask("Enter Order Type", choices=["MARKET", "LIMIT", "STOP_MARKET"], default="MARKET").upper()
    
    quantity = FloatPrompt.ask("Enter Quantity")
    
    price = None
    if order_type == "LIMIT":
        price = FloatPrompt.ask("Enter Limit Price")
        
    stop_price = None
    if order_type == "STOP_MARKET":
        stop_price = FloatPrompt.ask("Enter Stop Price")
        
    mode = Prompt.ask("Execution Mode", choices=["mock", "real"], default="mock").lower()
    
    if Confirm.ask("\nProceed with placing order?"):
        execute_order(symbol, side, order_type, quantity, price, stop_price, mode)
    else:
        console.print("[yellow]Order cancelled.[/yellow]")

def main():
    setup_logging()
    
    # If no arguments provided, run interactive mode
    if len(sys.argv) == 1:
        run_interactive()
        return

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot CLI")
    
    parser.add_argument("--symbol", type=str, required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, choices=["BUY", "SELL", "buy", "sell"], help="Order side (BUY or SELL)")
    parser.add_argument("--type", type=str, required=True, choices=["MARKET", "LIMIT", "STOP_MARKET", "market", "limit", "stop_market"], help="Order type")
    parser.add_argument("--quantity", type=float, required=True, help="Quantity to trade")
    parser.add_argument("--price", type=float, help="Price for LIMIT orders")
    parser.add_argument("--stop-price", type=float, help="Stop price for STOP_MARKET orders")
    parser.add_argument("--mode", type=str, choices=["mock", "real"], default="mock", help="Execution mode")
    
    args = parser.parse_args()
    execute_order(args.symbol, args.side, args.type.upper(), args.quantity, args.price, args.stop_price, args.mode.lower())

if __name__ == "__main__":
    main()
