# Задание 1 
##############################################
# from sympy import symbols, Rational

# x, y, z = symbols('x y z')

# expression = Rational(1, 2)*x**3 + Rational(3, 5)*y**5 - Rational(2, 9)*z**2

# result = expression.subs({x: 1, y: 1, z: 1})

# print(result)
################################################

# Задание 2

################################################
# from sympy import symbols, simplify

# X = symbols('X')

# expression = X**(5/2) * (X**(1/2) + X**(-5/2))

# simplified_expression = simplify(expression)

# print(simplified_expression)
###############################################

# Задание 3

##############################################
# from sympy import symbols, expand

# x = symbols('x ')

# expression = (x + 1)**5

# expanded_expression = expand(expression)

# print(expanded_expression)
##############################################

#Задание 4

#############################################
# from sympy import symbols, factor

# x, y = symbols('x, y')

# expression = 7*x**2 - 4*x - 3
# expression1 = 4*x*y**2 + 4*x*y + x

# factor_ecpression = factor(expression)
# factor_ecpression1 = factor(expression1)

# print(factor_ecpression)
# print(factor_ecpression1)
#############################################
#Задание 5

############################################
# from sympy import symbols, simplify, factor, expand

# x = symbols('x')
# expression = 5/(x-6)**2 + 3/(x**2 - 36) + 8/(x+6)
# common_denominator = (x-6)**2 * (x+6)

# numerator = expand(5*(x+6) + 3*(x-6) + 8*(x-6)**2)
# simplified_numerator = factor(numerator)
# simplified_expression = simplified_numerator / common_denominator

# print("Упрощённое выражение:", simplified_expression)
# print("Числитель:", simplified_numerator)
# print("Знаменатель:", common_denominator)
############################################

#Задание 6

############################################
from sympy import symbols, sin, cos, simplify, expand, trigsimp

x, y = symbols('x y')
expression = (4*x + y)**3 + 8*sin(2*x)**2 + 8*cos(2*x)**2

# Вариант 1: полное упрощение (тригонометрия + раскрытие скобок)
simplified_full = expand(expression).subs(sin(2*x)**2 + cos(2*x)**2, 1)
print("Упрощённое выражение (полное):", simplified_full)

# Вариант 2: только тригонометрическое упрощение
trig_part = trigsimp(8*sin(2*x)**2 + 8*cos(2*x)**2)
print("Только тригонометрическая часть:", trig_part)

# Вариант 3: только раскрытие куба
expanded_cube = expand((4*x + y)**3)
print("Раскрытый куб:", expanded_cube)

# Итоговый результат
final_result = expanded_cube + 8
print("Итоговый упрощённый вид:", final_result)
############################################

#Задание 7

###########################################
# import sympy as s

# x, y, z = s.symbols('x y z ')

# expression = s.pi ** (y * x) + s.exp(x ** y) - (y * (s.atan(z) - s.pi / 6)) / (s.Abs(x) + 1 / (y**2 + 1))

# example = expression.subs({ x: 3.251, y: 0.425, z: 0.374 * 10**(-4)})
# print(example.evalf(8))
###########################################