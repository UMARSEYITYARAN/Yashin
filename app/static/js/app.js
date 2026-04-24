
// 3. Savat funksiyalari
function addToCart(id) {
    const product = products.find(p => p.id === id);
    cart.push(product);
    updateCartUI();
}

function updateCartUI() {
    const cartItems = document.getElementById('cart-items');
    const cartCount = document.getElementById('cart-count');
    const cartTotal = document.getElementById('cart-total');

    if(cartCount) cartCount.innerText = cart.length;
    if(cartItems) {
        cartItems.innerHTML = cart.map((item, index) => `
            <div class="cart-item">
                <div>
                    <div>${item.name}</div>
                    <small>${item.price.toLocaleString()} so'm</small>
                </div>
                <button onclick="removeFromCart(${index})" style="color:red; border:none; background:none; cursor:pointer; font-size:18px;">✕</button>
            </div>
        `).join('');
    }

    const total = cart.reduce((sum, item) => sum + item.price, 0);
    if(cartTotal) cartTotal.innerText = total.toLocaleString();
}

function removeFromCart(index) {
    cart.splice(index, 1);
    updateCartUI();
}

function toggleCart() {
    const cartPanel = document.getElementById('cart-panel');
    if(cartPanel) cartPanel.classList.toggle('active');
}

// 4. Navigatsiya (Home / Checkout)
function showPage(pageId) {
    const home = document.getElementById('home');
    const checkout = document.getElementById('checkout');
    const cartPanel = document.getElementById('cart-panel');

    if(home) home.classList.add('hidden');
    if(checkout) checkout.classList.add('hidden');

    const target = document.getElementById(pageId);
    if(target) target.classList.remove('hidden');

    if(pageId === 'home' && cartPanel) {
        cartPanel.classList.remove('active');
    }
    window.scrollTo(0,0);
}

// 5. Auth Modal Mantig'i
function toggleModal(modalId) {
    const modal = document.getElementById(modalId);
    if(modal) {
        modal.style.display = (modal.style.display === 'block') ? 'none' : 'block';
    }
}

function switchAuth(cardId) {
    const cards = document.querySelectorAll('.auth-card');
    cards.forEach(card => card.classList.add('hidden'));

    const target = document.getElementById(cardId);
    if(target) target.classList.remove('hidden');
}

// Tashqariga bosilganda modalni yopish
window.onclick = function(event) {
    const modal = document.getElementById('auth-modal');
    if (event.target == modal) {
        modal.style.display = "none";
    }
}

// 6. Buyurtma berish formasi
const orderForm = document.getElementById('order-form');
if(orderForm) {
    orderForm.addEventListener('submit', (e) => {
        e.preventDefault();
        alert("Rahmat! Buyurtmangiz qabul qilindi.");
        cart = [];
        updateCartUI();
        showPage('home');
    });
}

// Dastlabki yuklanish
initProducts();

document.querySelectorAll('.product-card').forEach(card => {
  card.addEventListener('click', () => {
    const details = card.querySelector('.details');
    details.style.display =
      details.style.display === 'block' ? 'none' : 'block';
  });
});
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.product-card').forEach(card => {
    card.addEventListener('click', () => {
      const details = card.querySelector('.details');
      if (details.style.display === 'block') {
        details.style.display = 'none';
      } else {
        details.style.display = 'block';
      }
    });
  });
});
