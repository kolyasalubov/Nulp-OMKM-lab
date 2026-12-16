import math

user_input_x = float(input("Введіть довільне значення х: "))
user_input_a = float(input("Введіть значення параметра а: "))

if user_input_x == 3 or user_input_x == 7:
    y = ( (math.cos(user_input_x) + math.log(user_input_x))**(1/2))
    print (f"При х = {user_input_x} функція y = {y}")
elif 3 < user_input_x < 7:
    y = ((user_input_a * user_input_x + math.tan(user_input_x)) ** (1/5))
    print (f"При х = {user_input_x} функція y = {y}")
else:
    y = ((user_input_x) / (user_input_x + user_input_a))
    print(f"При х = {user_input_x} функція y = {y}")