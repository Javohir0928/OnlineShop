const leftArrow = document.getElementById('leftArrow');
const rightArrow = document.getElementById('rightArrow');

let imgnum = 1;
 
rightArrow.addEventListener('click', () => {
  const element_prev = document.getElementById(imgnum);
  const element_next = document.getElementById(imgnum + 1);


  if (element_next) {
    element_prev.style.zIndex = 0;
    element_next.style.zIndex = 1;
    imgnum++;
  }
});


leftArrow.addEventListener('click', () => {
  const element_prev = document.getElementById(imgnum);
  const element_past = document.getElementById(imgnum - 1);


  if (element_past) {
    element_prev.style.zIndex = 0;
    element_past.style.zIndex = 1;
    imgnum--;
  }
});



const show_ph_num = document.getElementById('show_ph_num');
const text_show_ph = document.getElementById('text_show_ph');
const text_ph = document.getElementById('text_ph');


show_ph_num.addEventListener("click", () => {
  text_show_ph.style.display = 'none';
  text_ph.style.display = 'block';

});





