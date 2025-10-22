import json
from channels.generic.websocket import WebsocketConsumer
from asgiref.sync import async_to_sync
import psycopg2
from datetime import datetime
import pytz


conn = psycopg2.connect(
    database="db_pg1",
    user="postgres",
    password="914314489",
    host="localhost",
    port="5432"
)


cursor = conn.cursor()

class ChatConsumer(WebsocketConsumer):
    def connect(self):
        self.room_group_name = 'test'

        async_to_sync(self.channel_layer.group_add)(
            self.room_group_name,
            self.channel_name
        )

        # print(self.scope["user"])

        self.accept()


    def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message = text_data_json['message']
        user_chat_name = text_data_json['user_chat_name']
        user_chat1_name = text_data_json['user_chat1_name']
        chat_page = text_data_json['chat_page']


        moscow_timezone = pytz.timezone('Europe/Moscow')
        current_time = datetime.now(moscow_timezone)
        real_msc = current_time.strftime('%Y-%m-%d %H:%M')
        msc_wtext = datetime.strptime(real_msc.split(' ')[0], '%Y-%m-%d')
        str_t = msc_wtext.strftime('%d %B')

        cursor.execute("SELECT user1 FROM user_chats")
        len_texts = cursor.fetchall()

        chang_len = len(len_texts) + 1

        cursor.execute("INSERT INTO user_chats (user1, user2, user_text, user_chat_nm, msg_time, msg_numb) VALUES (%s, %s, %s, %s, %s, %s)", (user_chat1_name, user_chat_name, message.strip(), chat_page, real_msc, chang_len))
        conn.commit()

        cursor.execute("SELECT readn1 FROM user_reads WHERE user1 = %s AND user2 = %s;", (f"{user_chat1_name}", f"{user_chat_name}"))
        readn_u1 = cursor.fetchone()

        cursor.execute("SELECT readn2 FROM user_reads WHERE user2 = %s AND user1 = %s;", (f"{user_chat1_name}", f"{user_chat_name}"))
        readn_u2 = cursor.fetchone()

        if readn_u1 != None:
            cursor.execute("UPDATE user_reads SET readn1 = %s WHERE user1 = %s AND user2 = %s;", (int(readn_u1[0]) + 1, f"{user_chat1_name}", f"{user_chat_name}"))
            conn.commit()

            cursor.execute("UPDATE user_reads SET readn2 = %s WHERE user1 = %s AND user2 = %s;", (0, f"{user_chat1_name}", f"{user_chat_name}"))
            conn.commit()

        elif readn_u2 != None:
            cursor.execute("UPDATE user_reads SET readn2 = %s WHERE user2 = %s AND user1 = %s;", (int(readn_u2[0]) + 1, f"{user_chat1_name}", f"{user_chat_name}"))
            conn.commit()

            cursor.execute("UPDATE user_reads SET readn1 = %s WHERE user2 = %s AND user1 = %s;", (0, f"{user_chat1_name}", f"{user_chat_name}"))
            conn.commit()

        else:
            cursor.execute("INSERT INTO user_reads (user1, user2, readn_page, readn1, readn2) VALUES (%s, %s, %s, %s, %s)", (str(user_chat1_name), str(user_chat_name), chat_page, 1, 0))
            conn.commit()

        async_to_sync(self.channel_layer.group_send)(
            self.room_group_name,
            {
                'type':'chat_message',
                'message':message,
                'user_chat_name':user_chat_name.split('@')[0],
                'user_chat1_name':user_chat1_name.split('@')[0],
                'chat_page': chat_page,
                'real_msc': real_msc.split(' ')[1],
                'real_msc2': real_msc.split(' ')[0],
                "str_t": str_t
            }
        )


    def chat_message(self, event):
        message = event['message']
        user_chat1_name = event['user_chat1_name']
        user_chat_name = event['user_chat_name']
        chat_page = event['chat_page']

        moscow_timezone = pytz.timezone('Europe/Moscow')
        current_time = datetime.now(moscow_timezone)
        real_msc = current_time.strftime('%Y-%m-%d %H:%M')
        msc_wtext = datetime.strptime(real_msc.split(' ')[0], '%Y-%m-%d')
        str_t = msc_wtext.strftime('%d %B')


        self.send(text_data=json.dumps({
            'type':'chat',
            'message':message,
            'user_chat_name':user_chat_name.split('@')[0],
            'user_chat1_name':user_chat1_name.split('@')[0],
            'chat_page':chat_page,
            'real_msc': real_msc.split(' ')[1],
            'real_msc2': real_msc.split(' ')[0],
            "str_t": str_t
        }))