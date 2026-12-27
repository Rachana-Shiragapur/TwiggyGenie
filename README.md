# 🍽️ Twiggy Genie – AI-Powered Food Ordering Assistant

**Twiggy Genie** is an AI-powered food ordering assistant designed to make food ordering easier through conversational AI and a simple user interface.

## 🚀 Project Overview

Twiggy Genie helps customers explore restaurants, browse food menus, manage their carts, preview bills, place orders and track order status.

It combines AI capabilities with backend APIs and a Streamlit interface to provide a smooth food-ordering experience.

## ✨ Key Features

- 👤 Customer Registration and Login
- 🏠 Restaurant Browsing
- 🍕 Food Menu Exploration
- 🛒 Add and Manage Cart Items
- 💳 Order Preview and Checkout
- 🧾 Automatic Bill Calculation
- 📦 Order Placement and Tracking
- 🔄 Live Order Status Updates
- ⚙️ Admin Order Management
- 💾 SQLite Database for Persistent Storage
- 🤖 AI-powered Conversational Assistant

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| FastAPI | Backend API |
| Streamlit | User interface |
| Google Gemini API | AI integration |
| MCP | AI tool integration |
| SQLite | Database |
| Pandas | Data handling |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
TwiggyGenie/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   └── data_loader.py
│
├── data/
│   ├── dishes.csv
│   ├── dishes.json
│   ├── restaurants.csv
│   ├── restaurants.json
│   └── intents.json
│
├── genie/
│   ├── app.py
│   ├── agent.py
│   └── mcp_agent.py
│
├── mcp_server/
│   └── server.py
│
├── tests/
│
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Rachana-Shiragapur/TwiggyGenie.git
cd TwiggyGenie
```

### 2. Create a virtual environment

```bash
conda create -n twiggy-genie python=3.11 -y
conda activate twiggy-genie
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_api_key_here
```

Keep your API key private. Never upload your `.env` file to GitHub.

### 5. Start the FastAPI backend

```bash
python -m uvicorn backend.main:app --reload
```

Backend API documentation:

http://127.0.0.1:8000/docs

### 6. Start the Streamlit application

Open another terminal:

```bash
conda activate twiggy-genie
cd TwiggyGenie
streamlit run genie/app.py
```

## 🎯 Project Goal

The goal of Twiggy Genie is to simplify the food ordering process by combining conversational AI, automated order management and an easy-to-use interface.

## 👩‍💻 Developed By

**Rachana Shiragapur**

GitHub: https://github.com/Rachana-Shiragapur

LinkedIn: https://www.linkedin.com/in/rachana-shiragapur-218541340/

---

⭐ If you find this project interesting, feel free to explore the repository!
