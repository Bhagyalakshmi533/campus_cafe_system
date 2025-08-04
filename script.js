// ✅ Quantity Increase (+)
document.querySelectorAll('.plus').forEach(button => {
  button.addEventListener('click', function () {
    const countSpan = this.parentElement.querySelector('.item-count');
    countSpan.textContent = parseInt(countSpan.textContent) + 1;
    updateCart();
  });
});

// ✅ Quantity Decrease (−)
document.querySelectorAll('.minus').forEach(button => {
  button.addEventListener('click', function () {
    const countSpan = this.parentElement.querySelector('.item-count');
    const current = parseInt(countSpan.textContent);
    if (current > 0) {
      countSpan.textContent = current - 1;
      updateCart();
    }
  });
});

// ✅ Update Cart Summary (total + items list)
function updateCart() {
  const cartDetails = document.getElementById('cart-details');
  const totalDisplay = document.getElementById('total-display');
  cartDetails.innerHTML = '';

  let totalPrice = 0;

  document.querySelectorAll('.menu-item').forEach(item => {
    const name = item.querySelector('.item-name').textContent.trim();
    const price = parseFloat(item.getAttribute('data-price'));
    const count = parseInt(item.querySelector('.item-count').textContent);

    if (count > 0) {
      const itemLine = document.createElement('p');
      itemLine.textContent = `${name} × ${count} = ₹${price * count}`;
      cartDetails.appendChild(itemLine);

      totalPrice += price * count;
    }
  });

  totalDisplay.textContent = `Total: ₹${totalPrice}`;
}

// ✅ Place Order and Send to Backend
document.querySelector('.place-order').addEventListener('click', function () {
  let selectedItems = [];
  let totalPrice = 0;

  document.querySelectorAll('.menu-item').forEach(item => {
    const name = item.querySelector('.item-name').textContent.trim();
    const price = parseFloat(item.getAttribute('data-price'));
    const count = parseInt(item.querySelector('.item-count').textContent);

    if (count > 0) {
      selectedItems.push({
        name: name,
        price: price,
        quantity: count
      });
      totalPrice += price * count;
    }
  });

  if (selectedItems.length === 0) {
    alert("Please select at least one item before placing an order.");
    return;
  }

  // ✅ Send to Flask backend
  fetch('http://127.0.0.1:5000/place-order', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      items: selectedItems,
      total_price: totalPrice
    })
  })
  .then(response => response.json())
  .then(data => {
    alert(data.message || "Order placed successfully!");
  })
  .catch(error => {
    console.error('Error:', error);
    alert("Failed to place order.");
  });
});
