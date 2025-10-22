function createMobileCategories() {
  const categoriesData = [
    { name: "Детский мир", image: "/static/images/babies.jpg", onClick: "babies()" },
    { name: "Транспорт", image: "/static/images/cars.png", onClick: "cars()" },
    { name: "Животные", image: "/static/images/animals.jpg", onClick: "animals()" },
    { name: "Мебель", image: "/static/images/mebels.jpg", onClick: "furniture()" },
    { name: "Техника", image: "/static/images/electronics.jpeg", onClick: "tecnic()" },
    { name: "Одежда", image: "/static/images/clothes.jpg", onClick: "clothes()" },
    { name: "Спорт", image: "/static/images/sport.jpg", onClick: "sport()" },
    { name: "Работа", image: "/static/images/works.png", onClick: "work()" }
  ];

  const categoriesGrid = document.querySelector('.categories_grid');
  categoriesGrid.innerHTML = '';

  categoriesData.forEach(category => {
    const categoryItem = document.createElement('button');
    categoryItem.className = 'category_item';
    categoryItem.onclick = new Function(category.onClick);
    categoryItem.innerHTML = `
      <img src="${category.image}" alt="${category.name}">
      <h3>${category.name}</h3>
    `;
    categoriesGrid.appendChild(categoryItem);
  });
}


function open_categ() {
  const openModalButton = document.getElementById('open_categ');
  const modalContainer = document.getElementById('block_categories');
  const sitefone = document.getElementById('fones');

  if (window.innerWidth <= 600) {
    createMobileCategories();
  }

  modalContainer.style.display = 'block';
  sitefone.style.display = 'block';
}


window.addEventListener('load', createMobileCategories);
window.addEventListener('resize', createMobileCategories);
