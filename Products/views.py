from django.shortcuts import render
from django.contrib.auth import login, logout, authenticate
from django.shortcuts import redirect
from django.contrib.auth.models import User
from django.conf import settings
from allauth.socialaccount.models import SocialAccount

import random
import re
import psycopg2
import json
import smtplib
import pytz
from email.mime.text import MIMEText
from datetime import datetime


conn = psycopg2.connect(
    database="db_pg1",
    user="postgres",
    password="914314489",
    host="localhost",
    port="5432"
)


cursor = conn.cursor()


def reg_pg(request):
    if request.method == 'POST':
        name = request.POST.get('username')
        pwd = request.POST.get('password')

        try:
            create_user = User.objects.create_user(username=name, password=pwd)
            create_user.save()
            user = authenticate(request, username=name, password=pwd)
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')

        except:
            user = authenticate(request, username=name, password=pwd)
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')

        gm_code = random.randint(10000, 99999)
        cursor.execute("INSERT INTO users (user_gmail, user_password, user_status, user_code, bill) VALUES (%s, %s, %s, %s, %s);", (name, pwd, "inactive", gm_code, "0"))
        conn.commit()

        try:
            send_to_email(name, gm_code)
            cursor.execute("UPDATE users SET user_status = %s WHERE user_gmail = %s;", ("inactive", f"{name}"))
            conn.commit()
            return redirect("verify_pg")

        except:
            return redirect('reg_in')

   

def log_error(request):
    if request.method == 'POST':
        name = request.POST.get('username')
        pwd = request.POST.get('password')
           
        gm_code = random.randint(10000, 99999)
        cursor.execute("UPDATE users SET user_code = %s WHERE user_gmail = %s;", (gm_code, name))
        conn.commit()

        try:
            create_user = User.objects.create_user(username=name, password=pwd)
            create_user.save()
            user = authenticate(request, username=name, password=pwd)
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')
            try:
                send_to_email(name, gm_code)
                cursor.execute("UPDATE users SET user_status = %s WHERE user_gmail = %s;", ("inactive", f"{name}"))
                conn.commit()
                return redirect("verify_pg")

            except:
                return redirect('reg_pg')

        except:
            try:
                send_to_email(name, gm_code)
                user = authenticate(request, username=name, password=pwd)
                login(request, user, backend='django.contrib.auth.backends.ModelBackend')
                cursor.execute("UPDATE users SET user_status = %s WHERE user_gmail = %s;", ("inactive", f"{name}"))
                conn.commit()
                return redirect("verify_pg")


            except:
                return redirect('reg_pg')

        
def gm_send_code(request):
    if request.method == 'POST':
        gm_user = request.user

        cursor.execute("UPDATE users SET user_status = %s WHERE user_gmail = %s;", ("active", f"{gm_user}"))
        conn.commit()

        return redirect("main_pg")
    
def resend_code(request):
    gmail_user = request.user
    gmail_code = random.randint(10000, 99999)
    send_to_email(str(gmail_user), gmail_code)

    cursor.execute("UPDATE users SET user_status = %s, user_code = %s WHERE user_gmail = %s;", ("inactive", gmail_code, f"{gmail_user}"))
    conn.commit()

    return redirect("verify_pg")

def log_pg(request):
    cursor.execute("SELECT user_gmail FROM users")
    users_kortej = cursor.fetchall()

    users_list = [item[0] for item in users_kortej]
    users_list_json = json.dumps(users_list)

    cursor.execute("SELECT user_password FROM users")
    users_kortej2 = cursor.fetchall()

    users_list2 = [item[0] for item in users_kortej2]
    users_list_json2 = json.dumps(users_list2)

    return render(request, "singin.html", {"users_list": users_list_json, "users_list2": users_list_json2})

def reg_in(request):
    cursor.execute("SELECT user_gmail FROM users")
    users_kortej = cursor.fetchall()

    users_list = [item[0] for item in users_kortej]
    users_list_json = json.dumps(users_list)

    return render(request, "register.html", {"users_list": users_list_json})

def verify_pg(request):
    gm_user = request.user
    cursor.execute("SELECT user_code FROM users WHERE user_gmail = %s;", (f"{gm_user}",))
    value = cursor.fetchone()

    return render(request, "gm_check.html", {"gmail_code": value[0]})

def log_out(request):
    logout(request)
    return redirect("reg_in")

def main_pg(request):
    gm_user = request.user
    cursor.execute("SELECT user_status FROM users WHERE user_gmail = %s;", (f"{gm_user}",))
    value = cursor.fetchone()

    print(request.user.username)
    print(gm_user)

    if value != None:
        if value[0] == "active":
            cursor.execute("SELECT inp1 FROM posts")
            product_name = cursor.fetchall()
            cursor.execute("SELECT post_date FROM posts")
            product_date = cursor.fetchall()
            cursor.execute("SELECT inp3 FROM posts")
            product_price = cursor.fetchall()
            cursor.execute("SELECT inp4 FROM posts")
            product_city = cursor.fetchall()
            cursor.execute("SELECT img1 FROM posts")
            product_img = cursor.fetchall()
            cursor.execute("SELECT page_num FROM posts")
            product_page = cursor.fetchall()


            if len(product_img) >= 30:
                return render(request, "main.html", {"product_name": product_name[::-1], "product_date": product_date[::-1], "product_price": product_price[::-1], "product_city": product_city[::-1], "product_img": product_img[::-1], "product_page": product_page[::-1], "products_num": range(30)})

            else:
                return render(request, "main.html", {"product_name": product_name[::-1], "product_date": product_date[::-1], "product_price": product_price[::-1], "product_city": product_city[::-1], "product_img": product_img[::-1], "product_page": product_page[::-1], "products_num": range(len(product_img))})

        else:
            return redirect("reg_in")  

    else:
        return redirect("reg_in")      


def custom_signup_complete(request):
    user = request.user
    social_account = user.socialaccount_set.filter(provider='google').first()

    email = user.email
    password = user.username

    if social_account:
        extra_data = social_account.extra_data
        # Здесь вы можете использовать extra_data
    cursor.execute("SELECT user_password FROM users WHERE user_gmail = %s;", (f"{email}",))
    user_password = cursor.fetchone()

    if user_password != None:
        user_auth2 = authenticate(request, username=email, password=user_password[0])
        login(request, user_auth2, backend='django.contrib.auth.backends.ModelBackend')

        cursor.execute("UPDATE users SET user_status = %s WHERE user_gmail = %s;", ("active", user.email))
        conn.commit()

        return redirect('main_pg')

    cursor.execute("INSERT INTO users (user_gmail, user_password, user_status, user_code, bill) VALUES (%s, %s, %s, %s, %s);", (user.email, user.username, "active", 12345, "0"))
    conn.commit()

    create_user = User.objects.create_user(username=email, password=password)
    create_user.save()
    user_auth = authenticate(request, username=email, password=password)
    login(request, user_auth, backend='django.contrib.auth.backends.ModelBackend')
    
    # return render(request, 'custom_signup_complete.html', {'user': user, 'extra_data': extra_data})
    return redirect('main_pg')

def signup_through_github(request):
    return render(request, 'custom_signup_complete.html')

def cr_post(request):
    gm_user = request.user
    cursor.execute("SELECT user_status FROM users WHERE user_gmail = %s;", (f"{gm_user}",))
    value = cursor.fetchone()
    if value != None:
        if value[0] == "active":
            divide_gm = str(request.user)
            user_name = divide_gm.split("@")
            if len(user_name[0]) < 38:
                return render(request, "cr_post.html", {"user_name": user_name[0]})


            else:
                return render(request, "cr_post.html", {"user_less": f"{user_name[0][:38]}..."})

        else:
            return redirect("reg_in")  

    else:
        return redirect("reg_in")


def get_post_el(request):
    gm_user = request.user
    cursor.execute("SELECT user_status FROM users WHERE user_gmail = %s;", (f"{gm_user}",))
    value = cursor.fetchone()
    if value != None:
        if value[0] == "active":
            send_value1 = request.POST.get('send_value1')
            send_value2 = request.POST.get('send_value2')
            send_value3 = request.POST.get('send_value3')
            send_value4 = request.POST.get('send_value4')
            send_value5 = request.POST.get('send_value5')

            send_categ1 = request.POST.get('send_categ1')

            moscow_timezone = pytz.timezone('Europe/Moscow')
            current_time = datetime.now(moscow_timezone)
            date_cr_post = current_time.strftime('%Y-%m-%d %H:%M')

            send_png1 = request.POST.get('send_png1')
            send_png2 = request.POST.get('send_png2')
            send_png3 = request.POST.get('send_png3')
            send_png4 = request.POST.get('send_png4')
            send_png5 = request.POST.get('send_png5')
            send_png6 = request.POST.get('send_png6')
            send_png7 = request.POST.get('send_png7')
            send_png8 = request.POST.get('send_png8')

            # print(f"{send_value5}\n{send_png1}\n{send_categ1}")

            if send_value1 != None:
                cursor.execute("SELECT inp5 FROM posts WHERE user_name = %s AND inp1 = %s AND inp2 = %s AND inp3 = %s AND inp4 = %s;", (f"{gm_user}", send_value1, send_value2, send_value3, send_value4))
                check_inp1 = cursor.fetchone()

                if check_inp1 == None:
                # print(f"1.{send_value1}\n2.{send_value2}\n3.{send_value3}\n4.{send_value4}\n5.{send_value5}\n6.{send_categ1}\n7.{send_png1}\n8.{send_png2}\n9.{send_png3}\n10.{send_png4}\n11.{send_png5}\n12.{send_png6}\n13.{send_png7}\n14.{send_png8}")
                    cursor.execute("SELECT pg_all_num FROM postspgnum;")
                    value_all_pg_num = cursor.fetchone()                
                    cursor.execute("INSERT INTO posts (inp1, inp2, inp3, inp4, inp5, categ_num, img1, img2, img3, img4, img5, img6, img7, img8, user_name, post_date, page_num) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);", (send_value1, send_value2, send_value3, send_value4, send_value5, send_categ1, send_png1, send_png2, send_png3, send_png4, send_png5, send_png6, send_png7, send_png8, f"{gm_user}", date_cr_post, value_all_pg_num[0]+1))
                    cursor.execute("UPDATE postspgnum SET pg_all_num = %s", (value_all_pg_num[0]+1,))
                    conn.commit()

                cursor.execute("SELECT inp1 FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_maintext = cursor.fetchall()
                cursor.execute("SELECT inp3 FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_price = cursor.fetchall()
                cursor.execute("SELECT img1 FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_png = cursor.fetchall()
                cursor.execute("SELECT inp4 FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_city = cursor.fetchall()
                cursor.execute("SELECT post_date FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_date = cursor.fetchall()
                cursor.execute("SELECT page_num FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_linkn = cursor.fetchall()
                cursor.execute("SELECT categ_num FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_categorie = cursor.fetchall()

                post_nums = len(value_post_maintext)

                if len(value_post_maintext) % 3 != 0:
                    product_block_len = (len(value_post_maintext) // 3 + 1) * 320 + (len(value_post_maintext) // 3) * 10
                    product_block_rows = len(value_post_maintext) / 3
                else:
                    product_block_len = (len(value_post_maintext) // 3) * 320 + (len(value_post_maintext) // 3 - 1) * 10
                    product_block_rows = len(value_post_maintext) // 3 + 1

                return render(request, "save_val.html", {"value_post_maintext": value_post_maintext, "value_post_price": value_post_price, "value_post_png": value_post_png, "value_post_city": value_post_city, "value_post_date": value_post_date, "product_block_len": product_block_len, "product_block_rows": product_block_rows, "post_nums": range(post_nums), "value_post_linkn": value_post_linkn, "value_post_categorie": value_post_categorie})

            else:
                cursor.execute("SELECT inp1 FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_maintext = cursor.fetchall()
                cursor.execute("SELECT inp3 FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_price = cursor.fetchall()
                cursor.execute("SELECT img1 FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_png = cursor.fetchall()
                cursor.execute("SELECT inp4 FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_city = cursor.fetchall()
                cursor.execute("SELECT post_date FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_date = cursor.fetchall()
                cursor.execute("SELECT page_num FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_linkn = cursor.fetchall()
                cursor.execute("SELECT categ_num FROM posts WHERE user_name = %s;", (f"{gm_user}",))
                value_post_categorie = cursor.fetchall()

                post_nums = len(value_post_maintext)

                if len(value_post_maintext) % 3 != 0:
                    product_block_len = (len(value_post_maintext) // 3 + 1) * 320 + (len(value_post_maintext) // 3) * 10
                    product_block_rows = len(value_post_maintext) / 3
                else:
                    product_block_len = (len(value_post_maintext) // 3) * 320 + (len(value_post_maintext) // 3 - 1) * 10
                    product_block_rows = len(value_post_maintext) // 3 + 1


                if value_post_maintext == None:
                    return render(request, "save_val.html")
                else:
                    return render(request, "save_val.html", {"value_post_maintext": value_post_maintext, "value_post_price": value_post_price, "value_post_png": value_post_png, "value_post_city": value_post_city, "value_post_date": value_post_date, "product_block_len": product_block_len, "product_block_rows": product_block_rows, "post_nums": range(post_nums), "value_post_linkn": value_post_linkn, "value_post_categorie": value_post_categorie})    

        else:
            return redirect("reg_in")  

    else:
        return redirect("reg_in") 


def posts_page(request, page_number):
    gm_user = request.user
    cursor.execute("SELECT user_status FROM users WHERE user_gmail = %s;", (f"{gm_user}",))
    value = cursor.fetchone()
    if value != None:
        if value[0] == "active":
            cursor.execute("SELECT inp1 FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_inp1 = cursor.fetchone()
            cursor.execute("SELECT inp2 FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_inp2 = cursor.fetchone()
            cursor.execute("SELECT inp3 FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_inp3 = cursor.fetchone()
            cursor.execute("SELECT inp4 FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_inp4 = cursor.fetchone()
            cursor.execute("SELECT inp5 FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_inp5 = cursor.fetchone()
            cursor.execute("SELECT categ_num FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_categ1 = cursor.fetchone()
            cursor.execute("SELECT img1 FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_png1 = cursor.fetchone()
            cursor.execute("SELECT img2 FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_png2 = cursor.fetchone()
            cursor.execute("SELECT img3 FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_png3 = cursor.fetchone()
            cursor.execute("SELECT img4 FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_png4 = cursor.fetchone()
            cursor.execute("SELECT img5 FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_png5 = cursor.fetchone()
            cursor.execute("SELECT img6 FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_png6 = cursor.fetchone()
            cursor.execute("SELECT img7 FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_png7 = cursor.fetchone()
            cursor.execute("SELECT img8 FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_png8 = cursor.fetchone()
            cursor.execute("SELECT user_name FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_username1 = cursor.fetchone()
            cursor.execute("SELECT post_date FROM posts WHERE page_num = %s;", (f"{page_number}",))
            value_date1 = cursor.fetchone()


            cursor.execute("SELECT user1 FROM user_chats")
            chat_user1 = cursor.fetchone()

            if chat_user1 != None:
                cursor.execute("SELECT user1 FROM user_chats")
                chat_user1 = cursor.fetchall()
                cursor.execute("SELECT user2 FROM user_chats")
                chat_user2 = cursor.fetchall()

                for ind in range(0, len(chat_user1)):
                    if str(chat_user1[ind][0]) == str(request.user) and str(chat_user2[ind][0]) == str(value_username1[0]):
                        username1 = str(value_username1[0])
                        cursor.execute("SELECT user_chat_nm FROM user_chats WHERE user1=%s AND user2=%s;", (str(request.user), username1))
                        chats_num = cursor.fetchone()
                        
                        return render(request, 'product_page.html', {'page_number': page_number, 'value_inp1': value_inp1, 'value_inp2': value_inp2, 'value_inp3': value_inp3, 'value_inp4': value_inp4, 'value_inp5': value_inp5, 'value_categ1': value_categ1, 'value_png1': value_png1, "value_png2": value_png2, "value_png3": value_png3, "value_png4": value_png4, "value_png5": value_png5, "value_png6": value_png6, "value_png7": value_png7, "value_png8": value_png8, "value_username1": value_username1, "value_date1": value_date1, "chats_num": chats_num[0], "stripe_key": settings.STRIPE_TEST_PUBLISHABLE_KEY})

                    elif str(chat_user2[ind][0]) == str(request.user) and str(chat_user1[ind][0]) == str(value_username1[0]):
                        username1 = str(value_username1[0])
                        cursor.execute("SELECT user_chat_nm FROM user_chats WHERE user2=%s AND user1=%s;", (str(request.user), username1))
                        chats_num = cursor.fetchone()

                        return render(request, 'product_page.html', {'page_number': page_number, 'value_inp1': value_inp1, 'value_inp2': value_inp2, 'value_inp3': value_inp3, 'value_inp4': value_inp4, 'value_inp5': value_inp5, 'value_categ1': value_categ1, 'value_png1': value_png1, "value_png2": value_png2, "value_png3": value_png3, "value_png4": value_png4, "value_png5": value_png5, "value_png6": value_png6, "value_png7": value_png7, "value_png8": value_png8, "value_username1": value_username1, "value_date1": value_date1, "chats_num": chats_num[0], "stripe_key": settings.STRIPE_TEST_PUBLISHABLE_KEY})


            cursor.execute("SELECT pg_all_chats FROM postspgnum")
            chats_num = cursor.fetchone()

            # print(chats_num)

            cursor.execute("UPDATE postspgnum SET pg_all_chats = %s", (chats_num[0]+1,))
            conn.commit()


            return render(request, 'product_page.html', {'page_number': page_number, 'value_inp1': value_inp1, 'value_inp2': value_inp2, 'value_inp3': value_inp3, 'value_inp4': value_inp4, 'value_inp5': value_inp5, 'value_categ1': value_categ1, 'value_png1': value_png1, "value_png2": value_png2, "value_png3": value_png3, "value_png4": value_png4, "value_png5": value_png5, "value_png6": value_png6, "value_png7": value_png7, "value_png8": value_png8, "value_username1": value_username1, "value_date1": value_date1, "chats_num": chats_num[0]+1, "stripe_key": settings.STRIPE_TEST_PUBLISHABLE_KEY})

        else:
            return redirect("reg_in")  

    else:
        return redirect("reg_in") 


def main_chat_user(request):
    gm_user = request.user
    cursor.execute("SELECT user_status FROM users WHERE user_gmail = %s;", (f"{gm_user}",))
    value = cursor.fetchone()
    if value != None:
        if value[0] == "active":
            cursor.execute("SELECT user_chat_nm FROM user_chats WHERE user1 = %s;", (f"{gm_user}",))
            chat_us1_nm = cursor.fetchall()
            cursor.execute("SELECT user_chat_nm FROM user_chats WHERE user2 = %s;", (f"{gm_user}",))
            chat_us2_nm = cursor.fetchall()

            all_chats_num = recieve_all_nm(chat_us1_nm, chat_us2_nm)

            return render(request, "chat_mn.html", {"all_chats_num": all_chats_num})

        else:
            return redirect("reg_in")  

    else:
        return redirect("reg_in") 

def users_chat(request, chat_page):
    gm_user = request.user
    cursor.execute("SELECT user_status FROM users WHERE user_gmail = %s;", (f"{gm_user}",))
    value = cursor.fetchone()
    if value != None:
        if value[0] == "active":
            cr_user_nm = request.POST.get("cr_user_nm")

            if cr_user_nm != None:
                cursor.execute("SELECT user1 FROM user_chats WHERE user_chat_nm = %s;", (chat_page,))
                chat_user1 = cursor.fetchone()

                if chat_user1 != None:
                    cursor.execute("SELECT user1 FROM user_chats WHERE user_chat_nm = %s;", (chat_page,))
                    chat_userrrr1 = cursor.fetchall()
                    cursor.execute("SELECT user2 FROM user_chats WHERE user_chat_nm = %s;", (chat_page,))
                    chat_userrrr2 = cursor.fetchall()
                    cursor.execute("SELECT user_text FROM user_chats WHERE user_chat_nm = %s;", (chat_page,))
                    chat_textttt = cursor.fetchall()
                    cursor.execute("SELECT msg_time FROM user_chats WHERE user_chat_nm = %s;", (chat_page,))
                    msg_timeeee = cursor.fetchall()
                    cursor.execute("SELECT msg_numb FROM user_chats WHERE user_chat_nm = %s;", (chat_page,))
                    msg_queue = cursor.fetchall()

                    sorted_indices = sorted(range(len(msg_queue)), key=lambda x: msg_queue[x])

                    # Переупорядочиваем списки b и c согласно отсортированным индексам списка a
                    chat_user1 = [chat_userrrr1[i] for i in sorted_indices]
                    chat_user2 = [chat_userrrr2[i] for i in sorted_indices]
                    chat_text = [chat_textttt[i] for i in sorted_indices]
                    msg_time = [msg_timeeee[i] for i in sorted_indices]
                    msg_timee = new_day(msg_time)

                    print(msg_timee)

                    texts_len = len(chat_text)

                    cursor.execute("SELECT user_chat_nm FROM user_chats WHERE user1 = %s;", (f"{gm_user}",))
                    chat_us1_nm = cursor.fetchall()
                    cursor.execute("SELECT user_chat_nm FROM user_chats WHERE user2 = %s;", (f"{gm_user}",))
                    chat_us2_nm = cursor.fetchall()

                    all_chats_num = recieve_all_nm(chat_us1_nm, chat_us2_nm)
                    print(all_chats_num)

                    cursor.execute("SELECT user1 FROM user_reads WHERE readn_page = %s;", (str(chat_page),))
                    user1_readn1 = cursor.fetchone()
                    cursor.execute("SELECT user2 FROM user_reads WHERE readn_page = %s;", (str(chat_page),))
                    user2_readn2 = cursor.fetchone()

                    cursor.execute("SELECT readn1 FROM user_reads WHERE readn_page = %s;", (str(chat_page),))
                    user1readn = cursor.fetchone()
                    cursor.execute("SELECT readn2 FROM user_reads WHERE readn_page = %s;", (str(chat_page),))
                    user2readn = cursor.fetchone()

                    if str(request.user) == str(user1_readn1[0]):
                        print(chat_page)
                        cursor.execute("UPDATE user_reads SET readn2 = %s WHERE readn_page = %s;", (0, str(chat_page)))
                        conn.commit()

                    elif str(request.user) == str(user2_readn2[0]):
                        print(chat_page)
                        cursor.execute("UPDATE user_reads SET readn1 = %s WHERE readn_page = %s;", (0, str(chat_page)))
                        conn.commit()



                    return render(request, "chat_pg.html", {"chat_page": chat_page, "cr_user_nm": cr_user_nm, "chat_user1": chat_user1, "chat_user2": chat_user2, "chat_text": chat_text, "msg_time": msg_time, "msg_timee": msg_timee, "texts_len": range(texts_len), "texts_len2": texts_len, "all_chats_num": all_chats_num, "user1_readn1": user1_readn1[0], "user2_readn2": user2_readn2[0], "user1readn": user1readn[0], "user2readn": user2readn[0]})

                else:
                    cursor.execute("SELECT user_chat_nm FROM user_chats WHERE user1 = %s;", (f"{gm_user}",))
                    chat_us1_nm = cursor.fetchall()
                    cursor.execute("SELECT user_chat_nm FROM user_chats WHERE user2 = %s;", (f"{gm_user}",))
                    chat_us2_nm = cursor.fetchall()

                    all_chats_num = recieve_all_nm(chat_us1_nm, chat_us2_nm)

                    return render(request, "chat_pg.html", {"chat_page": chat_page, "cr_user_nm": cr_user_nm, "all_chats_num": all_chats_num})      

            else:
                cursor.execute("SELECT user1 FROM user_chats WHERE user_chat_nm = %s;", (chat_page,))
                chat_user1 = cursor.fetchone()

                if chat_user1 != None:
                    cursor.execute("SELECT user1 FROM user_chats WHERE user_chat_nm = %s;", (chat_page,))
                    chat_userrrr1 = cursor.fetchall()
                    cursor.execute("SELECT user2 FROM user_chats WHERE user_chat_nm = %s;", (chat_page,))
                    chat_userrrr2 = cursor.fetchall()
                    cursor.execute("SELECT user_text FROM user_chats WHERE user_chat_nm = %s;", (chat_page,))
                    chat_textttt = cursor.fetchall()
                    cursor.execute("SELECT msg_time FROM user_chats WHERE user_chat_nm = %s;", (chat_page,))
                    msg_timeeee = cursor.fetchall()
                    cursor.execute("SELECT msg_numb FROM user_chats WHERE user_chat_nm = %s;", (chat_page,))
                    msg_queue = cursor.fetchall()

                    sorted_indices = sorted(range(len(msg_queue)), key=lambda x: msg_queue[x])

                    # Переупорядочиваем списки b и c согласно отсортированным индексам списка a
                    chat_user1 = [chat_userrrr1[i] for i in sorted_indices]
                    chat_user2 = [chat_userrrr2[i] for i in sorted_indices]
                    chat_text = [chat_textttt[i] for i in sorted_indices]
                    msg_time = [msg_timeeee[i] for i in sorted_indices]
                    msg_timee = new_day(msg_time)

                    print(msg_timee)

                    texts_len = len(chat_text)

                    if str(chat_user1[0][0]) == str(request.user) or str(chat_user2[0][0]) == str(request.user):
                        print("ok")
                        cursor.execute("SELECT user_chat_nm FROM user_chats WHERE user1 = %s;", (f"{gm_user}",))
                        chat_us1_nm = cursor.fetchall()
                        cursor.execute("SELECT user_chat_nm FROM user_chats WHERE user2 = %s;", (f"{gm_user}",))
                        chat_us2_nm = cursor.fetchall()

                        all_chats_num = recieve_all_nm(chat_us1_nm, chat_us2_nm)

                        cursor.execute("SELECT user1 FROM user_reads WHERE readn_page = %s;", (str(chat_page),))
                        user1_readn1 = cursor.fetchone()
                        cursor.execute("SELECT user2 FROM user_reads WHERE readn_page = %s;", (str(chat_page),))
                        user2_readn2 = cursor.fetchone()

                        cursor.execute("SELECT readn1 FROM user_reads WHERE readn_page = %s;", (str(chat_page),))
                        user1readn = cursor.fetchone()
                        cursor.execute("SELECT readn2 FROM user_reads WHERE readn_page = %s;", (str(chat_page),))
                        user2readn = cursor.fetchone()

                        if str(request.user) == str(user1_readn1[0]):
                            print(chat_page)
                            cursor.execute("UPDATE user_reads SET readn2 = %s WHERE readn_page = %s;", (0, str(chat_page)))
                            conn.commit()

                        elif str(request.user) == str(user2_readn2[0]):
                            print(chat_page)
                            cursor.execute("UPDATE user_reads SET readn1 = %s WHERE readn_page = %s;", (0, str(chat_page)))
                            conn.commit()

                        return render(request, "chat_pg.html", {"chat_page": chat_page, "cr_user_nm": cr_user_nm, "chat_user1": chat_user1, "chat_user2": chat_user2, "chat_text": chat_text, "msg_time": msg_time, "msg_timee": msg_timee, "texts_len": range(texts_len), "texts_len2": texts_len, "all_chats_num": all_chats_num, "user1_readn1": user1_readn1[0], "user2_readn2": user2_readn2[0], "user1readn": user1readn[0], "user2readn": user2readn[0]})

                    else:
                        return redirect("main_chat_user")   

                else:
                    return redirect("main_chat_user") 

        else:
            return redirect("reg_in")  

    else:
        return redirect("reg_in") 


def delete_the_post(request):
    del_pg_nm = request.POST.get('del_pg_nm')
    print(del_pg_nm)
    cursor.execute("DELETE FROM posts WHERE page_num = %s;", (del_pg_nm,))
    conn.commit()
    return redirect("get_post_el")


def gener_products(request):
    gm_user = request.user
    cursor.execute("SELECT user_status FROM users WHERE user_gmail = %s;", (f"{gm_user}",))
    value = cursor.fetchone()
    if value != None:
        if value[0] == "active":
            search_text = request.POST.get('search_text')
            if search_text == None:
                search_text = ""


            cursor.execute("SELECT inp1 FROM posts")
            post_name = cursor.fetchall()
            cursor.execute("SELECT inp2 FROM posts")
            post_description = cursor.fetchall()
            cursor.execute("SELECT inp3 FROM posts")
            post_price = cursor.fetchall()
            cursor.execute("SELECT inp4 FROM posts")
            post_city = cursor.fetchall()
            cursor.execute("SELECT post_date FROM posts")
            post_date = cursor.fetchall()
            cursor.execute("SELECT img1 FROM posts")
            post_img = cursor.fetchall()
            cursor.execute("SELECT categ_num FROM posts")
            post_categorie = cursor.fetchall()
            cursor.execute("SELECT page_num FROM posts")
            post_page = cursor.fetchall()

            post_withUser_text = return_exist_posts(post_name, post_description, search_text)
            print(post_withUser_text)

            return render(request, "general_shop.html", {"post_name": post_name, "post_price": post_price, "post_city": post_city, "post_date": post_date, "post_img": post_img, "post_categorie": post_categorie, "post_page": post_page, "search_text": search_text, "post_withUser_text": post_withUser_text})

        else:
            return redirect("reg_in")  

    else:
        return redirect("reg_in") 


def is_gmail(email):
    pattern = r"[a-zA-Zа-яА-Я0-9._%+-]+@[a-zA-Zа-яА-Я0-9._%+-]+.[a-zA-Zа-яА-Я0-9._%+-]"  # Шаблон адреса Gmail
    match = re.match(pattern, email)
    return bool(match)

def check_password(text):
    if len(text) >= 8:
        return True
 

def send_to_email(rec_email, pwd_text):
    msg = MIMEText(f"Пароль: {pwd_text}", 'plain')  # Set content type
    msg['Subject'] = "Подтвердите свою электронную почту!"
    msg['From'] = "tshopproduction@gmail.com"
    msg['To'] = rec_email

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp_server:
        smtp_server.login("tshopproduction@gmail.com", "vrjfuvqsxlensxqa")
        smtp_server.sendmail("tshopproduction@gmail.com", rec_email, msg.as_string())


def recieve_all_nm(list1, list2):
    numsch = []

    for lst1 in list1:
        numsch.append(lst1[0])

    for lst2 in list2:
        numsch.append(lst2[0])
 

    nm_ch = set(numsch)
    return list(nm_ch)


def chang_time(time_str):
    date = datetime.strptime(time_str, '%Y-%m-%d')
    today = datetime.now()
    
    if date.year == today.year:
        str_t = date.strftime('%d %B')  # Например, '19 мая'
    else:
        str_t = date.strftime('%d.%m.%y')  # Например, '19.05.24'
        
    return str_t


def new_day(time):
    new_time = []

    first_tm = time[0][0]
    split_frst_tm = first_tm.split(" ")[0]
    new_time.append((f'{chang_time(split_frst_tm)}',))

    for i in range(len(time)):
        spl1 = time[i][0]
        try:
            spl2 = time[i+1][0]
        except:
            new_time.append((f'{spl1}',))
            break

        split1 = spl1.split(" ")[0]
        day_split1 = split1.split("-")[2]
        month_split1 = split1.split("-")[1]
        year_split1 = split1.split("-")[0]

        split2 = spl2.split(" ")[0]
        day_split2 = split2.split("-")[2]
        month_split2 = split2.split("-")[1]
        year_split2 = split2.split("-")[0]

        if str(day_split1) == str(day_split2) and str(month_split1) == str(month_split2) and str(year_split1) == str(year_split2):
            new_time.append((f'{time[i][0]}',))

        else:
            new_time.append((f'{chang_time(split2)}',))

    return new_time        


def return_exist_posts(title, description, user_text):
    exist_post = []

    for i in range(len(title)):
        if str(user_text).lower() in str(title[i][0]).lower() or str(user_text).lower() in str(description[i][0]).lower():
            exist_post.append(i)

    return exist_post