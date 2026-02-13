# Crypto Trading Bot (CLI Based)

## Overview
This is a CLI-based trading bot that supports MARKET and LIMIT orders.
The bot is designed with modular architecture and includes input validation,
logging, and order simulation.

Due to regional API restrictions on Binance testnet, a mock execution layer
has been implemented while keeping the architecture ready for real API integration.

---

## Features

- Place MARKET and LIMIT orders
- Supports BUY and SELL sides
- Input validation for all parameters
- Logging of order activity to file
- Clean modular structure
- Mock trading mode (default)

---

## Project Structure

trading_bot/
│
├── cli.py
├── requirements.txt
├── README.md
│
└── bot/
    ├── client.py
    ├── logging_config.py
    ├── orders.py
    └── validators.py

---

## How to Run

### MARKET Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### LIMIT Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 65000

---

## Logging

All order activity is logged in:

trading_bot.log

---

## Future Enhancements

- Real Binance API integration
- Stop-Loss / Take-Profit support
- Unit tests
- Web interface

---

## Author

Jayalaxmi T

