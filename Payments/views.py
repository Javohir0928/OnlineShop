import stripe
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
from django.shortcuts import redirect
from django.http import HttpResponse, HttpResponseRedirect
from django.contrib.auth.models import User
from django.conf import settings # new
from django.views.generic.base import TemplateView
from django.conf import settings

from datetime import datetime
import stripe
import json
import psycopg2
import pytz


conn = psycopg2.connect(
    database="db_pg1",
    user="postgres",
    password="914314489",
    host="localhost",
    port="5432"
)


cursor = conn.cursor()

stripe.api_key = settings.STRIPE_TEST_SECRET_KEY


def create_checkout_session(request):
	gm_user = request.user
	cursor.execute("SELECT user_status FROM users WHERE user_gmail = %s;", (f"{gm_user}",))
	value = cursor.fetchone()
	if value != None:
		if value[0] == "active":
			return render(request, "wallet_info.html", {"stripe_key": settings.STRIPE_TEST_PUBLISHABLE_KEY})

		else:
			return redirect("reg_in")  

	else:
		return redirect("reg_in")

def create_checkout(request):
	if request.method == 'POST':
		user_gm = request.user

		inp_price = request.POST.get("inp_price")

		# try:
		charge = stripe.Charge.create(
			amount=int(inp_price) * 100,
			currency='usd',
			description='Product',
			source=request.POST.get('stripeToken')
		)

		cursor.execute("SELECT bill FROM users WHERE user_gmail = %s;", (f"{user_gm}",))
		bill_quan = cursor.fetchone()

		gen_quan = int(bill_quan[0]) + int(inp_price)
		print(gen_quan)

		cursor.execute("UPDATE users SET bill = %s WHERE user_gmail = %s;", (str(int(bill_quan[0]) + int(inp_price)), f"{user_gm}"))
		conn.commit()

		moscow_timezone = pytz.timezone('Europe/Moscow')
		current_time = datetime.now(moscow_timezone)
		real_msc = current_time.strftime('%Y-%m-%d %H:%M')
		msc_wtext = datetime.strptime(real_msc.split(' ')[0], '%Y-%m-%d')
		str_t = msc_wtext.strftime('%d %B')

		cursor.execute("INSERT INTO bill_inform (money_quant, method_bill, sen_user, rec_user, bill_date, bill_ststus, page) VALUES (%s, %s, %s, %s, %s, %s, %s)", (str(inp_price), "repl", str(user_gm), "nobody", str_t, "unkown", 0))
		conn.commit()

		return redirect("buy_the_post2")

		# except:
		# 	return redirect("get_post_el")


def buy_pg2(request):
	gm_user = request.user
	cursor.execute("SELECT user_status FROM users WHERE user_gmail = %s;", (f"{gm_user}",))
	value = cursor.fetchone()
	if value != None:
		if value[0] == "active":
			cursor.execute("SELECT money_quant FROM bill_inform WHERE sen_user = %s OR rec_user = %s;", (f"{gm_user}", f"{gm_user}"))
			money_quant = cursor.fetchall()
			cursor.execute("SELECT method_bill FROM bill_inform WHERE sen_user = %s OR rec_user = %s;", (f"{gm_user}", f"{gm_user}"))
			method_bill = cursor.fetchall()
			cursor.execute("SELECT rec_user FROM bill_inform WHERE sen_user = %s OR rec_user = %s;", (f"{gm_user}", f"{gm_user}"))
			rec_user = cursor.fetchall()
			cursor.execute("SELECT bill_date FROM bill_inform WHERE sen_user = %s OR rec_user = %s;", (f"{gm_user}", f"{gm_user}"))
			bill_date = cursor.fetchall()
			cursor.execute("SELECT bill_ststus FROM bill_inform WHERE sen_user = %s OR rec_user = %s;", (f"{gm_user}", f"{gm_user}"))
			bill_ststus = cursor.fetchall()	
			cursor.execute("SELECT page FROM bill_inform WHERE sen_user = %s OR rec_user = %s;", (f"{gm_user}", f"{gm_user}"))
			page = cursor.fetchall()	
			cursor.execute("SELECT bill_code FROM bill_inform WHERE sen_user = %s OR rec_user = %s;", (f"{gm_user}", f"{gm_user}"))
			bill_code = cursor.fetchall()

			return render(request, "wallet_info.html", {"money_quant": money_quant[::-1], "method_bill": method_bill[::-1], "rec_user": rec_user[::-1], "bill_date": bill_date[::-1], "bill_ststus": bill_ststus[::-1], "page": page[::-1], "bills_quantity": range(len(bill_ststus)), "bill_code": bill_code[::-1]})

		else:
			return redirect("reg_in")  

	else:
		return redirect("reg_in")


def buy_pg(request):
	gm_user = request.user
	cursor.execute("SELECT user_status FROM users WHERE user_gmail = %s;", (f"{gm_user}",))
	value = cursor.fetchone()
	if value != None:
		if value[0] == "active":
			buy_pg_nm = request.POST.get("buy_pg_nm")
			value_username1 = request.POST.get("value_username1")
			prod_price = request.POST.get("value_inp3")

			cursor.execute("SELECT money_quant FROM bill_inform WHERE sen_user = %s OR rec_user = %s;", (f"{gm_user}", f"{gm_user}"))
			money_quant0 = cursor.fetchall()

			print("hello")

			if buy_pg_nm != None:
				moscow_timezone = pytz.timezone('Europe/Moscow')
				current_time = datetime.now(moscow_timezone)
				real_msc = current_time.strftime('%Y-%m-%d %H:%M')
				msc_wtext = datetime.strptime(real_msc.split(' ')[0], '%Y-%m-%d')
				str_t = msc_wtext.strftime('%d %B')

				cursor.execute("SELECT bill FROM users WHERE user_gmail = %s;", (f"{gm_user}",))
				user_price = cursor.fetchone()

				# result_bill = int(prod_price[0])-int(user_price[0])
				result_bill = int(user_price[0]) - int(prod_price)
				print(result_bill)

				cursor.execute("UPDATE users SET bill = %s WHERE user_gmail = %s;", (f"{result_bill}", f"{gm_user}"))
				conn.commit()
				
				cursor.execute("INSERT INTO bill_inform (money_quant, method_bill, sen_user, rec_user, bill_date, bill_ststus, page, bill_code) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)", (f"{prod_price}", "purch", f"{gm_user}", f"{value_username1}", str_t, "request", int(buy_pg_nm), len(money_quant0) + 1))
				conn.commit()

				return redirect("buy_the_post2")

			return redirect("buy_the_post2")

		else:
			return redirect("reg_in")  

	else:
		return redirect("reg_in")


def new_status(request):
	gm_user = request.user

	bill_code = request.POST.get("bill_code")
	sequence, status = bill_code.split(" ")

	if status == "sent":
		cursor.execute("UPDATE bill_inform SET bill_ststus = %s WHERE bill_code = %s;", ("sent", int(sequence)))
		conn.commit()

	elif status == "cancel":
		cursor.execute("UPDATE bill_inform SET bill_ststus = %s WHERE bill_code = %s;", ("cancel", int(sequence)))
		conn.commit()

		cursor.execute("SELECT money_quant FROM bill_inform WHERE bill_code = %s;", (int(sequence),))
		price = cursor.fetchone()

		cursor.execute("SELECT bill FROM users WHERE user_gmail = %s;", (f"{gm_user}",))
		amount = cursor.fetchone()

		cursor.execute("UPDATE users SET bill = %s WHERE user_gmail = %s", (int(price[0]) + int(amount[0]), f"{gm_user}"))
		conn.commit()

	else:
		cursor.execute("UPDATE bill_inform SET bill_ststus = %s WHERE bill_code = %s;", ("unkown", int(sequence)))
		conn.commit()

		cursor.execute("SELECT money_quant FROM bill_inform WHERE bill_code = %s;", (int(sequence),))
		price = cursor.fetchone()

		cursor.execute("SELECT rec_user FROM bill_inform WHERE bill_code = %s;", (int(sequence),))
		prod_seller = cursor.fetchone()

		cursor.execute("SELECT bill FROM users WHERE user_gmail = %s;", (f"{prod_seller[0]}",))
		amount = cursor.fetchone()

		cursor.execute("UPDATE users SET bill = %s WHERE user_gmail = %s", (int(price[0]) + int(amount[0]), f"{prod_seller[0]}"))
		conn.commit()

	
	return redirect("buy_the_post2") 

