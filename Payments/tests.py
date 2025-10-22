import datetime

# Дата в формате 'YYYY-MM-DD'
date_string = '2021-06-12'

# Преобразуем строку в объект даты
date_object = datetime.datetime.strptime(date_string, '%Y-%m-%d').date()

# Форматируем дату в виде 'DD.MM.YY'
formatted_date = date_object.strftime('%d.%m.%y')

print(formatted_date)