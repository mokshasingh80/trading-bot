# 📈 Binance Futures Trading Bot (Testnet)

## 🚀 Overview

This project is a Python-based **command-line trading bot** that interacts with the Binance Futures Testnet (USDT-M). It allows users to place **Market and Limit orders** programmatically with proper validation, logging, and error handling.

The bot is designed with a clean, modular structure and demonstrates practical skills in API integration, CLI development, and robust software practices.

---

## ✨ Features

* Place **Market Orders**
* Place **Limit Orders**
* Supports **BUY and SELL**
* Command-line interface (CLI) using `argparse`
* Input validation for order parameters
* Logging of API requests, responses, and errors
* Exception handling for:

  * Invalid inputs
  * API errors
  * Network failures

---

## 🧱 Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # (optional, not used in REST version)
│   ├── orders.py          # Order execution logic (REST API)
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging setup
│
├── cli.py                 # CLI entry point
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```
git clone https://github.com/YOUR_USERNAME/trading-bot.git
cd trading-bot
```

---

### 2️⃣ Create virtual environment

```
python -m venv venv
```

Activate:

**Windows:**

```
.\venv\Scripts\Activate.ps1
```

---

### 3️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Configure environment variables

Create a `.env` file in the root directory:

```
API_KEY=your_api_key_here
API_SECRET=your_api_secret_here
```

⚠️ Do NOT share this file publicly.

---

## 🔑 Binance Testnet Setup

1. Go to Binance Demo/Testnet
2. Create API key
3. Enable:

   * ✅ Reading
   * ✅ Futures Trading
4. Keep IP restriction as **Unrestricted**
5. Add test USDT balance

---

## ▶️ Usage

### ✅ Market Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

### ✅ Limit Order

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

---

## 📤 Sample Output

### ✔️ Successful Order

```
📌 Order Request:
{'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}

✅ Order Successful
Order ID: 123456
Status: FILLED
Executed Qty: 0.001
Avg Price: 65000
```

---

### ⚠️ Error Response

```
⚠️ Binance Response:
{'code': -2019, 'msg': 'Margin is insufficient'}
```

---

## 📝 Logging

All logs are stored in:

```
bot.log
```

Includes:

* API requests
* Responses
* Errors

---

## 🛠️ Technologies Used

* Python 3.x
* requests (REST API)
* python-dotenv
* argparse
* logging

---

## 📌 Assumptions

* The bot uses Binance **Futures Testnet (Demo environment)**
* Users have valid API credentials
* Internet connection is stable
* Test funds are available in the account

---

## 🧠 Key Learnings

* REST API integration with authentication (HMAC SHA256)
* CLI tool development in Python
* Error handling and logging best practices
* Debugging real-world API issues

---

## 📬 Submission

This project was built as part of a **Python Developer Trading Bot Task** and meets all core requirements:

* Market & Limit orders ✔️
* CLI interface ✔️
* Logging ✔️
* Error handling ✔️
* Clean modular structure ✔️

---

## 👤 Author

Your Name
GitHub: https://github.com/YOUR_USERNAME
