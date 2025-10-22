function close_block() {
	const close_button = document.getElementById('close_button');
	const categ_block = document.getElementById('block_categories');
	const sitefone = document.getElementById('fones');

	categ_block.style.display = 'none';
	sitefone.style.display = 'none';
}


function babies() {
	const pht1 = document.getElementById('pht1');
	const categ_block = document.getElementById('block_categories');
	const sitefone = document.getElementById('fones');
	const open_categ = document.getElementById('open_categ');
	const allCount = document.getElementById('all_count');


	categ_block.style.display = 'none';
	sitefone.style.display = 'none';
	open_categ.style.cursor = 'pointer';
	allCount.style.display = 'block';
	window.categorie_mean = '1';

	while (open_categ.firstChild) {
		open_categ.removeChild(open_categ.firstChild);
	}

	const new_baby_categ = `
		<div class="open_categ_block">
			<img src="/static/images/babies.jpg" width="50px" height="50px" style="border-radius: 50%;">
		</div>		
		<div class="block_categ_texts">
			<h3>Детский мир</h3>
			<h2 style="color: #002F34;">Изменить</h2>
		</div>	
	`;

	open_categ.insertAdjacentHTML("beforeend", new_baby_categ);
}


function cars() {
	const pht2 = document.getElementById('pht2');
	const categ_block = document.getElementById('block_categories');
	const sitefone = document.getElementById('fones');
	const open_categ = document.getElementById('open_categ');
	const allCount = document.getElementById('all_count');

	categ_block.style.display = 'none';
	sitefone.style.display = 'none';
	open_categ.style.cursor = 'pointer';
	allCount.style.display = 'block';
	window.categorie_mean = '2';

	while (open_categ.firstChild) {
		open_categ.removeChild(open_categ.firstChild);
	}

	const new_car_categ = `
		<div class="open_categ_block">
			<img src="/static/images/cars.png" width="50px" height="50px" style="border-radius: 50%;">
		</div>	
		<div class="block_categ_texts">
			<h3>Транспорт</h3>
			<h2 style="color: #002F34;">Изменить</h2>
		</div>	
	`;

	open_categ.insertAdjacentHTML("beforeend", new_car_categ);
}

function animals() {
	const pht3 = document.getElementById('pht3');
	const categ_block = document.getElementById('block_categories');
	const sitefone = document.getElementById('fones');
	const open_categ = document.getElementById('open_categ');
	const allCount = document.getElementById('all_count');

	categ_block.style.display = 'none';
	sitefone.style.display = 'none';
	open_categ.style.cursor = 'pointer';
	allCount.style.display = 'block';
	window.categorie_mean = '3';

	while (open_categ.firstChild) {
	  open_categ.removeChild(open_categ.firstChild);
	}

	const new_animal_categ = `
		<div class="open_categ_block">
			<img src="/static/images/animals.jpg" width="50px" height="50px" style="border-radius: 50%;">
		</div>		
		<div class="block_categ_texts">
			<h3>Животные</h3>
			<h2 style="color: #002F34;">Изменить</h2>
		</div>	
	`;

	open_categ.insertAdjacentHTML("beforeend", new_animal_categ);

}

function furniture() {
	const pht4 = document.getElementById('pht4');
	const categ_block = document.getElementById('block_categories');
	const sitefone = document.getElementById('fones');
	const open_categ = document.getElementById('open_categ');
	const allCount = document.getElementById('all_count');


	categ_block.style.display = 'none';
	sitefone.style.display = 'none';
	open_categ.style.cursor = 'pointer';
	allCount.style.display = 'block';
	window.categorie_mean = '4';

	while (open_categ.firstChild) {
	  open_categ.removeChild(open_categ.firstChild);
	}

	const new_furniture_categ = `
		<div class="open_categ_block">
			<img src="/static/images/mebels.jpg" width="50px" height="50px" style="border-radius: 50%;">
		</div>	
		<div class="block_categ_texts">
			<h3>Мебель</h3>
			<h2 style="color: #002F34;">Изменить</h2>
		</div>	
	`;

	open_categ.insertAdjacentHTML("beforeend", new_furniture_categ);

}

function tecnic() {
	const pht5 = document.getElementById('pht5');
	const categ_block = document.getElementById('block_categories');
	const sitefone = document.getElementById('fones');
	const open_categ = document.getElementById('open_categ');
	const allCount = document.getElementById('all_count');

	categ_block.style.display = 'none';
	sitefone.style.display = 'none';
	open_categ.style.cursor = 'pointer';
	allCount.style.display = 'block';
	window.categorie_mean = '5';

	while (open_categ.firstChild) {
	  open_categ.removeChild(open_categ.firstChild);
	}

	const new_tecnic_categ = `
		<div class="open_categ_block">
			<img src="/static/images/electronics.jpeg" width="50px" height="50px" style="border-radius: 50%;">
		</div>		
		<div class="block_categ_texts">
			<h3>Техника</h3>
			<h2 style="color: #002F34;">Изменить</h2>
		</div>
	`;

	open_categ.insertAdjacentHTML("beforeend", new_tecnic_categ);

}

function clothes() {
	const pht6 = document.getElementById('pht6');
	const categ_block = document.getElementById('block_categories');
	const sitefone = document.getElementById('fones');
	const open_categ = document.getElementById('open_categ');
	const allCount = document.getElementById('all_count');

	categ_block.style.display = 'none';
	sitefone.style.display = 'none';
	open_categ.style.cursor = 'pointer';
	allCount.style.display = 'block';
	window.categorie_mean = '6';

	while (open_categ.firstChild) {
	  open_categ.removeChild(open_categ.firstChild);
	}

	const new_clothes_categ = `
		<div class="open_categ_block">
			<img src="/static/images/clothes.jpg" width="50px" height="50px" style="border-radius: 50%;">
		</div>		
		<div class="block_categ_texts">
			<h3>Одежды</h3>
			<h2 style="color: #002F34;">Изменить</h2>
		</div>
	`;

	open_categ.insertAdjacentHTML("beforeend", new_clothes_categ);

}

function sport() {
	const pht7 = document.getElementById('pht7');
	const categ_block = document.getElementById('block_categories');
	const sitefone = document.getElementById('fones');
	const open_categ = document.getElementById('open_categ');
	const allCount = document.getElementById('all_count');

	categ_block.style.display = 'none';
	sitefone.style.display = 'none';
	open_categ.style.cursor = 'pointer';
	allCount.style.display = 'block';
	window.categorie_mean = '7';

	while (open_categ.firstChild) {
	  open_categ.removeChild(open_categ.firstChild);
	}

	const new_sport_categ = `
		<div class="open_categ_block">
			<img src="/static/images/sport.jpg" width="50px" height="50px" style="border-radius: 50%;">
		</div>		
		<div class="block_categ_texts">
			<h3>Спорт</h3>
			<h2 style="color: #002F34;">Изменить</h2>
		</div>
	`;

	open_categ.insertAdjacentHTML("beforeend", new_sport_categ);
}

function work() {
	const pht8 = document.getElementById('pht8');
	const categ_block = document.getElementById('block_categories');
	const sitefone = document.getElementById('fones');
	const open_categ = document.getElementById('open_categ');
	const allCount = document.getElementById('all_count');

	categ_block.style.display = 'none';
	sitefone.style.display = 'none';
	open_categ.style.cursor = 'pointer';
	allCount.style.display = 'block';
	window.categorie_mean = '8';

	while (open_categ.firstChild) {
	  open_categ.removeChild(open_categ.firstChild);
	}

	const new_work_categ = `
		<div class="open_categ_block">
		  <img src="/static/images/works.png" width="50px" height="50px" style="border-radius: 50%;">
		</div>	
		<div class="block_categ_texts">
		  	<h3>Работа</h3>
			<h2 style="color: #002F34;">Изменить</h2>
		</div>
	`;

	open_categ.insertAdjacentHTML("beforeend", new_work_categ);

}