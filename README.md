# ✿ Zobi Beauty Store — Online E-Commerce System

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.0+-000000?style=for-the-badge&logo=flask&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

A complete, lightweight, single-file **Online Beauty Shop and E-Commerce System** built with **Python, Flask, HTML, CSS, and JavaScript**. Designed for simplicity and easy deployment, **Zobi Beauty Store** lets customers browse beauty products, filter by category, search in real time, manage a shopping cart, and place orders with unique Order IDs.

---

## ✨ Features

- **Single-File Architecture:** Backend API, product catalog, and responsive frontend all inside `app.py`.
- **Live Search & Category Filtering:** Instantly filter products across *Skincare*, *Makeup*, *Fragrance*, and *Accessories*.
- **Dynamic Shopping Cart:** Add items, adjust quantities, remove products, and view real-time totals formatted in **KSh**.
- **Validated Checkout Flow:** Server-side validation for customer details, cart items, and quantities (1–50 per item).
- **Order ID Generation:** Automatically generates a unique 8-character uppercase Order ID and timestamp for every order.
- **Admin Orders Endpoint:** Retrieve all placed orders via `/api/admin/orders`.
- **Responsive Design:** Clean, mobile-friendly UI tailored for desktop and mobile shoppers.

---

## 🛍️ Product Catalog

| ID | Product Name | Category | Price (KSh) | Description |
| :-: | :--- | :--- | --: | :--- |
| 1 | Hydrating Face Serum | Skincare | 1,850 | A lightweight hydrating facial serum. |
| 2 | Luxury Lipstick | Makeup | 1,200 | Smooth and vibrant lipstick. |
| 3 | Beauty Face Cream | Skincare | 2,200 | Daily moisturizing face cream. |
| 4 | Makeup Brush Set | Accessories | 1,500 | Professional cosmetic brush collection. |
| 5 | Perfume Collection | Fragrance | 3,200 | Elegant everyday fragrance. |
| 6 | Skin Cleansing Set | Skincare | 2,500 | A simple facial cleansing collection. |
| 7 | Makeup Palette | Makeup | 1,900 | Versatile cosmetic colour palette. |
| 8 | Beauty Accessories | Accessories | 950 | Essential beauty accessories. |

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Renders the main Zobi Beauty Store web interface. |
| `GET` | `/api/products` | Returns products. Supports `?category=` and `?search=` query parameters. |
| `GET` | `/api/categories` | Returns the list of available product categories. |
| `POST` | `/api/order` | Validates customer details and cart items, then creates a new order. |
| `GET` | `/api/admin/orders` | Returns all orders currently stored in memory. |

### Example Order Request (`POST /api/order`)

```json
{
  "customer": "Amina Hassan",
  "phone": "+254700000000",
  "address": "123 Kenyatta Avenue, Nairobi",
  "cart": [
    { "id": 1, "quantity": 2 },
    { "id": 5, "quantity": 1 }
  ]
}
```

---

## 🚀 Getting Started

### Prerequisites

- Python **3.8** or higher
- `pip` package manager

### Installation & Running Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/zobi-beauty-store.git
   cd zobi-beauty-store
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open in your browser**
   ```
   http://127.0.0.1:5000
   ```

---

## 📁 Project Structure

```text
zobi-beauty-store/
├── app.py              # Complete Flask backend, API routes, and frontend template
├── requirements.txt    # Python dependencies
├── .gitignore          # Git ignore rules for Python/Flask
└── README.md           # Project documentation
```

---

## ⚠️ Note on Persistence

Orders are currently stored in memory (`orders = []`), meaning they reset whenever the server restarts. For production use, connect a database such as **SQLite**, **PostgreSQL**, or **MySQL**, and add authentication to `/api/admin/orders`.

---

## 📄 License

Distributed under the **MIT License**.

---

© 2026 **Zobi Beauty Store**. All rights reserved.
