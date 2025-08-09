const state = {
  products: [],
  cart: JSON.parse(localStorage.getItem("vinay_cart") || "[]"),
};

function saveCart() {
  localStorage.setItem("vinay_cart", JSON.stringify(state.cart));
  updateCartCount();
  renderCart();
}

function formatCurrency(amount) {
  return `$${amount.toFixed(2)}`;
}

function updateCartCount() {
  const count = state.cart.reduce((sum, item) => sum + item.quantity, 0);
  document.getElementById("cart-count").textContent = String(count);
}

function findCartItem(productId) {
  return state.cart.find((i) => i.productId === productId);
}

function addToCart(productId) {
  const existing = findCartItem(productId);
  if (existing) {
    existing.quantity += 1;
  } else {
    state.cart.push({ productId, quantity: 1 });
  }
  saveCart();
}

function removeFromCart(productId) {
  state.cart = state.cart.filter((i) => i.productId !== productId);
  saveCart();
}

function updateQuantity(productId, quantity) {
  const q = Math.max(1, Number(quantity) || 1);
  const item = findCartItem(productId);
  if (item) {
    item.quantity = q;
  }
  saveCart();
}

function renderProducts() {
  const grid = document.getElementById("product-grid");
  grid.innerHTML = "";
  state.products.forEach((p) => {
    const card = document.createElement("div");
    card.className = "card";
    card.innerHTML = `
      <img src="${p.imageUrl}" alt="${p.name}" />
      <div class="card-body">
        <h4 class="card-title">${p.name}</h4>
        <div class="card-desc">${p.description}</div>
        <div class="card-price">${formatCurrency(p.price)}</div>
        <button class="btn btn-primary" data-id="${p.id}">Add to Cart</button>
      </div>
    `;
    card.querySelector("button").addEventListener("click", () => addToCart(p.id));
    grid.appendChild(card);
  });
}

function renderCart() {
  const container = document.getElementById("cart-items");
  const totalEl = document.getElementById("cart-total");
  container.innerHTML = "";

  let total = 0;
  state.cart.forEach((ci) => {
    const product = state.products.find((p) => p.id === ci.productId);
    if (!product) return;
    const line = product.price * ci.quantity;
    total += line;

    const row = document.createElement("div");
    row.className = "cart-item";
    row.innerHTML = `
      <div class="cart-item-title">${product.name}</div>
      <div>${formatCurrency(product.price)}</div>
      <div class="cart-item-qty">
        <input type="number" min="1" value="${ci.quantity}" />
      </div>
      <div>
        <span class="cart-item-remove" role="button">Remove</span>
      </div>
    `;
    row.querySelector("input").addEventListener("change", (e) => {
      updateQuantity(ci.productId, e.target.value);
    });
    row.querySelector(".cart-item-remove").addEventListener("click", () => {
      removeFromCart(ci.productId);
    });
    container.appendChild(row);
  });

  totalEl.textContent = formatCurrency(total);
}

async function fetchProducts() {
  const res = await fetch("/api/products");
  if (!res.ok) throw new Error("Failed to load products");
  state.products = await res.json();
  renderProducts();
  renderCart();
  updateCartCount();
}

function toggleCheckout(show) {
  const form = document.getElementById("checkout-form");
  form.classList.toggle("hidden", !show);
}

async function handleCheckoutSubmit(e) {
  e.preventDefault();
  if (state.cart.length === 0) return;

  const customerName = document.getElementById("customer-name").value.trim();
  const customerEmail = document.getElementById("customer-email").value.trim();

  const order = {
    customerName,
    customerEmail,
    items: state.cart.map((i) => ({ productId: i.productId, quantity: i.quantity })),
  };

  const statusEl = document.getElementById("order-status");
  statusEl.textContent = "Placing order...";

  try {
    const res = await fetch("/api/orders", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(order),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Order failed");

    statusEl.textContent = `Success! Order #${data.orderId} placed. Total ${formatCurrency(data.totalAmount)}`;
    state.cart = [];
    saveCart();
    toggleCheckout(false);
  } catch (err) {
    statusEl.textContent = `Error: ${err.message}`;
  }
}

function initUI() {
  document.getElementById("year").textContent = String(new Date().getFullYear());
  document.getElementById("checkout-btn").addEventListener("click", () => toggleCheckout(true));
  document.getElementById("cancel-checkout").addEventListener("click", () => toggleCheckout(false));
  document.getElementById("checkout-form").addEventListener("submit", handleCheckoutSubmit);
}

window.addEventListener("DOMContentLoaded", () => {
  initUI();
  fetchProducts().catch((e) => console.error(e));
});