const block1 = document.getElementById('block1_in_post');
const error1 = document.getElementById('er1');
const block2 = document.getElementById('description');
const error2 = document.getElementById('er2');
const block3 = document.getElementById('block3_in_post')
const error3 = document.getElementById('er3');
const block4 = document.getElementById('block4_in_post');
const error4 = document.getElementById('er4');
const block5 = document.getElementById('block5_in_post');
const error5 = document.getElementById('er5');

const finished_post_button = document.getElementById("finished_post_button");
const send_value1 = document.getElementById("send_value1");
const send_value2 = document.getElementById("send_value2");
const send_value3 = document.getElementById("send_value3");
const send_value4 = document.getElementById("send_value4");
const send_value5 = document.getElementById("send_value5");

const send_categ1 = document.getElementById('send_categ1');

const send_png1 = document.getElementById('send_png1');
const send_png2 = document.getElementById('send_png2');
const send_png3 = document.getElementById('send_png3');
const send_png4 = document.getElementById('send_png4');
const send_png5 = document.getElementById('send_png5');
const send_png6 = document.getElementById('send_png6');
const send_png7 = document.getElementById('send_png7');
const send_png8 = document.getElementById('send_png8');

function isPositiveFloat(text) {
    if (/^\d+(\.\d+)?$/.test(text) && parseFloat(text) > 0) {
        return true;
    }
    
    return false;
}

function isPhoneNumber(text) {
    if (text.charAt(0) !== '+' || text.length > 20 || text.length < 5) {
      return false;
    }
  
    for (let i = 1; i < text.length; i++) {
      if (isNaN(text[i])) {
        return false;
      }
    }
  
    return true;
}

block1.addEventListener('input', () => {
    const inputValue1 = block1.value;
    if (inputValue1.length >= 16) {
        if (block2.value.length >= 40 && isPositiveFloat(block3.value) && block4.value.length >= 2) {
            finished_post_button.disabled = false;
            send_value1.value = block1.value;
            send_value2.value = block2.value;
            send_value3.value = block3.value;
            send_value4.value = block4.value;
            if (block5.value.length === 0) {
                send_value5.value = 'undefinded';
            } else {
                send_value5.value = block5.value;
            }

            send_categ1.value = window.categorie_mean;

            if (typeof window.file_id1 === 'undefined') {
                send_png1.value = '/static/images/not_ph.jpg';
            } else {
                send_png1.value = window.file_id1;
            }

            if (typeof window.file_id2 === 'undefined') {
                send_png2.value = '/static/images/not_ph.jpg';
            } else {
                send_png2.value = window.file_id2;
            }

            // Повторите аналогичные проверки для оставшихся переменных window.file_id3, ..., window.file_id8

            if (typeof window.file_id3 === 'undefined') {
                send_png3.value = '/static/images/not_ph.jpg';
            } else {
                send_png3.value = window.file_id3;
            }

            if (typeof window.file_id4 === 'undefined') {
                send_png4.value = '/static/images/not_ph.jpg';
            } else {
                send_png4.value = window.file_id4;
            }

            if (typeof window.file_id5 === 'undefined') {
                send_png5.value = '/static/images/not_ph.jpg';
            } else {
                send_png5.value = window.file_id5;
            }

            if (typeof window.file_id6 === 'undefined') {
                send_png6.value = '/static/images/not_ph.jpg';
            } else {
                send_png6.value = window.file_id6;
            }

            if (typeof window.file_id7 === 'undefined') {
                send_png7.value = '/static/images/not_ph.jpg';
            } else {
                send_png7.value = window.file_id7;
            }

            if (typeof window.file_id8 === 'undefined') {
                send_png8.value = '/static/images/not_ph.jpg';
            } else {
                send_png8.value = window.file_id8;
            }
        }

    }
});

block1.addEventListener("keydown", (event) => {
  const key = event.key;
  const value = block1.value;

  // Запрет пробела в начале
  if (key === " " && value.length === 0) {
    event.preventDefault();
  }

  // Запрет двух подряд
  if (key === " " && value[value.length - 1] === " ") {
    event.preventDefault();
  }

  if (value.length >= 70 && !["Backspace", "Delete", "ArrowLeft", "ArrowRight"].includes(key)) {
    event.preventDefault();
  }
});

block1.addEventListener("paste", (event) => {
  event.preventDefault();
});


block2.addEventListener('input', () => {
    const inputValue2 = block2.value.trim();
    if (inputValue2.length >= 40) {
        if (block1.value.length >= 16 && isPositiveFloat(block3.value) && block4.value.length >= 2) {
            finished_post_button.disabled = false;
            send_value1.value = block1.value;
            send_value2.value = block2.value;
            send_value3.value = block3.value;
            send_value4.value = block4.value;
            if (block5.value.length === 0) {
                send_value5.value = 'undefinded';
            } else {
                send_value5.value = block5.value;
            }

            send_categ1.value = window.categorie_mean;

            if (typeof window.file_id1 === 'undefined') {
                send_png1.value = '/static/images/not_ph.jpg';
            } else {
                send_png1.value = window.file_id1;
            }

            if (typeof window.file_id2 === 'undefined') {
                send_png2.value = '/static/images/not_ph.jpg';
            } else {
                send_png2.value = window.file_id2;
            }

            // Повторите аналогичные проверки для оставшихся переменных window.file_id3, ..., window.file_id8

            if (typeof window.file_id3 === 'undefined') {
                send_png3.value = '/static/images/not_ph.jpg';
            } else {
                send_png3.value = window.file_id3;
            }

            if (typeof window.file_id4 === 'undefined') {
                send_png4.value = '/static/images/not_ph.jpg';
            } else {
                send_png4.value = window.file_id4;
            }

            if (typeof window.file_id5 === 'undefined') {
                send_png5.value = '/static/images/not_ph.jpg';
            } else {
                send_png5.value = window.file_id5;
            }

            if (typeof window.file_id6 === 'undefined') {
                send_png6.value = '/static/images/not_ph.jpg';
            } else {
                send_png6.value = window.file_id6;
            }

            if (typeof window.file_id7 === 'undefined') {
                send_png7.value = '/static/images/not_ph.jpg';
            } else {
                send_png7.value = window.file_id7;
            }

            if (typeof window.file_id8 === 'undefined') {
                send_png8.value = '/static/images/not_ph.jpg';
            } else {
                send_png8.value = window.file_id8;
            }
        }

    } else {
        finished_post_button.disabled = true;
    }
});

block2.addEventListener("keydown", (event) => {
  const key = event.key;
  const value = block2.value;

  // Запрет пробела в начале
  if (key === " " && value.length === 0) {
    event.preventDefault();
  }

  if (key === " " && value[value.length - 1] === " ") {
    event.preventDefault();
  }

  if (value.length >= 900  && !["Backspace", "Delete", "ArrowLeft", "ArrowRight"].includes(key)) {
    event.preventDefault();
  }
});

block2.addEventListener("paste", (event) => {
  event.preventDefault();
});

block3.addEventListener('input', () => {
    const inputValue3 = block3.value.trim();
    if (isPositiveFloat(inputValue3)) {
        error3.innerHTML = '<p id="er3" style="color: green;">Введите цену продукта. <img src="/static/images/true_icon.png" style="width: 15px;"></p>'
        if (block2.value.length >= 40 && block1.value.length >= 16 && block4.value.length >= 2) {
            finished_post_button.disabled = false;
            send_value1.value = block1.value;
            send_value2.value = block2.value;
            send_value3.value = block3.value;
            send_value4.value = block4.value;
            if (block5.value.length === 0) {
                send_value5.value = 'undefinded';
            } else {
                send_value5.value = block5.value;
            }

            send_categ1.value = window.categorie_mean;

            if (typeof window.file_id1 === 'undefined') {
                send_png1.value = '/static/images/not_ph.jpg';
            } else {
                send_png1.value = window.file_id1;
            }

            if (typeof window.file_id2 === 'undefined') {
                send_png2.value = '/static/images/not_ph.jpg';
            } else {
                send_png2.value = window.file_id2;
            }

            // Повторите аналогичные проверки для оставшихся переменных window.file_id3, ..., window.file_id8

            if (typeof window.file_id3 === 'undefined') {
                send_png3.value = '/static/images/not_ph.jpg';
            } else {
                send_png3.value = window.file_id3;
            }

            if (typeof window.file_id4 === 'undefined') {
                send_png4.value = '/static/images/not_ph.jpg';
            } else {
                send_png4.value = window.file_id4;
            }

            if (typeof window.file_id5 === 'undefined') {
                send_png5.value = '/static/images/not_ph.jpg';
            } else {
                send_png5.value = window.file_id5;
            }

            if (typeof window.file_id6 === 'undefined') {
                send_png6.value = '/static/images/not_ph.jpg';
            } else {
                send_png6.value = window.file_id6;
            }

            if (typeof window.file_id7 === 'undefined') {
                send_png7.value = '/static/images/not_ph.jpg';
            } else {
                send_png7.value = window.file_id7;
            }

            if (typeof window.file_id8 === 'undefined') {
                send_png8.value = '/static/images/not_ph.jpg';
            } else {
                send_png8.value = window.file_id8;
            }
        }
        
    } else {
        error3.innerHTML = '<p id="er3" style="color: red;">Введите цену продукта. <img src="/static/images/wrong_icon.png" style="width: 15px;"></p>'
        finished_post_button.disabled = true;
    }
});

block3.addEventListener("keypress", (event) => {
  if (event.key === " ") {
    event.preventDefault();
  }
});


block3.addEventListener("paste", (event) => {
  event.preventDefault();
});

block3.addEventListener("keydown", (event) => {
    const key = event.key;
    const value = block3.value;

    // Запрет пробела в начале
    if (key === " " && value.length === 0) {
        event.preventDefault();
    }

    if (value.length >= 6  && !["Backspace", "Delete", "ArrowLeft", "ArrowRight"].includes(key)) {
        event.preventDefault();
    }
});


block4.addEventListener('input', () => {
    const inputValue4 = block4.value;
    if (inputValue4.length < 2) {
        error4.style.display = "block";
        finished_post_button.disabled = true;
    } else {
        error4.style.display = "none";
        if (block2.value.length >= 40 && block1.value.length >= 16 && isPositiveFloat(block3.value)) {  
            finished_post_button.disabled = false;
            send_value1.value = block1.value;
            send_value2.value = block2.value;
            send_value3.value = block3.value;
            send_value4.value = block4.value;
            if (block5.value.length === 0) {
                send_value5.value = 'undefinded';
            } else {
                send_value5.value = block5.value;
            }

            send_categ1.value = window.categorie_mean;

            if (typeof window.file_id1 === 'undefined') {
                send_png1.value = '/static/images/not_ph.jpg';
            } else {
                send_png1.value = window.file_id1;
            }

            if (typeof window.file_id2 === 'undefined') {
                send_png2.value = '/static/images/not_ph.jpg';
            } else {
                send_png2.value = window.file_id2;
            }

            // Повторите аналогичные проверки для оставшихся переменных window.file_id3, ..., window.file_id8

            if (typeof window.file_id3 === 'undefined') {
                send_png3.value = '/static/images/not_ph.jpg';
            } else {
                send_png3.value = window.file_id3;
            }

            if (typeof window.file_id4 === 'undefined') {
                send_png4.value = '/static/images/not_ph.jpg';
            } else {
                send_png4.value = window.file_id4;
            }

            if (typeof window.file_id5 === 'undefined') {
                send_png5.value = '/static/images/not_ph.jpg';
            } else {
                send_png5.value = window.file_id5;
            }

            if (typeof window.file_id6 === 'undefined') {
                send_png6.value = '/static/images/not_ph.jpg';
            } else {
                send_png6.value = window.file_id6;
            }

            if (typeof window.file_id7 === 'undefined') {
                send_png7.value = '/static/images/not_ph.jpg';
            } else {
                send_png7.value = window.file_id7;
            }

            if (typeof window.file_id8 === 'undefined') {
                send_png8.value = '/static/images/not_ph.jpg';
            } else {
                send_png8.value = window.file_id8;
            }

        }
    }
});

block4.addEventListener("keydown", (event) => {
  const key = event.key;
  const value = block4.value;

  // Запрет пробела в начале
  if (key === " " && value.length === 0) {
    event.preventDefault();
  }

  // Запрет двух подряд
  if (key === " " && value[value.length - 1] === " ") {
    event.preventDefault();
  }

  if (value.length >= 50 && !["Backspace", "Delete", "ArrowLeft", "ArrowRight"].includes(key)) {
    event.preventDefault();
  }
});

block4.addEventListener("paste", (event) => {
  event.preventDefault();
});

block4.addEventListener("keydown", (event) => {
    const key = event.key;
    const value = block4.value;

    // Запрет пробела в начале
    if (key === " " && value.length === 0) {
        event.preventDefault();
    }

    if (value.length >= 40  && !["Backspace", "Delete", "ArrowLeft", "ArrowRight"].includes(key)) {
        event.preventDefault();
    }
});


block5.addEventListener('input', () => {
    const inputValue5 = block5.value;
    if (!isPhoneNumber(inputValue5)) {
        send_value5.value = 'undefinded';
        error5.style.display = "block";
    } else {
        send_value5.value = block5.value;
        error5.style.display = "none";
    }
});


block5.addEventListener("keypress", (event) => {
  const value = block5.value;
  const key = event.key;

  if (event.key === " ") {
    event.preventDefault();
  }

  if (value.length >= 30 && !["Backspace", "Delete", "ArrowLeft", "ArrowRight"].includes(key)) {
    event.preventDefault();
  }
});

block5.addEventListener("paste", (event) => {
  event.preventDefault();
});



window.addEventListener('beforeunload', function (event) {
    if (!finished_post_button.contains(event.target)) {
        send_value1.value = '';
        send_value2.value = '';
        send_value3.value = '';
        send_value4.value = '';
        send_value5.value = '';
        send_categ1.value = '';
        send_png1.value = '';
        send_png2.value = '';
        send_png3.value = '';
        send_png4.value = '';
        send_png5.value = '';
        send_png6.value = '';
        send_png7.value = '';
        send_png8.value = '';
    }

});