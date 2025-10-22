let url = `ws://${window.location.host}/ws/socket-server/`;

const chatSocket = new WebSocket(url);

chatSocket.onmessage = function(e){
    let data = JSON.parse(e.data)
    console.log('Data:', data)
    console.log(data.chat_page, chat_page)
    console.log(data.real_msc2)
    console.log(last_txt_time.value)

    if (data.real_msc2 === last_txt_time.value) {
    	console.log(true)
    } else {
    	console.log(false)
    }


    if(data.type === 'chat') {
    	let chat_msg = document.getElementById('chat_msg');
    	let chat_userself_pg = document.getElementById(data.chat_page);


    	if (data.chat_page === chat_page) {
    		if (data.real_msc2 === last_txt_time.value) {
	    		if (data.user_chat1_name === request_user) {
					const ChatMsgHTML = `	
			    		<div class="message-chat sent-chat">
							<div class="message-content-chat">
								${data.message}
								<div class="time-check-chat">
									<div class="time-chat">${data.real_msc}</div>
									<div class="checkmark-chat">
										<img src="/static/images/no_read.png" height="100%">
									</div>
								</div>
							</div>
						</div>
					`;

					chat_msg.insertAdjacentHTML("beforeend", ChatMsgHTML);

					const nameChatElements = document.querySelectorAll('.name-chat');
					const timeChatElements = document.querySelectorAll('.time-chat');
					
					nameChatElements.forEach((element, index) => {
						if (element.textContent.trim() === data.user_chat_name || element.textContent.trim() === data.user_chat_name1) {
							if (index < timeChatElements.length) {
								timeChatElements[index].textContent = data.real_msc; // Замените на нужное значение
							}
						}
					});

				} else {
					const ChatMsgHTML = `	
			    		<div class="message-chat received-chat">
							<div class="message-content-chat">
								${data.message}
								<div class="time-check-chat">
									<div class="time-chat">${data.real_msc}</div>
								</div>
							</div>
						</div>
					`;

					chat_msg.insertAdjacentHTML("beforeend", ChatMsgHTML);

					const nameChatElements = document.querySelectorAll('.name-chat');
					const timeChatElements = document.querySelectorAll('.time-chat');
					
					nameChatElements.forEach((element, index) => {
						if (element.textContent.trim() === data.user_chat_name || element.textContent.trim() === data.user_chat_name1) {
							if (index < timeChatElements.length) {
								timeChatElements[index].textContent = data.real_msc; // Замените на нужное значение
							}
						}
					});
				}
			} else {
				if (data.user_chat1_name === request_user) {
					const ChatMsgHTML = `	
						<div style="height: auto; width: 100%; border-bottom: 1px solid black;">
		                  <p style="font-size: 10; text-align: center;">${data.str_t}</p>
		                </div>

			    		<div class="message-chat sent-chat">
							<div class="message-content-chat">
								${data.message}
								<div class="time-check-chat">
									<div class="time-chat">${data.real_msc}</div>
									<div class="checkmark-chat">
										<img src="/static/images/no_read.png" height="100%">
									</div>
								</div>
							</div>
						</div>
					`;

					chat_msg.insertAdjacentHTML("beforeend", ChatMsgHTML);

					const nameChatElements = document.querySelectorAll('.name-chat');
					const timeChatElements = document.querySelectorAll('.time-chat');
					
					nameChatElements.forEach((element, index) => {
						if (element.textContent.trim() === data.user_chat_name || element.textContent.trim() === data.user_chat_name1) {
							if (index < timeChatElements.length) {
								timeChatElements[index].textContent = data.real_msc; // Замените на нужное значение
							}
						}
					});

				} else {
					const ChatMsgHTML = `
						<div style="height: auto; width: 100%; border-bottom: 1px solid black;">
		                  <p style="font-size: 10; text-align: center;">${data.str_t}</p>
		                </div>

			    		<div class="message-chat received-chat">
							<div class="message-content-chat">
								${data.message}
								<div class="time-check-chat">
									<div class="time-chat">${data.real_msc}</div>
									<div class="checkmark-chat">
										<img src="/static/images/no_read.png" height="100%">
									</div>
								</div>
							</div>
						</div>
					`;

					chat_msg.insertAdjacentHTML("beforeend", ChatMsgHTML);

					const nameChatElements = document.querySelectorAll('.name-chat');
					const timeChatElements = document.querySelectorAll('.time-chat');
					
					nameChatElements.forEach((element, index) => {
						if (element.textContent.trim() === data.user_chat_name || element.textContent.trim() === data.user_chat_name1) {
							if (index < timeChatElements.length) {
								timeChatElements[index].textContent = data.real_msc; // Замените на нужное значение
							}
						}
					});
				}
			}
    	}

    	console.log(data.user_chat1_name, user_chat1_name.split('@')[0])

    	let chat_users_block = document.getElementById('chat_users_block');

    	if (chat_userself_pg != null) {
    		console.log('ok')
			if (data.user_chat1_name === user_chat1_name.split('@')[0]) {
				chat_userself_pg.textContent = "Вы: " + data.message;
			} else {
				chat_userself_pg.textContent = data.message;
			}

		} else {
			console.log('no ok')
			if (data.user_chat1_name === user_chat1_name.split('@')[0]) {
				if (request_user === data.user_chat_name || request_user === data.user_chat1_name) {
					const ChatUserHTML = `
						<a href="http://127.0.0.1:8000/users_chat/${data.chat_page}/" style="all: unset;">
							<ul class="chat-list-chat" id="chat_users_block">
								<li class="chat-list-item-chat">
									<div class="chat-list-header-chat">
										<div class="avatar-chat">М</div>
										<div class="name-chat">${data.user_chat_name}</div>
										<div class="time-chat">10:30</div>
									</div>
									<div class="last-message-chat" id="${chat_page}">Вы: ${data.message}</div>
								</li>
							</ul>
						</a>
					`;

					chat_users_block.insertAdjacentHTML("beforeend", ChatUserHTML);
				}


			} else {
				if (request_user === data.user_chat_name || request_user === data.user_chat1_name) {
					const ChatUserHTML = `
						<a href="http://127.0.0.1:8000/users_chat/${data.chat_page}/" style="all: unset;">
							<ul class="chat-list-chat" id="chat_users_block">
								<li class="chat-list-item-chat">
									<div class="chat-list-header-chat">
										<div class="avatar-chat">М</div>
										<div class="name-chat">${data.user_chat_name}</div>
										<div class="time-chat">10:30</div>
									</div>
									<div class="last-message-chat" id="${chat_page}">${data.message}</div>
								</li>
							</ul>
						</a>
					`;

					chat_users_block.insertAdjacentHTML("beforeend", ChatUserHTML);
				}
			}
		}
    }
}

let last_txt_time = document.getElementById('last_txt_time');
let msg_button = document.getElementById('send_msg_button');
let form = document.getElementById('msg_form');
let inp1 = document.getElementById('chat_send_input');
let user_chat_name = document.getElementById('user_chat_name').value;
let user_chat1_name = document.getElementById('user_chat1_name').value;
let chat_page = document.getElementById('chat_page').value;
let request_user = document.getElementById('request_user').value;
console.log(user_chat1_name);


msg_button.addEventListener('click', (e)=> {
	e.preventDefault();
	let message = inp1.value;
	let check_msg = message.trim()
	if (check_msg.length > 0) {
		chatSocket.send(JSON.stringify({
			'message': message,
			'user_chat_name': user_chat_name,
			'user_chat1_name': user_chat1_name,	
			'chat_page': chat_page
		}));

		form.reset();
	}
})



