# Twiggy Genie — System Architecture

## 1. Architecture Overview

Twiggy Genie follows a layered architecture consisting of a presentation layer, backend API layer, AI integration layer and data storage layer.

The system combines a Streamlit interface with a FastAPI backend. Google Gemini provides conversational intelligence, while the Model Context Protocol (MCP) exposes backend functionality as callable tools.

## 2. High-Level Architecture Diagram

```mermaid
flowchart TD
    A[Customer] --> B[Streamlit Frontend]
    B --> C[FastAPI Backend]

    D[Customer Request] --> E[Gemini AI Agent]
    E --> F[MCP Client]
    F --> G[MCP Server]
    G --> C

    C --> H[Restaurant CSV Data]
    C --> I[Dish CSV Data]
    C --> J[SQLite Database]

    C --> B
    B --> A
```

## 3. Main Components

### 3.1 Presentation Layer — Streamlit

File: `genie/app.py`

Responsibilities:

- Customer registration and login interface.
- Restaurant and menu browsing.
- Shopping cart display.
- Checkout and order preview.
- Order confirmation.
- Customer order tracking.
- Admin order management.

The frontend communicates with the backend through HTTP requests using the Requests library.

### 3.2 Backend Layer — FastAPI

File: `backend/main.py`

The backend is responsible for application business logic.

Responsibilities:

- Restaurant search.
- Menu retrieval and filtering.
- Cart management.
- Order preview and confirmation.
- Customer registration and login.
- Order creation and retrieval.
- Order status updates.

FastAPI also provides interactive API documentation through Swagger UI.

### 3.3 AI Integration Layer — Gemini

Files:

- `genie/agent.py`
- `genie/mcp_agent.py`

Google Gemini is used to understand natural-language requests and generate conversational responses.

The MCP agent provides Gemini with function declarations corresponding to available food-ordering operations.

When Gemini requests a tool, the MCP client invokes the corresponding server tool and returns its result to Gemini.

### 3.4 MCP Server

File: `mcp_server/server.py`

The MCP server is built using the Python MCP SDK and FastMCP.

It exposes seven tools:

| Tool | Responsibility |
|---|---|
| `search_restaurants` | Search restaurants by city and cuisine |
| `get_restaurant_menu` | Retrieve restaurant menus with filters |
| `add_to_cart` | Add dishes to the cart |
| `view_cart` | Retrieve cart contents |
| `preview_order` | Generate order preview |
| `place_order` | Place a confirmed order |
| `track_orders` | Retrieve placed orders |

The MCP server communicates with the FastAPI backend through HTTP requests.

## 4. Request and Data Flow

### 4.1 Customer Ordering Flow

1. Customer opens the Streamlit application.
2. Customer logs in or registers.
3. Customer searches for restaurants.
4. The frontend requests restaurant information from FastAPI.
5. The customer selects a restaurant and explores its menu.
6. Selected dishes are added to the cart.
7. The backend calculates the cart total.
8. The customer requests an order preview.
9. The backend creates a temporary confirmation record.
10. The customer confirms the order.
11. The backend validates the confirmation and creates the order.
12. The order is stored in SQLite.
13. The customer can view the order status.

### 4.2 AI Tool-Calling Flow

1. Customer enters a natural-language request.
2. Gemini interprets the request.
3. Gemini selects an available function tool.
4. The MCP client receives the function call.
5. The MCP client calls the corresponding MCP server tool.
6. The MCP server sends an HTTP request to FastAPI.
7. FastAPI processes the operation and returns a response.
8. The MCP client passes the tool result back to Gemini.
9. Gemini generates a conversational response.

## 5. Database Design

SQLite is used for persistent customer and order information.

### 5.1 Customers Table

| Column | Type | Description |
|---|---|---|
| mobile | TEXT | Primary key |
| name | TEXT | Customer name |

### 5.2 Orders Table

| Column | Type | Description |
|---|---|---|
| order_id | TEXT | Primary key |
| status | TEXT | Current order status |
| items | TEXT | JSON-serialized ordered items |
| total_price | REAL | Total order amount |
| customer_mobile | TEXT | Associated customer mobile |

### 5.3 Restaurant and Dish Data

Restaurant and dish information is loaded from CSV files using Pandas.

- `restaurants.csv` contains restaurant information.
- `dishes.csv` contains food item information.

## 6. Order Status Workflow

Orders follow the status sequence:

```mermaid
flowchart LR
    A[PLACED] --> B[PREPARING]
    B --> C[OUT_FOR_DELIVERY]
    C --> D[DELIVERED]
```

The Admin Panel can update an order's status through the backend API.

## 7. API Communication

The Streamlit frontend and MCP server communicate with the FastAPI backend through REST endpoints.

The API supports:

- GET requests for retrieving data.
- POST requests for creating records and performing operations.
- DELETE requests for removing cart items.
- PATCH requests for updating order status.

Detailed endpoint information is documented in `README.md` and exposed through `/docs`.

## 8. Design Trade-offs and Limitations

### SQLite

**Decision:** SQLite is used for persistent storage.

**Reason:** It is lightweight, easy to configure and suitable for a small demonstration application.

**Trade-off:** It is not designed for high-concurrency production workloads.

### CSV Data Sources

**Decision:** Restaurant and dish information is loaded from CSV files.

**Reason:** This keeps the sample dataset simple and easy to modify.

**Trade-off:** It does not provide the advanced data management capabilities of a dedicated restaurant database.

### In-Memory Cart and Confirmation Storage

**Decision:** Cart and temporary confirmation records are stored in backend memory.

**Reason:** This simplifies the demonstration workflow.

**Trade-off:** These records are lost when the backend restarts and are not isolated between concurrent customers.

### Mobile-Based Login

**Decision:** Customer login currently uses a registered mobile number.

**Reason:** It provides a simple demonstration of customer registration and retrieval.

**Trade-off:** It is not production-grade authentication because OTP verification, password protection and session security are not implemented.

### Demo Payment Option

**Decision:** Cash on Delivery and a demo UPI option are displayed.

**Reason:** The project demonstrates the checkout workflow.

**Trade-off:** No real payment gateway or transaction processing is connected.

### AI Tool Integration

**Decision:** Gemini function calling is combined with MCP tools.

**Reason:** This separates natural-language understanding from backend operations and makes individual capabilities reusable.

**Trade-off:** AI-generated tool requests depend on correct tool definitions, backend availability and valid tool responses.

## 9. Security Considerations

- Gemini API credentials are loaded from environment variables.
- The `.env` file is excluded through `.gitignore`.
- API inputs are validated using Pydantic models where applicable.
- Production deployment should add secure authentication, authorization, rate limiting, input validation and HTTPS.

## 10. Future Architecture Improvements

- Replace in-memory cart storage with persistent customer-specific carts.
- Introduce secure authentication and authorization.
- Add a production-grade relational database.
- Integrate an actual payment gateway.
- Add automated API and integration tests.
- Add centralized logging and monitoring.
- Configure environment-based backend URLs for deployment.
- Add production deployment for the frontend, backend and MCP services.

---

**Project:** Twiggy Genie  
**Developer:** Rachana Shiragapur