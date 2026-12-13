<div align="center">

# AI Shopping Cart

A shopping cart application with a Streamlit web interface, a Flask REST API, and AI-powered shopping advice from Google Gemini.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF1493?logo=streamlit&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-AI-8E75B2)
![License](https://img.shields.io/badge/License-MIT-blue)

</div>

---

## Technology Stack

| Layer | Technology | Role in the Project |
|---|---|---|
| User interface | Streamlit | Pages, forms, metrics, navigation, and themes |
| Backend API | Flask | REST endpoints for cart, billing, and AI requests |
| Business logic | Python | Cart rules, validation, and billing calculations |
| AI assistant | Google Gemini (`google-genai`) | Cart analysis, budget advice, comparisons, and shopping lists |
| Configuration | python-dotenv | Loads the API key from a `.env` file |
| HTTP client | requests | Lets the Streamlit interface call the Flask server |

## Key Highlights

- **Full cart management:** add, update, search, sort, and remove products.
- **Billing with coupons:** apply discount codes and generate a final bill with tax.
- **AI shopping assistant:** get cart analysis, budget advice, product comparisons, and shopping lists from Gemini.
- **Two interfaces:** a web application and a command-line menu, both using the same cart logic.
- **Light and dark themes:** a toggle in the sidebar switches between them.
- **Separated architecture:** the user interface, API server, and business logic are kept in separate files.

---

## Overview

AI Shopping Cart is a Python application for managing a shopping cart in a web browser or in the terminal. Each product has an ID, a name, a price, and a quantity. The application calculates subtotals, applies coupons, adds tax, and can send the cart to Google Gemini for practical shopping advice.

Gemini only gives advice. It never changes the cart. All cart changes go through the validated functions in `cart_operations.py`.


---

## Motivation

Managing a shopping list in a notebook or a spreadsheet gives no feedback. It does not check for duplicate products, recalculate totals automatically, or explain whether a purchase fits a budget. This project addresses those gaps:

- **Accessibility:** a web interface can be opened in any browser, so the cart is not limited to people who can run Python in a terminal.
- **Immediate feedback:** totals, validation messages, and coupon results update as the user works.
- **Practical guidance:** the AI assistant turns raw cart data into advice on spending, budgeting, comparisons, and shopping lists.
- **A complete learning model:** the project combines data handling, validation, a web API, a user interface, and an external AI service in one small codebase.

## Theory and Core Concepts

### 1. CRUD Operations

CRUD stands for **Create, Read, Update, and Delete**. These four operations form the basis of most data-driven applications. In this project:

| Operation | Cart feature |
|---|---|
| Create | Add Product |
| Read | View Cart, Search Product, Cart Analytics |
| Update | Update Quantity, Update Price, Apply Coupon |
| Delete | Delete Product, Clear Cart |

### 2. Client-Server Architecture

The application is divided into a **client** and a **server**:

- The **client** (the Streamlit interface) displays pages and sends requests when the user acts.
- The **server** (the Flask API) receives those requests, performs the work, and returns the result.

This separation means the interface never changes data directly. Every change passes through the server, which makes the flow easier to test and to maintain.

### 3. REST API Design

REST (Representational State Transfer) is a style for designing web APIs. It uses standard HTTP methods on resource URLs:

- `GET` reads data, such as `/api/cart`.
- `POST` creates data or runs an action, such as `/api/cart`.
- `PUT` updates existing data, such as `/api/cart/<product_id>/quantity`.
- `DELETE` removes data, such as `/api/cart/<product_id>`.

JSON is used as the format for requests and responses, because it is readable by people and by almost every programming language.

### 4. Session Management

HTTP does not remember who sent a request. To keep each shopper's cart separate, the application uses a **session identifier**:

1. When a browser session starts, Streamlit creates a unique ID with `uuid4`.
2. Every request to Flask includes that ID in the `X-Cart-Id` header.
3. Flask uses the ID to find or create the matching cart in memory.

Two shoppers using the application at the same time therefore see two different carts.

### 5. Lists as a Data Structure

Each cart item is stored as a Python list:

```python
[product_id, name, price, quantity]
```

A cart is a list of these items. Lists are simple to create, sort, and loop through, which suits a small application. The trade-off is that lists live in memory and are lost when the server restarts. A database would be the next step for permanent storage.

### 6. Validation and Business Rules

Validation checks data before it is stored, so the cart never holds invalid values. Examples include:

- Product IDs must be positive whole numbers.
- A product ID cannot be reused for a different name or price.
- Coupons apply only when the subtotal meets a minimum amount.
- Tax is calculated after the discount.

Keeping these rules in one module (`cart_operations.py`) means the web version and the command-line version follow the same logic.

### 7. Generative AI and Prompting

The AI assistant sends the cart data to Google Gemini as a text prompt and returns the answer. Several design choices make the results more reliable:

- **Structured prompts:** each feature has a fixed instruction, such as "Analyze this shopping cart" or "Compare the products", followed by the cart report.
- **Grounding:** the prompts ask Gemini to use only the supplied data and to label estimates clearly, which reduces invented prices.
- **Temperature:** a value of 0.7 allows natural wording while keeping answers close to the data.
- **Advice only:** Gemini never changes the cart. All changes go through the validated cart functions, so the AI cannot corrupt the data.

### 8. Separation of Concerns

Each file has one responsibility:

| Layer | Files | Responsibility |
|---|---|---|
| Presentation | `streamlit_app.py`, `ui_theme.py` | Pages, layout, and styling |
| API | `api_server.py`, `api_client.py` | Requests, responses, and communication |
| Business logic | `cart_operations.py` | Rules, calculations, and validation |
| AI | `ai_assistant.py` | Prompts and Gemini requests |

When one layer changes, the others usually do not need to change. For example, the colours in `ui_theme.py` can be redesigned without touching the cart rules.

## Screenshots Output

The screenshots below show the application running in the browser.

### Home and Cart Management
<img width="1920" height="1080" alt="Update_product" src="https://github.com/user-attachments/assets/9fa6a971-bf1f-4dbd-b4e9-0f804ea4bf5e" />

*Home dashboard with live totals for unique products, total quantity, and subtotal.*

<img width="1920" height="1080" alt="adding_new_product" src="https://github.com/user-attachments/assets/9419b3b2-3525-43e8-9c62-1ba94eee0466" />

*Adding a new product through the form, with a confirmation message.*

<img width="1920" height="1080" alt="view_cart" src="https://github.com/user-attachments/assets/e9350058-4daf-48b3-8260-f4a640578cf2" />

*Cart view showing the price, quantity, and amount of each item, with the subtotal.*

<img width="1920" height="1080" alt="Update_product" src="https://github.com/user-attachments/assets/85117c38-4309-44cd-9c2a-3d07c15a375e" />

*Changing the quantity of an existing product, with a confirmation message.*

<img width="1920" height="1080" alt="Removed_Product" src="https://github.com/user-attachments/assets/031d7100-6a35-461f-95fa-3c81d14019d6" />

*Removing a product by selecting its ID.*

### Billing and Coupons

<img width="1920" height="1080" alt="Billing_coupons" src="https://github.com/user-attachments/assets/7d508d30-44a1-4b00-b564-1cad6dab8b10" />

*Subtotal, coupon entry, and final bill generation.*

### Cart Analytics

<img width="1920" height="1080" alt="analysis_cart_shopping" src="https://github.com/user-attachments/assets/86657e32-c214-4782-8550-a8679785ba66" />

*Summary metrics, the most expensive and cheapest products, and the Sort By Price option.*

### AI Shopping Assistant

<img width="1920" height="1080" alt="AI_shopping_Qus" src="https://github.com/user-attachments/assets/f58aee1d-7864-4917-a8fd-927ed5afb905" />

*Choosing one of the five Gemini features from the dropdown.*

**Analyze My Cart**

<img width="1920" height="1080" alt="After_analysis_cart" src="https://github.com/user-attachments/assets/eeb7a8cb-e3cd-4989-ac59-af5ee7e4b0a9" />

*Gemini summary of the cart, including total spending and item breakdown.*

<img width="1920" height="1080" alt="cart_analysis" src="https://github.com/user-attachments/assets/f1646555-99b6-4994-a3aa-9e731a6ddfe4" />

*Expensive purchases, budget-saving opportunities, and suggestions for better shopping.*

**Ask Shopping Question**

<img width="1920" height="1080" alt="AI_shopping_Qus" src="https://github.com/user-attachments/assets/437ea697-53d9-45d4-89b9-ec38d5de827a" />

*A free-form question answered from the cart data.*

**Budget Recommendation**

<img width="1920" height="1080" alt="Budget_recommendation_2" src="https://github.com/user-attachments/assets/b3f620fc-fbfc-4679-827b-cd5b1a6e5ac7" />

*Budget status and the amount by which the cart exceeds the budget.*

<img width="1920" height="1080" alt="Budget_recommendation" src="https://github.com/user-attachments/assets/f5abfdb6-a569-4b59-baee-598547b73fd7" />

*Expenses that could be reduced and practical shopping suggestions.*

**Compare Products**

<img width="1920" height="1080" alt="compare_product" src="https://github.com/user-attachments/assets/e5ec8518-c8bb-463f-b1ba-92e5d3d433fe" />

*Expensive and economical products, with relative price differences.*

**Generate Shopping List**

<img width="1920" height="1080" alt="Genarate_shopping_list" src="https://github.com/user-attachments/assets/17af7d58-d8dc-4ec6-82f7-a2369c945cc2" />

*A categorized shopping list with estimated price ranges, kept within the budget.*

<img width="1920" height="1080" alt="genarate_shopping2" src="https://github.com/user-attachments/assets/3c2506e0-7c71-45ce-bf54-cfee20732d37" />

*Estimated price ranges for each category of products.*

<img width="1920" height="1080" alt="genarate_shopping_3" src="https://github.com/user-attachments/assets/a1b7c703-4cee-4aed-9c7a-0e108f0bcd2c" />

*Ready-to-buy gift bundles within the budget limit.*

<img width="1920" height="1080" alt="Genarate_shopping_4" src="https://github.com/user-attachments/assets/920ec41a-b6f2-434e-ad07-9703cb6fb001" />

*Tips for staying under budget.*

## Architecture

The application has three layers. Each layer has one job.

```text
Browser
   │
   ▼
Streamlit interface (streamlit_app.py, ui_theme.py)
   │  HTTP requests (api_client.py)
   ▼
Flask API server (api_server.py)
   │
   ├──► Cart logic (cart_operations.py)
   │
   └──► Gemini AI (ai_assistant.py) ──► Google Gemini API
```

| Layer | Responsibility |
|---|---|
| Presentation | Shows pages and collects input. Contains no shopping rules. |
| API | Receives requests, keeps one cart per browser session, and returns JSON. |
| Business logic | Validates data, calculates totals, and applies coupons. |

Each browser session receives its own cart ID. The Flask server stores carts in memory, so each shopper has a separate cart.

## Project Structure

```text
ai-shopping-cart/
├── .streamlit/
│   └── config.toml          # Streamlit theme settings
├── docs/
│   └── screenshots/         # Images used in this README
├── api_server.py            # Flask REST API
├── api_client.py            # HTTP helper used by the Streamlit interface
├── streamlit_app.py         # Streamlit web interface
├── ui_theme.py              # Colours, styling, and display components
├── cart_operations.py       # Cart rules and calculations
├── ai_assistant.py          # Google Gemini prompts and requests
├── cart_dashboard.py        # Command-line menu
├── main.py                  # Entry point for the command-line version
├── test_gemini.py           # Checks the Gemini connection
├── requirements.txt         # Python dependencies
└── .env                     # Your API key (not committed to Git)
```

---

## System Flow

The flowchart below shows how a user action travels through the Streamlit interface, the Flask API, the cart logic, and Google Gemini.

```mermaid
flowchart TD
    A([User opens the browser]) --> B[Streamlit app starts<br/>streamlit_app.py]
    B --> C{Session has a cart ID?}
    C -- No --> D[Create a unique cart ID<br/>with uuid4]
    C -- Yes --> E[Use the existing cart ID]
    D --> E
    E --> F[Load the cart from Flask<br/>GET /api/cart]
    F --> G{Flask server reachable?}
    G -- No --> H[Show error message<br/>and stop the page]
    G -- Yes --> I[Display the selected page]
    I --> J{User action}

    J -- Cart change --> K[Send request with<br/>X-Cart-Id header]
    K --> L[Flask api_server.py<br/>finds or creates the cart]
    L --> M[cart_operations.py<br/>validates and updates the cart]
    M --> N[Return JSON response]
    N --> I

    J -- Billing --> O[Apply coupon and calculate bill<br/>cart_operations.py]
    O --> N

    J -- AI feature --> P[Flask sends the cart report<br/>to ai_assistant.py]
    P --> Q[Google Gemini API]
    Q --> R[Answer returned as text]
    R --> S[Shown in the result panel]
    S --> I
```

---
## Getting Started

### Prerequisites

- Python 3.10 or later
- A Google Gemini API key from [Google AI Studio](https://aistudio.google.com/)
- Visual Studio Code (recommended) or any terminal

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/ai-shopping-cart.git
cd ai-shopping-cart
```

### 2. Create and activate a virtual environment

**Windows (PowerShell)**

```powershell
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the environment

Create a file named `.env` in the project root:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

| Variable | Required | Default | Purpose |
|---|---|---|---|
| `GEMINI_API_KEY` | Yes, for AI features | None | Authenticates requests to Google Gemini |
| `GEMINI_MODEL` | No | `gemini-2.5-flash` | Selects the Gemini model |
| `CART_API_URL` | No | `http://127.0.0.1:5001` | Address of the Flask server |

> Do not commit the `.env` file. Add it to `.gitignore`.

### 5. Run the application

The web version uses two servers. Run each one in its own terminal.

**Terminal 1: start the Flask API**

```bash
python api_server.py
```

Check that the server is running by opening `http://127.0.0.1:5001/api/health`. The response should be `{"status": "ok"}`.

**Terminal 2: start the Streamlit interface**

```bash
streamlit run streamlit_app.py
```

Open the address shown in the terminal, usually `http://localhost:8501`.

### Other ways to run the project

| Command | Purpose |
|---|---|
| `python main.py` | Runs the command-line cart menu. No server is needed. |
| `python test_gemini.py` | Sends a test prompt to Gemini and prints the response. |

---

## Using the Application

| Page | What you can do |
|---|---|
| Home | View cart totals and a short guide |
| Add Product | Add a product by ID, name, price, and quantity |
| View Cart | See every item with its amount and the cart subtotal |
| Update Product | Change the quantity of an existing item |
| Delete Product | Remove an item from the cart |
| Search Product | Find items by part of their name |
| Billing | Apply a coupon and generate the final bill |
| Cart Analytics | See averages, the most expensive item, and the cheapest item |
| AI Shopping Assistant | Ask Gemini to analyse the cart, suggest budget savings, compare products, answer questions, or create a shopping list |

Use the **Light mode** switch at the top of the sidebar to change the theme. Use **Clear Entire Cart** in the sidebar to empty the cart.

## Business Rules

| Rule | Details |
|---|---|
| Product ID | Must be a positive whole number. |
| Duplicate IDs | Adding a product with an existing ID increases its quantity. The same ID cannot be used for a different name or price. |
| Subtotal | Sum of price multiplied by quantity for every item. |
| Tax | 5 percent, calculated on the subtotal after the discount. |
| Coupon `SAVE10` | 10 percent off when the subtotal is at least Rs. 1000. |
| Coupon `SAVE20` | 20 percent off when the subtotal is at least Rs. 5000. |
| Currency | Prices are shown in Rs. (Indian Rupees). |

## API Reference

The Flask server listens on `http://127.0.0.1:5001`. Every cart request must include the `X-Cart-Id` header, which identifies the shopper's cart.

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/health` | Checks that the server is running |
| `GET` | `/api/cart` | Returns the cart items and summary values |
| `POST` | `/api/cart` | Adds a product (`product_id`, `name`, `price`, `quantity`) |
| `PUT` | `/api/cart/<product_id>/quantity` | Sets a new quantity |
| `DELETE` | `/api/cart/<product_id>` | Removes a product |
| `POST` | `/api/cart/clear` | Empties the cart |
| `POST` | `/api/cart/sort-by-price` | Sorts the cart by price |
| `GET` | `/api/cart/search?name=` | Finds products whose names contain the text |
| `POST` | `/api/bill` | Calculates the bill, with an optional `coupon_code` |
| `POST` | `/api/ai/analyze` | Gemini analysis of the cart |
| `POST` | `/api/ai/budget` | Gemini budget advice (`budget`) |
| `POST` | `/api/ai/compare` | Gemini product comparison |
| `POST` | `/api/ai/ask` | Gemini answer to a question (`question`) |
| `POST` | `/api/ai/shopping-list` | Gemini shopping list (`budget`, `purpose`) |

---

## Functions and Methods

This section explains the main functions and libraries used in the project and why each was chosen.

### Cart Logic (`cart_operations.py`)

Each cart item is a list with four values: `[product_id, name, price, quantity]`. Lists were used because they are simple, easy to read, and match the "Python List CRUD" design of the project. Each function below is one small, single-purpose task.

| Function | What it does | Why it is used |
|---|---|---|
| `add_product` | Adds a new product, or increases the quantity if the ID already exists | Checks the rules in one place, so the web and command-line versions behave the same way |
| `search_product` | Finds one product by ID | Used to check for duplicate IDs before adding a product |
| `search_product_by_name` | Finds products whose names contain the search text, ignoring capital letters | Shoppers rarely type the exact product name |
| `update_quantity` | Sets a new quantity for a product | Lets the shopper change the amount without removing and re-adding the item |
| `update_price` | Sets a new price for a product | Used by the command-line menu |
| `delete_product` | Removes a product by ID | Removes an item the shopper no longer wants |
| `clear_cart` | Removes every item | Used by the "Clear Entire Cart" button |
| `calculate_subtotal` | Adds up price times quantity for every item | Base value for the bill, the coupon rules, and the budget comparison |
| `count_products` | Returns the number of different products | Shown as a metric on the Home page |
| `count_total_quantity` | Returns the total number of items | Shown as a metric on the Home page |
| `average_product_price` | Returns the average price of the products | Shown in Cart Analytics |
| `find_expensive_product` | Returns the most expensive product | Shown in Cart Analytics |
| `find_cheapest_product` | Returns the cheapest product | Shown in Cart Analytics |
| `sort_by_price` | Sorts the cart from lowest to highest price | Helps the shopper compare items |
| `apply_coupon` | Returns the discount amount and a message for a coupon code | Keeps coupon rules in one function, so they can be changed easily |
| `calculate_bill` | Returns subtotal, discount, tax, and final amount, all rounded | Gives every interface the same billing numbers |
| `generate_bill` | Builds a formatted text bill | Used by the command-line menu |
| `products_above_price` and `products_below_price` | Return products within a price limit | Used by the command-line filters |
| `low_quantity_products` | Returns products with a small quantity | Helps the shopper spot items that are running low in the cart |
| `remove_duplicate_products` | Merges repeated entries for the same ID | Keeps the cart clean if the same product was added more than once |
| `export_cart_text` | Creates a plain-text report of the cart | Used as the cart description sent to Gemini, so the AI reads the real data |

### AI Assistant (`ai_assistant.py`)

| Function | What it does | Why it is used |
|---|---|---|
| `ask_gemini` | Sends a prompt to Gemini and returns the text answer | One shared function handles the API key check, the model settings, and errors, so the other functions stay short |
| `analyze_cart` | Asks Gemini to review the cart | Gives an overall summary and saving tips |
| `budget_recommendation` | Compares the cart with the shopper's budget | Shows whether the cart fits the budget and where to cut costs |
| `compare_products` | Asks Gemini to compare the products in the cart | Helps the shopper understand relative prices |
| `shopping_advice` | Answers a free-form shopping question | Lets the shopper ask anything about the cart |
| `suggest_shopping_list` | Creates a list of product categories within a budget | Helps plan a shopping trip before adding items |

The prompts ask Gemini to use only the cart data it receives, and to label estimates clearly. This reduces made-up prices.

**Why temperature 0.7 and a 2000-token limit?** The temperature controls how varied the answers are. A value of 0.7 gives natural wording without wild guesses. The token limit keeps each answer a manageable length.

### Web Server (`api_server.py`)

| Item | What it is | Why it is used |
|---|---|---|
| `Flask` and `@app.get`, `@app.post`, `@app.put`, `@app.delete` | Create web routes for each action | Flask is small and easy to read, and it is well suited to a project of this size |
| `request.headers`, `request.get_json`, `request.args` | Read the cart ID, the JSON body, and the URL query | Let the server receive data from the Streamlit interface |
| `jsonify` | Converts Python data into a JSON response | JSON is the standard format for sharing data between two programs |
| `abort` | Stops a request with an error code and message | Gives clear errors, such as a missing cart ID |
| `@app.errorhandler(HTTPException)` | Returns every HTTP error as JSON | The interface always receives an error in the same format |
| `threading.Lock` | Allows only one thread to change the carts at a time | Flask can handle several requests at once, and the lock prevents two requests from damaging the same cart |
| `CARTS.setdefault` | Returns the cart for an ID, creating an empty one if needed | Starts a new cart the first time a browser session makes a request |

### Interface Client (`api_client.py`)

| Item | What it is | Why it is used |
|---|---|---|
| `requests.request` | Sends the HTTP request to Flask | A single function for every method (GET, POST, PUT, DELETE) |
| `timeout` | Limits how long a request waits | Stops the interface from freezing if the server is slow. AI requests get a longer limit because Gemini can take time. |
| `ConnectionError` and `Timeout` | Handle a server that is not running or is too slow | Shows a clear message instead of a crash |
| `ApiError` | A custom error class for this project | Lets the interface show one consistent error message |

### Streamlit Interface (`streamlit_app.py` and `ui_theme.py`)

| Item | Why it is used |
|---|---|
| `st.set_page_config` | Sets the page title and wide layout |
| `st.session_state` | Stores the cart ID and coupon code while the browser session is open |
| `uuid.uuid4().hex` | Creates a unique cart ID for each browser session |
| `st.sidebar.radio` | Creates the page navigation menu |
| `st.form` | Groups the Add Product fields so they are sent together |
| `st.number_input`, `st.text_input`, `st.text_area`, `st.selectbox` | Collect values from the shopper with built-in validation |
| `st.columns` and `st.metric` | Show totals and analytics in a clear grid |
| `st.container(border=True)` | Draws the cards for items, bills, and AI answers |
| `st.spinner` | Shows a loading message while Gemini is working |
| `st.stop` | Stops the page if the Flask server cannot be reached |
| `st.toggle` | Provides the light and dark mode switch |
| `st.markdown` with custom HTML | Draws the styled header, cart items, and bill, with the custom CSS in `ui_theme.py` |
| `html.escape` | Converts special characters in product names into safe text, so names cannot break the page layout |

### Configuration and Utilities

| Item | Why it is used |
|---|---|
| `load_dotenv()` (python-dotenv) | Loads the API key from `.env`, so the key is not written in the code |
| `os.getenv` | Reads settings from the environment, with defaults where needed |
| `google.genai.Client` | Creates the connection to Google Gemini |
| `client.models.generate_content` | Sends the prompt and receives the answer |
| `types.GenerateContentConfig` | Sets the temperature and the maximum answer length |

---

## Testing

Check the Gemini connection:

```bash
python test_gemini.py
```

If the connection works, five practical shopping tips are printed. If the API key is missing, the message "Gemini API key is missing" appears.

To test the cart logic without a browser, run the command-line version:

```bash
python main.py
```

## Troubleshooting

| Problem | Solution |
|---|---|
| "Cannot reach the cart server" in the browser | Start the Flask server first with `python api_server.py`. |
| "Gemini API key is missing" | Check that `.env` is in the project root and contains `GEMINI_API_KEY`. Restart the server after editing it. |
| `ModuleNotFoundError` | Activate the virtual environment and run `pip install -r requirements.txt`. |
| The page does not show the latest changes | Stop Streamlit with `Ctrl+C` and start it again. |
| "Address already in use" | Another program is using the port. Stop it, or change `PORT` in `api_server.py` and `API_URL` in `api_client.py`. |

## Limitations

- Carts are stored in memory. Restarting the Flask server clears all carts.
- There is no database, user login, or order history.
- The Flask development server is used. For public deployment, use a production server such as Gunicorn.
- Coupon codes and tax rate are fixed in the code.

## Possible Improvements

- Store carts in a database such as SQLite or PostgreSQL.
- Add user accounts and saved carts.
- Add product images and categories.
- Add automated tests for the cart logic and the API routes.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## Acknowledgements

- [Streamlit](https://streamlit.io/) for the web interface framework
- [Flask](https://flask.palletsprojects.com/) for the REST API
- [Google Gemini](https://ai.google.dev/) for AI-powered shopping advice
