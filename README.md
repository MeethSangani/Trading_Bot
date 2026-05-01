# Binance Futures Testnet Trading Bot

A production-quality Python CLI application for placing orders on the Binance Futures Testnet (USDT-M). This bot features both a **Mock Mode** for safe testing and a **Real Mode** for executing API trades.

## Features
- **Dual Modes**: 
  - `mock`: Default mode. Simulates Binance API responses locally without requiring API keys. Safe for testing your CLI logic.
  - `real`: Uses `python-binance` to hit the real Binance Futures Testnet.
- **Order Types**: Place MARKET and LIMIT orders for both BUY and SELL.
- **Robustness**: Complete with input validation, modular structure, logging (`trading_bot.log`), and error handling.

## Setup & Installation

1. Ensure you have Python 3.8+ installed.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. If you plan to use **Real Mode**, create a `.env` file in the root directory:
   ```bash
   cp .env.example .env
   ```
4. Add your Binance Futures Testnet API credentials to `.env`:
   ```env
   BINANCE_API_KEY=your_testnet_api_key_here
   BINANCE_API_SECRET=your_testnet_api_secret_here
   ```
   *Note: Real mode requires these API keys to function.*

## Execution Modes

### Mock Mode (Default)
In mock mode, the bot simulates network latency and generates a realistic mock response matching the Binance API schema. It does not send any requests to Binance and does not require a `.env` file. To use it, simply omit the `--mode` flag or explicitly set `--mode mock`.

### Real Mode
In real mode, the bot uses your API keys to submit trades to the testnet. Pass `--mode real` to activate this mode.

## Example Commands

### 1. Mock Mode (MARKET Order)
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### 2. Mock Mode (LIMIT Order)
```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.5 --price 3500.50 --mode mock
```

### 3. Real Mode (MARKET Order)
```bash
python cli.py --symbol SOLUSDT --side BUY --type MARKET --quantity 1.0 --mode real
```

### 4. Real Mode (LIMIT Order)
```bash
python cli.py --symbol BNBUSDT --side SELL --type LIMIT --quantity 0.2 --price 600.0 --mode real
```

## Logs
Logs for all API requests, responses, simulated actions, and errors are written to `trading_bot.log`. The logs will prefix entries with `[MOCK MODE]` or `[REAL MODE]` accordingly.
