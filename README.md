# 🍽️ Twiggy Genie — AI-Powered Food Ordering Assistant

**An AI-powered food ordering solution built using Python, FastAPI, Streamlit, Google Gemini and the Model Context Protocol (MCP).**

## 1. Project Overview

Twiggy Genie is a conversational food ordering assistant that helps customers discover restaurants, explore menus, add dishes to a cart, preview bills, place orders and track order status.

The application combines a Streamlit customer interface, a FastAPI backend, Gemini-powered conversational intelligence and MCP tools for interacting with food-ordering services.

## 2. Problem Statement

Traditional food ordering applications require customers to navigate multiple screens and manually perform several steps.

Twiggy Genie aims to simplify this experience through a conversational AI assistant that can understand food-related requests and interact with backend tools to perform supported operations.

## 3. Key Features

### Customer Features
- Customer registration and login.
- Restaurant discovery by city and cuisine.
- Restaurant menu browsing.
- Dietary and price filtering through the API.
- Add and remove cart items.
- Automatic bill calculation.
- Order preview with a five-minute confirmation window.
- Order placement after customer confirmation.
- Customer-specific order history and tracking.

### Admin Features
- View customer orders.
- Update order status.
- Manage the order progress workflow.

### AI Features
- Gemini-powered conversational assistant.
- MCP-based tool integration.
- Restaurant search and menu retrieval through tools.
- Cart operations through tools.
- Order preview, placement and tracking through tools.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core programming |
| Streamlit | Frontend interface |
| FastAPI | Backend REST APIs |
| Google Gemini API | Conversational AI |
| MCP Python SDK | AI tool integration |
| SQLite | Persistent customer and order storage |
| Pandas | Restaurant and dish data handling |
| Requests | HTTP communication |
| GitHub | Version control |

## 5. System Architecture

The application consists of four main components:

1. **Streamlit Frontend:** Provides customer login, restaurant browsing, cart, checkout, tracking and admin pages.
2. **FastAPI Backend:** Handles restaurant data, menus, cart operations, customer records and order management.
3. **Gemini AI Agent:** Interprets conversational requests and uses available tool definitions.
4. **MCP Server:** Exposes backend operations as tools that the AI agent can call.

See [ARCHITECTURE.md](ARCHITECTURE.md) for the detailed architecture, data flow and design trade-offs.

## 6. Project Structure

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
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── ARCHITECTURE.md
```

## 7. Installation and Setup

### Prerequisites
- Python 3.11
- Anaconda or Python virtual environment
- Google Gemini API key

### Step 1: Clone the repository

```bash
git clone https://github.com/Rachana-Shiragapur/TwiggyGenie.git
cd TwiggyGenie
```

### Step 2: Create and activate the environment

```bash
conda create -n twiggy-genie python=3.11 -y
conda activate twiggy-genie
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never commit your actual `.env` file or API key.

### Step 5: Start the backend

```bash
python -m uvicorn backend.main:app --reload
```

Backend address:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

Health endpoint:

`http://127.0.0.1:8000/health`

### Step 6: Start the frontend

Open another terminal:

```bash
conda activate twiggy-genie
cd TwiggyGenie
streamlit run genie/app.py
```

The Streamlit application will open in your browser.

### Step 7: Run the MCP AI agent

With the backend running, open another terminal:

```bash
conda activate twiggy-genie
cd TwiggyGenie
python genie/mcp_agent.py
```

The MCP agent connects to the local MCP server and Gemini.

## 8. REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome |
| GET | `/health` | Backend health |
| GET | `/restaurants` | Search restaurants |
| GET | `/restaurants/{restaurant_id}/menu` | Retrieve menu |
| POST | `/cart/add` | Add item |
| GET | `/cart` | View cart |
| DELETE | `/cart/remove/{dish_id}` | Remove item |
| POST | `/order/preview` | Generate order preview |
| POST | `/order/place` | Place confirmed order |
| POST | `/customers/register` | Register customer |
| GET | `/customers/login` | Customer login |
| GET | `/orders` | List orders |
| GET | `/orders/{order_id}` | Retrieve an order |
| PATCH | `/orders/{order_id}/status` | Update order status |

## 9. MCP Tool Names

The MCP server exposes the following tools:

- `search_restaurants`
- `get_restaurant_menu`
- `add_to_cart`
- `view_cart`
- `preview_order`
- `place_order`
- `track_orders`

These tools allow the Gemini agent to interact with the food-ordering backend.

## 10. Data Storage

SQLite is used to persist:

- Customer records.
- Order IDs and statuses.
- Ordered items.
- Total order prices.
- Customer mobile numbers associated with orders.

Restaurant and dish information is loaded from CSV datasets.

**Current implementation note:** The shopping cart and temporary order confirmations are maintained in backend memory. They reset when the backend restarts.

## 11. Testing Log

The following manual checks were performed during development:

| Test | Result |
|---|---|
| Backend startup and API access | Passed |
| Customer registration | Passed |
| Customer login | Passed |
| Restaurant and menu browsing | Passed |
| Add items to cart | Passed |
| Cart total calculation | Passed |
| Order preview | Passed |
| Order placement | Passed |
| Order persistence after backend restart | Passed |
| Customer-specific order tracking | Passed |
| Admin order status updates | Tested during development |

These are manual development checks, not automated test-suite results.

## 12. Feature Status

| Feature | Status |
|---|---|
| Customer interface | Implemented |
| REST API | Implemented |
| Customer registration/login | Implemented |
| Restaurant and menu discovery | Implemented |
| Cart management | Implemented |
| Order preview and confirmation | Implemented |
| SQLite order persistence | Implemented |
| Order tracking | Implemented |
| Admin order management | Implemented |
| Gemini integration | Implemented in AI agent |
| MCP tool integration | Implemented |
| Real payment gateway | Not implemented |
| OTP-based authentication | Not implemented |
| Production deployment | Pending |

## 13. AI Usage Log

Google Gemini is used as the conversational intelligence layer.

Its responsibilities include:

- Understanding natural-language food ordering requests.
- Selecting relevant function tools.
- Interacting with MCP tools.
- Presenting tool results in conversational form.

The application uses explicit tool responses to determine whether an operation succeeded rather than assuming success.

## 14. Future Improvements

- Secure authentication with OTP verification.
- Real payment gateway integration.
- Persistent, customer-isolated shopping carts.
- Real-time delivery updates.
- Automated unit and integration tests.
- Production deployment and monitoring.
- Improved error handling and API security.

## 15. Developer

**Rachana Shiragapur**

GitHub: https://github.com/Rachana-Shiragapur

LinkedIn: https://www.linkedin.com/in/rachana-shiragapur-218541340/

---

**Twiggy Genie — Your cravings, our command! 🍔**
