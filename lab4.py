# Задание 1
####################################################### 
# import sympy as s

# x = s.symbols('x')

# a = 1/s.tan(x) - 1/s.sin(x)
# limit_1 = s.limit(a, x, 0)
# print(f"Предел первого выражения: {limit_1}")

# b = (x**2 + 3*x - 3) / (x**2 + 2*x - 3)
# limit_2_left = s.limit(b, x, -3, dir='-')
# limit_2_right = s.limit(b, x, -3, dir='+')
# print(f"Левосторонний предел второго выражения: {limit_2_left}")
# print(f"Правосторонний предел второго выражения: {limit_2_right}")
##########################################################

# Задание 2
##########################################################
# import sympy as s

# x, y = s.symbols('x y')

# f = s.acos(x + y)

# f_x = s.diff(f, x)
# f_y = s.diff(f, y)
# print(f"Первая частная производная по x: {f_x}")
# print(f"Первая частная производная по y: {f_y}")

# f_xx = s.diff(f_x, x)
# f_yy = s.diff(f_y, y)
# f_xy = s.diff(f_x, y)
# f_yx = s.diff(f_y, x)
# print(f"Вторая частная производная по x: {f_xx}")
# print(f"Вторая частная производная по y: {f_yy}")
# print(f"Смешанная частная производная по x и y: {f_xy}")
# print(f"Смешанная частная производная по y и x: {f_yx}")

# if f_xy == f_yx:
#     print("Условие f''xy(x,y) = f''yx(x,y) выполняется.")
# else:
#     print("Условие f''xy(x,y) = f''yx(x,y) не выполняется.")
##########################################################

# Задание 3
##########################################################
# from sympy import symbols, integrate, diff, asin, sqrt, simplify

# y = symbols('y')
# integral = integrate(asin(1 - y), y)
# print("Неопределённый интеграл:", integral)

# # Проверка дифференцированием
# derivative = diff(integral, y)
# print("Производная результата:", simplify(derivative)) 
##########################################################

# Задание 4
##########################################################
# import sympy as s

# x, y = s.symbols('x y')

# f = s.sin(x**2 * y**2)
# a, b = 0, s.pi
# c, d = 0, s.E

# # Аналитическое вычисление
# integral = s.integrate(s.integrate(f, (y, c, d)), (x, a, b))
# integral_a = s.simplify(integral)
# print("Аналитический результат:", integral_a)

# # Численное вычисление
# integral_num = integral_a.evalf()
# print("Численный результат:", integral_num)
##########################################################

# Задание 5
##########################################################
# import sympy as s

# x, a = s.symbols('x a')
# n = 9

# f = (1 - s.cos(2*x)) / 2

# taylor_series = s.series(f, x, a, n).removeO()

# s.pprint(taylor_series)
##########################################################

# Задание 6
##########################################################
import sympy as s

n = s.symbols('n')
expression = (n + 1)/s.sqrt(1 + n**5)

# Символьное вычисление суммы
series_sum = s.Sum(expression, (n, 1, s.oo))

# Вывод символьного представления
print("Символьное представление суммы:")
s.pprint(series_sum)

# Численное приближение с помощью evalf()
print("\nЧисленное приближение суммы:")
numerical_result = series_sum.evalf()
print(numerical_result)
##########################################################

# Задание 7
##########################################################
# import sympy as sp

# t, s = sp.symbols('t s')

# f = (t**2 / 2) * sp.sinh(t)

# F_s = sp.laplace_transform(f, t, s)[0]

# sp.pprint(F_s)
##########################################################

# Задание 8
##########################################################
# import sympy as sp

# t, s = sp.symbols('t s')

# L_s = (s**3 - 3*s**2 + 2*s + 3) / (s**5 + 5*s**3 + 4*s)

# f_t = sp.inverse_laplace_transform(L_s, s, t)

# sp.pprint(f_t)
##########################################################