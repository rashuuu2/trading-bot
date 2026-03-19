# Binance Futures Trading Bot (Testnet)

## Features
- Place MARKET and LIMIT orders
- Supports BUY and SELL
- CLI-based input
- Logging and error handling

## Setup

1. Clone repo  
2. Create virtual environment:
   python -m venv .venv  
   .venv\Scripts\activate  

3. Install dependencies:
   pip install -r requirements.txt  

4. Create `.env` file:
   API_KEY=your_api_key  
   API_SECRET=your_secret  

## Usage

### MARKET Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002  

### LIMIT Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 67000  

## Logs
Check `trading.log` for API activity  

## Assumptions
- Testnet environment used  
- BTCUSDT used for testing  
- Minimum notional value (~100 USDT) applied  