# 1-misol
str_len = lambda s: len(s)

print(str_len("salom"))
print(str_len("python"))

# 2-misol
check_number = lambda x: "Musbat" if x > 0 else ("Manfiy" if x < 0 else "0")

print(check_number(5))
print(check_number(-3))
print(check_number(0))

# 3-misol
triangle_area = lambda a, h: 0.5 * a * h

print(triangle_area(10, 6))

# 4-misol
is_even = lambda x: x % 2 == 0

print(is_even(4))
print(is_even(7))

# 5-misol
greater_than_10 = lambda x: x > 10

print(greater_than_10(15))
print(greater_than_10(8))
