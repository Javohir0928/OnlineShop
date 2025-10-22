function crt_pay_block() {
	var overway = document.getElementById('overway');

	overway.style.display = 'block';
	document.body.style.overflowY = 'hidden';

	var centeredBlock = document.getElementById("centeredBlock");
	centeredBlock.style.display = 'block';

	var stripe = Stripe('pk_test_51Pk46KRqMIvU57lEkEMWEcmSV8nbhthLtBQVgDANw9omMpy20MMy0XqLohaMmdn5rBwh5rmcYZe0TPrUAkVZT16T006Uaf0Scz');

    // Создай элемент для ввода данных карты
    var elements = stripe.elements();
    var cardElement = elements.create('card', {
	  style: {
	    base: {
	      fontSize: '16px',
	      fontFamily: '"Helvetica Neue", Helvetica, sans-serif',
	    },
	  },
	  // Отключаем поле для ввода индекса
	  hidePostalCode: true
	});

    // Добавь элемент для ввода данных карты на страницу
    cardElement.mount('#card-element');

    // Обработай событие ввода данных карты и покажи ошибки при необходимости
    cardElement.on('change', function(event) {
      var displayError = document.getElementById('card-errors');
      if (event.error) {
        displayError.textContent = event.error.message;
      } else {
        displayError.textContent = '';
      }
    });

    // Найди форму оплаты
    var form = document.getElementById('payment-form');

    // Обработай событие отправки формы
    form.addEventListener('submit', function(event) {
      event.preventDefault();

      // Заблокируй кнопку отправки, чтобы избежать множественных отправок
      document.getElementById('submit-button').disabled = true;

      // Отправь данные карты на сервер Stripe для обработки
      stripe.createToken(cardElement).then(function(result) {
        if (result.error) {
          // Покажи ошибку, если данные карты введены неправильно
          var errorElement = document.getElementById('card-errors');
          errorElement.textContent = result.error.message;
          // Разблокируй кнопку отправки
          document.getElementById('submit-button').disabled = false;
        } else {
          // Отправь токен на сервер вашего приложения для дальнейшей обработки
          stripeTokenHandler(result.token);
        }
      });
    });

    // Отправка токена на сервер вашего приложения для обработки платежа
    function stripeTokenHandler(token) {
      // Создай скрытое поле формы и добавь туда токен Stripe
      var form = document.getElementById('payment-form');
      var hiddenInput = document.createElement('input');
      hiddenInput.setAttribute('type', 'hidden');
      hiddenInput.setAttribute('name', 'stripeToken');
      hiddenInput.setAttribute('value', token.id);
      form.appendChild(hiddenInput);

      // Отправь форму на сервер вашего приложения
      form.submit();
    }
}


function close_bill() {
	var overway = document.getElementById('overway');
	var centeredBlock = document.getElementById("centeredBlock");

	overway.style.display = 'none';
	centeredBlock.style.display = 'none';

	document.body.style.overflowY = 'auto';
}