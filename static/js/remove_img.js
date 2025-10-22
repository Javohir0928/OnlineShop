function remove_img() {
	const buttons_container = document.getElementById('cont_butt');
	const rem_button = document.getElementById('rem_img')

	window.file_id1 = null;
	window.file_id2 = null;
	window.file_id3 = null;
	window.file_id4 = null;
	window.file_id5 = null;
	window.file_id6 = null;
	window.file_id7 = null;
	window.file_id8 = null;

	while (buttons_container.firstChild) {
	  buttons_container.removeChild(buttons_container.firstChild);
	}

	const buttonsHtml = `
	  <div class="photos_item">
          <button id="choose-image1" onclick="cr_post1()" style="cursor: pointer; border: none; background-color: white;">
            <img src="/static/images/down_photo.png" id="src_name1" width="200px" height="150px">
          </button>
        </div>

        <!-- <script src="{% static 'js/cr_post1.js' %}"></script> -->

        <div class="photos_item">
          <button id="choose-image2" onclick="cr_post2()" style="cursor: pointer; border: none; background-color: white;">
            <img src="/static/images/down_photo.png" width="200px" height="150px">
          </button>
        </div>

        <div class="photos_item">
          <button id="choose-image3" onclick="cr_post3()" style="cursor: pointer; border: none; background-color: white;">
            <img src="/static/images/down_photo.png" width="200px" height="150px">
          </button>
        </div>

        <div class="photos_item">
          <button id="choose-image4" onclick="cr_post4()" style="cursor: pointer; border: none; background-color: white;">
            <img src="/static/images/down_photo.png" width="200px" height="150px">
          </button>
        </div>

        <div class="photos_item">
          <button id="choose-image5" onclick="cr_post5()" style="cursor: pointer; border: none; background-color: white;">
            <img src="/static/images/down_photo.png" width="200px" height="150px">
          </button>
        </div>


        <div class="photos_item">
          <button id="choose-image6" onclick="cr_post6()" style="cursor: pointer; border: none; background-color: white;">
            <img src="/static/images/down_photo.png" width="200px" height="150px">
          </button>
        </div>

        <div class="photos_item">
          <button id="choose-image7" onclick="cr_post7()" style="cursor: pointer; border: none; background-color: white;">
            <img src="/static/images/down_photo.png" width="200px" height="150px">
          </button>
        </div>

        <div class="photos_item">
          <button id="choose-image8" onclick="cr_post8()" style="cursor: pointer; border: none; background-color: white;">
            <img src="/static/images/down_photo.png" width="200px" height="150px">
          </button>
        </div>
	`;

  buttons_container.insertAdjacentHTML("beforeend", buttonsHtml);
}