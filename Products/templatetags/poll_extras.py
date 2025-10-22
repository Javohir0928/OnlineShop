from django import template
import psycopg2
import pytz
from datetime import datetime

conn = psycopg2.connect(
    database="db_pg1",
    user="postgres",
    password="914314489",
    host="localhost",
    port="5432"
)



cursor = conn.cursor()

register = template.Library()

@register.filter
def return_item(l, i):
    try:
        return l[i]
    except IndexError:
        return None

@register.filter
def return_name(l):
    try:
        divide_gm = str(l)
        user_name = divide_gm.split("@")
        return user_name[0]
    except:
        return l


@register.filter
def return_str_text(str_text):
    try:
        return str(str_text)
    except:
        return str_text

@register.filter
def return_increase(int_num):
    try:
        return int_num + 1
    except:
        return int_num


@register.filter
def return_data_us1(chat_pg):
    cursor.execute("SELECT user1 FROM user_chats WHERE user_chat_nm = %s;", (int(chat_pg),))
    value_usss1 = cursor.fetchall()

    cursor.execute("SELECT msg_numb FROM user_chats WHERE user_chat_nm = %s;", (int(chat_pg),))
    msg_queue = cursor.fetchall()

    sorted_indices = sorted(range(len(msg_queue)), key=lambda x: msg_queue[x])
    value_us1 = [value_usss1[i] for i in sorted_indices]

    return value_us1[len(value_us1)-1][0]

@register.filter
def return_data_us2(chat_pg):
    cursor.execute("SELECT user2 FROM user_chats WHERE user_chat_nm = %s;", (int(chat_pg),))
    value_usss2 = cursor.fetchall()

    cursor.execute("SELECT msg_numb FROM user_chats WHERE user_chat_nm = %s;", (int(chat_pg),))
    msg_queue = cursor.fetchall()

    sorted_indices = sorted(range(len(msg_queue)), key=lambda x: msg_queue[x])
    value_us2 = [value_usss2[i] for i in sorted_indices]

    return value_us2[len(value_us2)-1][0]

@register.filter
def return_data_txt(chat_pg):
    cursor.execute("SELECT user_text FROM user_chats WHERE user_chat_nm = %s;", (int(chat_pg),))
    value_txttt = cursor.fetchall()

    cursor.execute("SELECT msg_numb FROM user_chats WHERE user_chat_nm = %s;", (int(chat_pg),))
    msg_queue = cursor.fetchall()

    sorted_indices = sorted(range(len(msg_queue)), key=lambda x: msg_queue[x])
    value_txt = [value_txttt[i] for i in sorted_indices]

    return value_txt[len(value_txt)-1][0]

@register.filter
def return_time_txt(chat_pg):
    cursor.execute("SELECT msg_time FROM user_chats WHERE user_chat_nm = %s;", (int(chat_pg),))
    value_timeee = cursor.fetchall()

    cursor.execute("SELECT msg_numb FROM user_chats WHERE user_chat_nm = %s;", (int(chat_pg),))
    time_queue = cursor.fetchall()

    sorted_indices = sorted(range(len(time_queue)), key=lambda x: time_queue[x])
    value_txt = [value_timeee[i] for i in sorted_indices]

    both_part_of_date = value_txt[len(value_txt)-1][0]

    years_month_days, hours_minutes = both_part_of_date.split(" ")
    years, months, days = years_month_days.split("-")

    moscow_timezone = pytz.timezone('Europe/Moscow')
    current_time = datetime.now(moscow_timezone)
    real_msc = current_time.strftime('%Y-%m-%d %H:%M')
    msc_years_month_days, msc_hours_minutes = real_msc.split(" ")
    msc_years, msc_months, msc_days = msc_years_month_days.split("-")

    if str(years_month_days) == str(msc_years_month_days):
        return hours_minutes

    else:
        if years == msc_years and months == msc_months:
            print(int(days) - int(msc_days))
            if int(msc_days) - int(days) == 1:
                return "Вчера"

            elif int(msc_days) - int(days) < 7:
                date_object = datetime.strptime(years_month_days, '%Y-%m-%d').date()
                day_of_week = date_object.strftime('%A')

                return day_of_week
            
            else:
                date_object = datetime.strptime(years_month_days, '%Y-%m-%d').date()
                formatted_date = date_object.strftime('%B, %d')

                return formatted_date
            
        elif years == msc_years and months != msc_months:
            date_object = datetime.strptime(years_month_days, '%Y-%m-%d').date()
            formatted_date = date_object.strftime('%B, %d')

            return formatted_date
        
        else:
            date_object = datetime.strptime(years_month_days, '%Y-%m-%d').date()
            formatted_date = date_object.strftime('%d.%m.%y')

            return formatted_date

@register.filter
def return_frst_prt(frst_prt):
    ms_time = str(frst_prt)
    ms_msc_time = ms_time.split(' ')

    return ms_msc_time[0]

@register.filter
def return_scnd_prt(scnd_prt):
    ms_time = str(scnd_prt)
    ms_msc_time = ms_time.split(' ')

    try:
        return ms_msc_time[1]
    except:
        return ms_msc_time[0]

@register.filter
def check_time(time):
    if ":" in time:
        return False

    else: 
        return True


@register.filter
def return_compare(a, b):
    if str(a) == str(b):
        return True

    else:
        return False     


@register.filter
def return_compare_nums(a, b):
    if int(a) > int(b):
        return True

    else:
        return False   

@register.filter
def return_decr_nums(b, c):
    return int(b) - int(c)


@register.filter
def return_new_msg(link, user):
    cursor.execute("SELECT user1 FROM user_reads WHERE readn_page = %s;", (str(link),))
    user_val1 = cursor.fetchone()

    cursor.execute("SELECT user2 FROM user_reads WHERE readn_page = %s;", (str(link),))
    user_val2 = cursor.fetchone()

    print(user_val1, user_val2)

    if str(user) == str(user_val1[0]):
        cursor.execute("SELECT readn2 FROM user_reads WHERE readn_page = %s;", (str(link),))
        readn_val2 = cursor.fetchone()

        if str(readn_val2[0]) != "0":
            if int(readn_val2[0]) > 99:
                return "+99"
            
            else:
                return readn_val2[0]

        else:
            return None

    elif str(user) == str(user_val2[0]):
        cursor.execute("SELECT readn1 FROM user_reads WHERE readn_page = %s;", (str(link),))
        readn_val1 = cursor.fetchone()

        if str(readn_val1[0]) != "0":
            if int(readn_val1[0]) > 99:
                return "+99"
            
            else:
                return readn_val1[0]
                
        else:
            return None

@register.filter
def chang_dol(bill):
    real_bil = float(bill) * 100
    return real_bil


@register.filter
def check_exist_chat(user1, user2):
    cursor.execute("SELECT user_chat_nm FROM user_chats WHERE user2 = %s AND user1 = %s;", (f"{user1}", f"{user2}"))
    username1 = cursor.fetchone()

    cursor.execute("SELECT user_chat_nm FROM user_chats WHERE user1 = %s AND user2 = %s;", (f"{user1}", f"{user2}"))
    username2 = cursor.fetchone()
    

    if username1 != None or username2 != None:
        return True

    else:
        return False

@register.filter
def return_userBill(user):
    cursor.execute("SELECT bill FROM users WHERE user_gmail = %s;", (f"{user}",))
    user_bill = cursor.fetchone()

    return user_bill[0]



@register.filter
def return_compare_bills(a, b):
    print(a, b)
    if int(a) >= int(b[0]):
        return True

    else:
        return False


@register.filter
def bill_method(text):
    if text == "repl":
        return True

    else:
        return False


@register.filter
def bill_status(text):
    if text == "repl":
        return True

    else:
        return False    


@register.filter
def check_status(text):
    if str(text) == "unkown":
        return True

    else:
        return False

@register.filter
def chech_request(text):
    if str(text) == "request":
        return True

    else:
        return False

@register.filter
def check_sent(text):
    if str(text) == "sent":
        return True

    else:
        return False

@register.filter
def method_check(text):
    if str(text) == "sent":
        return True

    else:
        return False


@register.filter
def differTime_calculate(post_time):
    ordinary_year = ["0", "31", "28", "31", "30", "31", "30", "31", "31", "30", "31", "30", "31"]
    high_year = ["0", "31", "29", "31", "30", "31", "30", "31", "31", "30", "31", "30", "31"]


    moscow_timezone = pytz.timezone('Europe/Moscow')
    current_time = datetime.now(moscow_timezone)
    real_msc = current_time.strftime('%Y-%m-%d %H:%M')



    current_ymd, current_hm = real_msc.split(" ")
    post_ymd, post_hm = post_time.split(" ")

    current_year, current_month, current_day = current_ymd.split("-")
    post_year, post_month, post_day = post_ymd.split("-")
    current_hours, current_minutes = current_hm.split(":")
    post_hours, post_minutes = post_hm.split(":")

    if int(post_year) % 4 == 0:
        all_post_min = 0
        all_post_days = 0
        for i_m in range(1, int(post_month)): 
            all_post_days += int(high_year[i_m])

        all_post_days += int(post_day)
        all_post_min += all_post_days * 24 * 60 + int(post_hours) * 60 + int(post_minutes)


        all_current_min = 0
        all_current_days = 0
        if int(post_year) == int(current_year):
            for j_m in range(1, int(current_month)):
                all_current_days += int(high_year[j_m])

            all_current_days += int(current_day)
            all_current_min += all_current_days * 24 * 60 + int(current_hours) * 60 + int(current_minutes)

        else:
            for i_y in range(int(post_year), int(current_year)):
                if i_y % 4 == 0:
                    all_current_days += 366

                else:   
                    all_current_days += 365

            for k_m in range(1, int(current_month)):
                if int(current_year) % 4 == 0:
                    all_current_days += int(high_year[k_m])

                else:
                    all_current_days += int(ordinary_year[k_m])

            all_current_days += int(current_day)
            all_current_min += all_current_days * 24 * 60 + int(current_hours) * 60 + int(current_minutes)

        time_differ = all_current_min - all_post_min

        if time_differ < 60:
            if time_differ == 1:
                return f"минуту назад"

            elif time_differ < 5:
                return f"{time_differ} минуты назад"

            else:
                return f"{time_differ} минут назад"

        elif time_differ // 60 < 24:
            if time_differ // 60 == 1:
                return f"час назад"

            elif time_differ // 60 < 5:
                return f"{time_differ // 60} часа назад"

            else:
                return f"{time_differ // 60} часов назад"

        elif time_differ // (60 * 24) < 30:
            if time_differ // (60 * 24) == 1:
                return f"День назад"

            elif time_differ // (60 * 24) < 5:
                return f"{time_differ // (60 * 24)} дня назад"

            else:
                return f"{time_differ // (60 * 24)} дней назад"


        elif time_differ // (60 * 24 * 30) < 12:
            if time_differ // (60 * 24 * 30) == 1:
                return f"Месяц назад"

            elif time_differ // (60 * 24 * 30) < 5:
                return f"{time_differ // (60 * 24 * 30)} месяца назад"

            else:
                return f"{time_differ // (60 * 24 * 30)} месяцев назад"

        else:
            if time_differ // (60 * 24 * 30 * 12) == 1:
                return f"Год назад"

            elif time_differ // (60 * 24 * 30 * 12) < 5:
                return f"{time_differ // (60 * 24 * 30 * 12)} года назад"

            else:
                return f"{time_differ // (60 * 24 * 30 * 12)} лет назад"


    else:
        all_post_min = 0
        all_post_days = 0
        for i_m in range(1, int(post_month)): 
            all_post_days += int(ordinary_year[i_m])

        all_post_days += int(post_day)
        all_post_min += all_post_days * 24 * 60 + int(post_hours) * 60 + int(post_minutes)
        

        all_current_min = 0
        all_current_days = 0
        if int(post_year) == int(current_year):
            for j_m in range(1, int(current_month)):
                all_current_days += int(ordinary_year[j_m])

            all_current_days += int(current_day)
            all_current_min += all_current_days * 24 * 60 + int(current_hours) * 60 + int(current_minutes)

        else:
            for i_y in range(int(post_year), int(current_year)):
                if i_y % 4 == 0:
                    all_current_days += 366

                else:   
                    all_current_days += 365

            for k_m in range(1, int(current_month)):
                if int(current_year) % 4 == 0:
                    all_current_days += int(high_year[k_m])

                else:
                    all_current_days += int(ordinary_year[k_m])

            all_current_days += int(current_day)
            all_current_min += all_current_days * 24 * 60 + int(current_hours) * 60 + int(current_minutes)


        time_differ = all_current_min - all_post_min        

        if time_differ < 60:
            if time_differ == 1:
                return f"минуту назад"

            elif time_differ < 5:
                return f"{time_differ} минуты назад"

            else:
                return f"{time_differ} минут назад"

        elif time_differ // 60 < 24:
            if time_differ // 60 == 1:
                return f"час назад"

            elif time_differ // 60 < 5:
                return f"{time_differ // 60} часа назад"

            else:
                return f"{time_differ // 60} часов назад"

        elif time_differ // (60 * 24) < 30:
            if time_differ // (60 * 24) == 1:
                return f"День назад"

            elif time_differ // (60 * 24) < 5:
                return f"{time_differ // (60 * 24)} дня назад"

            else:
                return f"{time_differ // (60 * 24)} дней назад"

        elif time_differ // (60 * 24 * 30) < 12:
            if time_differ // (60 * 24 * 30) == 1:
                return f"Месяц назад"

            elif time_differ // (60 * 24 * 30) < 5:
                return f"{time_differ // (60 * 24 * 30)} месяца назад"

            else:
                return f"{time_differ // (60 * 24 * 30)} месяцев назад"

        else:
            if time_differ // (60 * 24 * 30 * 12) == 1:
                return f"Год назад"

            elif time_differ // (60 * 24 * 30 * 12) < 5:
                return f"{time_differ // (60 * 24 * 30 * 12)} года назад"

            else:
                return f"{time_differ // (60 * 24 * 30 * 12)} лет назад"


@register.filter
def return_bill_quantity(user):
    cursor.execute("SELECT bill FROM users WHERE user_gmail = %s;", (f"{user}",))
    value = cursor.fetchone()

    return value[0]
