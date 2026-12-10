//array used
const products = [
  {
    name: 'Canvas Tote Bag',
    price: 450,
    image: 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS5y6hWnqDeuLCHO6fvGFiqoy6V0X8U1uBSJlG4_t5Upg&s=10',
    imageAlt: 'Canvas tote bag'
  },
  {
    name: 'Desk Plant',
    price: 280,
    image: 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ6ekMoeQscyUZHTPGrnUSOPd91J55jcwkbQkwSFq1Gqw&s=10',
    imageAlt: 'Green plant in a pot'
  },
  {
    name: 'Filter-Coffee Cup',
    price: 350,
    image: 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRqudIoFcIPSTaNm568-GXgdSAQJW_sehf_89l5t6cGZQ&s=10',
    imageAlt: 'Coffee cup'
  },
  {
    name: 'Notebook',
    price: 180,
    image: 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT1xIDmTQYuCbHQ9qQdxVPAZ7EnFSPgT-WRnDzQMltUDQ&s=10',
    imageAlt: 'Notebook and pen on a desk'
  },
  {
    name: 'Headphones',
    price: 1200,
    image: 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRe7fO88crpnEriuqFh51lAX-dOb_O49QRBFyBdi5UT7w&s=10',
    imageAlt: 'Over-ear headphones'
  },
  {
    name: 'Table Lamp',
    price: 950,
    image: 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQNX7PxPKb6g8-1lCoh2FevKyMVPuNY6XJpXw4SJaCbfA&s=10',
    imageAlt: 'Table lamp'
  }
];

//two variables remember what is in the cart
let cartCount = 0;
let cartTotal = 0;

// Find reusable card layout from the HTML.
const productList = document.querySelector('#product-list');
const productCardTemplate = document.querySelector('#product-card-template');

// Clone the HTML card once for each product then fill in its product details
products.forEach(function (product, index) {
  const card = productCardTemplate.content.firstElementChild.cloneNode(true);
  const image = card.querySelector('.product-picture img');
  const addButton = card.querySelector('.add-button');

  image.src = product.image;
  image.alt = product.imageAlt;
  card.querySelector('.product-name').textContent = product.name;
  card.querySelector('.product-price').textContent = `₹${product.price}`;
  addButton.dataset.productNumber = index;

  productList.appendChild(card);
});

productList.addEventListener('click', function (event) {
  if (event.target.classList.contains('add-button')) {
    const productNumber = event.target.dataset.productNumber;
    const selectedProduct = products[productNumber];

    cartCount = cartCount + 1;
    cartTotal = cartTotal + selectedProduct.price;

    document.querySelector('#cart-count').textContent = cartCount;
    document.querySelector('#cart-total').textContent = `₹${cartTotal}`;
  }
});
