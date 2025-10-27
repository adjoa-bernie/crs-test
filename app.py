even_squares = [num * num  for num in range(6) if num % 2 == 0]
print(even_squares)

print(", ".join( str(num) for num in even_squares))