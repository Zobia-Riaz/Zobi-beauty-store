# ============================================================
# ZOBI BEAUTY STORE - ONLINE BEAUTY SHOP & E-COMMERCE SYSTEM
# Complete single-file Flask application
# Technologies: Python, Flask, HTML, CSS, JavaScript
# ============================================================
#
# INSTALL:
# pip install flask
#
# RUN:
# python app.py
#
# OPEN:
# http://127.0.0.1:5000
# ============================================================

from flask import Flask, render_template_string, request, jsonify
from datetime import datetime
import uuid

app = Flask(__name__)

products = [
    {
        "id": 1,
        "name": "Hydrating Face Serum",
        "category": "Skincare",
        "price": 1850,
        "image": "https://images.unsplash.com/photo-1601049541289-9b1b7bbbfe19?w=600",
        "description": "A lightweight hydrating facial serum."
    },
    {
        "id": 2,
        "name": "Luxury Lipstick",
        "category": "Makeup",
        "price": 1200,
        "image": "https://images.unsplash.com/photo-1586495777744-4413f21062fa?w=600",
        "description": "Smooth and vibrant lipstick."
    },
    {
        "id": 3,
        "name": "Beauty Face Cream",
        "category": "Skincare",
        "price": 2200,
        "image": "https://images.unsplash.com/photo-1556229010-6c3f2c9ca5f8?w=600",
        "description": "Daily moisturizing face cream."
    },
    {
        "id": 4,
        "name": "Makeup Brush Set",
        "category": "Accessories",
        "price": 1500,
        "image": "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=600",
        "description": "Professional cosmetic brush collection."
    },
    {
        "id": 5,
        "name": "Perfume Collection",
        "category": "Fragrance",
        "price": 3200,
        "image": "https://images.unsplash.com/photo-1541643600914-78b084683601?w=600",
        "description": "Elegant everyday fragrance."
    },
    {
        "id": 6,
        "name": "Skin Cleansing Set",
        "category": "Skincare",
        "price": 2500,
        "image": "https://images.unsplash.com/photo-1571781926291-c477ebfd024b?w=600",
        "description": "A simple facial cleansing collection."
    },
    {
        "id": 7,
        "name": "Makeup Palette",
        "category": "Makeup",
        "price": 1900,
        "image": "https://images.unsplash.com/photo-1512496015851-a90fb38ba796?w=600",
        "description": "Versatile cosmetic colour palette."
    },
    {
        "id": 8,
        "name": "Beauty Accessories",
        "category": "Accessories",
        "price": 950,
        "image": "https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=600",
        "description": "Essential beauty accessories."
    }
]

orders = []


@app.route("/")
def home():
    return render_template_string(HTML)


@app.route("/api/products")
def get_products():
    category = request.args.get("category", "All")
    search = request.args.get("search", "").lower()

    filtered = products

    if category != "All":
        filtered = [
            p for p in filtered
            if p["category"] == category
        ]

    if search:
        filtered = [
            p for p in filtered
            if search in p["name"].lower()
            or search in p["category"].lower()
        ]

    return jsonify(filtered)


@app.route("/api/order", methods=["POST"])
def create_order():
    data = request.get_json(silent=True) or {}

    customer = str(data.get("customer", "")).strip()
    phone = str(data.get("phone", "")).strip()
    address = str(data.get("address", "")).strip()
    cart = data.get("cart", [])

    if not customer or not phone or not address:
        return jsonify({
            "success": False,
            "message": "Please complete all customer details."
        }), 400

    if not isinstance(cart, list) or not cart:
        return jsonify({
            "success": False,
            "message": "Your cart is empty."
        }), 400

    order_items = []
    total = 0

    for item in cart:
        try:
            product_id = int(item["id"])
            quantity = int(item["quantity"])
        except (KeyError, TypeError, ValueError):
            return jsonify({
                "success": False,
                "message": "Invalid cart item."
            }), 400

        product = next(
            (p for p in products if p["id"] == product_id),
            None
        )

        if not product or quantity < 1 or quantity > 50:
            return jsonify({
                "success": False,
                "message": "Invalid product or quantity."
            }), 400

        subtotal = product["price"] * quantity
        total += subtotal

        order_items.append({
            "name": product["name"],
            "quantity": quantity,
            "subtotal": subtotal
        })

    order = {
        "order_id": str(uuid.uuid4())[:8].upper(),
        "customer": customer,
        "phone": phone,
        "address": address,
        "items": order_items,
        "total": total,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "Pending"
    }

    orders.append(order)

    return jsonify({
        "success": True,
        "message": "Order placed successfully!",
        "order": order
    })


@app.route("/api/admin/orders")
def admin_orders():
    return jsonify(orders)


@app.route("/api/categories")
def categories():
    return jsonify([
        "All",
        "Skincare",
        "Makeup",
        "Fragrance",
        "Accessories"
    ])


HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport"
content="width=device-width, initial-scale=1.0">

<title>Zobi Beauty Store</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    background: #fff9fb;
    color: #30232b;
}

header {
    background: #ffffff;
    padding: 20px 6%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #f0dce5;
    position: sticky;
    top: 0;
    z-index: 10;
}

.logo {
    font-size: 25px;
    font-weight: bold;
    color: #bd5283;
}

nav {
    display: flex;
    gap: 20px;
    align-items: center;
}

nav a {
    color: #4c3542;
    text-decoration: none;
    font-size: 14px;
    cursor: pointer;
}

.cart-button {
    border: none;
    background: #bd5283;
    color: white;
    padding: 11px 17px;
    border-radius: 7px;
    cursor: pointer;
}

.hero {
    min-height: 360px;
    background:
    linear-gradient(90deg,
    rgba(53,20,42,.82),
    rgba(53,20,42,.15)),
    url("https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=1400")
    center/cover;

    display: flex;
    align-items: center;
    padding: 50px 8%;
    color: white;
}

.hero-content {
    max-width: 500px;
}

.hero h1 {
    font-size: clamp(35px, 6vw, 60px);
    margin-bottom: 15px;
}

.hero p {
    line-height: 1.7;
    margin-bottom: 22px;
}

.hero button {
    background: white;
    color: #a93f73;
    border: none;
    padding: 14px 24px;
    border-radius: 6px;
    font-weight: bold;
    cursor: pointer;
}

.container {
    max-width: 1200px;
    padding: 35px 20px;
    margin: auto;
}

.section-title {
    text-align: center;
    margin-bottom: 25px;
}

.section-title h2 {
    color: #a93f73;
    font-size: 28px;
}

.section-title p {
    color: #947b88;
    margin-top: 8px;
}

.controls {
    display: flex;
    gap: 12px;
    justify-content: space-between;
    flex-wrap: wrap;
    margin-bottom: 25px;
}

input, select, textarea {
    padding: 12px;
    border: 1px solid #e5c8d6;
    border-radius: 7px;
    outline: none;
    font-family: inherit;
}

.search {
    flex: 1;
    min-width: 190px;
}

.products {
    display: grid;
    grid-template-columns:
    repeat(auto-fit, minmax(220px, 1fr));
    gap: 22px;
}

.product {
    background: white;
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 4px 15px #702b4a12;
    transition: .2s;
}

.product:hover {
    transform: translateY(-5px);
}

.product img {
    width: 100%;
    height: 210px;
    object-fit: cover;
}

.product-info {
    padding: 16px;
}

.category {
    color: #bd5283;
    font-size: 12px;
    margin-bottom: 8px;
}

.product h3 {
    font-size: 16px;
    margin-bottom: 8px;
}

.description {
    color: #907d88;
    font-size: 13px;
    min-height: 35px;
}

.price {
    font-size: 19px;
    font-weight: bold;
    color: #a93f73;
    margin: 13px 0;
}

.add-button {
    width: 100%;
    padding: 12px;
    background: #bd5283;
    border: none;
    color: white;
    border-radius: 6px;
    cursor: pointer;
}

.add-button:hover {
    background: #96345f;
}

.panel {
    background: white;
    padding: 25px;
    border-radius: 12px;
    margin-top: 30px;
    box-shadow: 0 4px 15px #702b4a12;
}

.cart-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 14px 0;
    border-bottom: 1px solid #f0e2e9;
    gap: 10px;
}

.cart-item button {
    background: #f8e8ef;
    color: #a93f73;
    border: none;
    padding: 7px 10px;
    border-radius: 5px;
    cursor: pointer;
}

.cart-total {
    text-align: right;
    font-size: 22px;
    font-weight: bold;
    color: #a93f73;
    margin-top: 20px;
}

.checkout-form {
    display: grid;
    grid-template-columns:
    repeat(auto-fit, minmax(220px, 1fr));
    gap: 12px;
    margin-top: 20px;
}

.checkout-form textarea {
    grid-column: 1 / -1;
    min-height: 90px;
}

.checkout-button {
    background: #bd5283;
    color: white;
    padding: 13px;
    border: none;
    border-radius: 7px;
    cursor: pointer;
}

.message {
    margin-top: 15px;
    padding: 13px;
    background: #f7eaf0;
    color: #96345f;
    border-radius: 7px;
}

footer {
    background: #392433;
    color: white;
    text-align: center;
    padding: 35px 15px;
    margin-top: 50px;
    line-height: 1.8;
}

@media(max-width: 600px) {
    header {
        padding: 15px;
    }

    nav {
        gap: 10px;
    }

    nav a {
        font-size: 12px;
    }

    .logo {
        font-size: 19px;
    }
}
</style>
</head>

<body>

<header>
    <div class="logo">✿ ZOBI BEAUTY</div>

    <nav>
        <a href="#home">Home</a>
        <a href="#shop">Shop</a>
        <a href="#checkout">Checkout</a>

        <button class="cart-button"
        onclick="scrollToCart()">
            Cart (<span id="cartCount">0</span>)
        </button>
    </nav>
</header>

<section class="hero" id="home">
    <div class="hero-content">
        <h1>Discover Your Beauty</h1>

        <p>
            Explore our collection of beauty,
            skincare, makeup and fragrance products.
            Find your favourites in one place.
        </p>

        <button onclick="scrollToShop()">
            SHOP COLLECTION
        </button>
    </div>
</section>

<main class="container" id="shop">

    <div class="section-title">
        <h2>Our Beauty Collection</h2>
        <p>Explore products selected for your beauty routine.</p>
    </div>

    <div class="controls">
        <input
            class="search"
            id="search"
            placeholder="Search beauty products..."
            oninput="loadProducts()">

        <select id="category"
        onchange="loadProducts()">
            <option>All</option>
            <option>Skincare</option>
            <option>Makeup</option>
            <option>Fragrance</option>
            <option>Accessories</option>
        </select>
    </div>

    <div class="products" id="products">
        Loading products...
    </div>

    <section class="panel" id="cart">
        <h2>Shopping Cart</h2>

        <div id="cartItems">
            Your shopping cart is empty.
        </div>

        <div class="cart-total" id="cartTotal">
            Total: KSh 0
        </div>
    </section>

    <section class="panel" id="checkout">
        <h2>Checkout Details</h2>

        <p style="margin-top:10px;color:#907d88">
            Enter your details to place your order.
        </p>

        <form class="checkout-form"
        onsubmit="placeOrder(event)">

            <input
                id="customer"
                placeholder="Full name"
                required>

            <input
                id="phone"
                type="tel"
                placeholder="Phone number"
                required>

            <textarea
                id="address"
                placeholder="Delivery address"
                required></textarea>

            <button class="checkout-button"
            type="submit">
                PLACE ORDER
            </button>
        </form>

        <div id="message"></div>
    </section>

</main>

<footer>
    <h2>ZOBI BEAUTY STORE</h2>

    <p>Beauty • Skincare • Makeup • Fragrance</p>

    <p>Online Beauty Shopping Platform</p>

    <p>© 2026 Zobi Beauty Store. All rights reserved.</p>
</footer>

<script>

let cart = [];
let allProducts = [];

function formatPrice(price) {
    return "KSh " + Number(price).toLocaleString("en-KE");
}

async function loadProducts() {
    const search =
        document.getElementById("search").value;

    const category =
        document.getElementById("category").value;

    const url =
        "/api/products?category=" +
        encodeURIComponent(category) +
        "&search=" +
        encodeURIComponent(search);

    const response = await fetch(url);
    const products = await response.json();

    allProducts = products;

    const container =
        document.getElementById("products");

    if (!products.length) {
        container.innerHTML =
            "<p>No matching products found.</p>";
        return;
    }

    container.innerHTML = products.map(product => `
        <div class="product">

            <img
                src="${product.image}"
                alt="${product.name}"
                loading="lazy">

            <div class="product-info">

                <div class="category">
                    ${product.category}
                </div>

                <h3>${product.name}</h3>

                <p class="description">
                    ${product.description}
                </p>

                <div class="price">
                    ${formatPrice(product.price)}
                </div>

                <button
                    class="add-button"
                    onclick="addToCart(${product.id})">
                    ADD TO CART
                </button>

            </div>
        </div>
    `).join("");
}

function addToCart(id) {
    const product = allProducts.find(
        item => item.id === id
    );

    if (!product) return;

    const existing = cart.find(
        item => item.id === id
    );

    if (existing) {
        existing.quantity++;
    } else {
        cart.push({
            id: product.id,
            name: product.name,
            price: product.price,
            quantity: 1
        });
    }

    updateCart();
}

function removeFromCart(id) {
    cart = cart.filter(item => item.id !== id);
    updateCart();
}

function changeQuantity(id, amount) {
    const item = cart.find(
        product => product.id === id
    );

    if (!item) return;

    item.quantity += amount;

    if (item.quantity <= 0) {
        removeFromCart(id);
    } else {
        updateCart();
    }
}

function updateCart() {
    const container =
        document.getElementById("cartItems");

    const count = cart.reduce(
        (sum, item) => sum + item.quantity, 0
    );

    document.getElementById("cartCount")
        .textContent = count;

    if (!cart.length) {
        container.innerHTML =
            "Your shopping cart is empty.";
    } else {
        container.innerHTML = cart.map(item => `
            <div class="cart-item">

                <div>
                    <strong>${item.name}</strong>
                    <br>
                    ${formatPrice(item.price)}
                </div>

                <div>
                    <button
                    onclick="changeQuantity(${item.id}, -1)">
                        −
                    </button>

                    ${item.quantity}

                    <button
                    onclick="changeQuantity(${item.id}, 1)">
                        +
                    </button>

                    <button
                    onclick="removeFromCart(${item.id})">
                        Remove
                    </button>
                </div>

            </div>
        `).join("");
    }

    const total = cart.reduce(
        (sum, item) =>
            sum + item.price * item.quantity, 0
    );

    document.getElementById("cartTotal")
        .textContent = "Total: " + formatPrice(total);
}

async function placeOrder(event) {
    event.preventDefault();

    if (!cart.length) {
        showMessage("Please add products to your cart.");
        return;
    }

    const orderData = {
        customer:
            document.getElementById("customer").value,

        phone:
            document.getElementById("phone").value,

        address:
            document.getElementById("address").value,

        cart: cart.map(item => ({
            id: item.id,
            quantity: item.quantity
        }))
    };

    try {
        const response = await fetch("/api/order", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(orderData)
        });

        const result = await response.json();

        if (!response.ok || !result.success) {
            showMessage(result.message);
            return;
        }

        showMessage(
            "Order successful! Order ID: " +
            result.order.order_id +
            " | Total: " +
            formatPrice(result.order.total)
        );

        cart = [];
        updateCart();

        event.target.reset();

    } catch (error) {
        showMessage(
            "Unable to connect to the server. Try again."
        );
    }
}

function showMessage(message) {
    document.getElementById("message")
        .innerHTML = `
            <div class="message">${message}</div>
        `;
}

function scrollToShop() {
    document.getElementById("shop")
        .scrollIntoView({behavior: "smooth"});
}

function scrollToCart() {
    document.getElementById("cart")
        .scrollIntoView({behavior: "smooth"});
}

loadProducts();
updateCart();

</script>

</body>
</html>
"""


if __name__ == "__main__":
    print("======================================")
    print(" ZOBI BEAUTY E-COMMERCE SYSTEM")
    print("======================================")
    print("Open: http://127.0.0.1:5000")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
