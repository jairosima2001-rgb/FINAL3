n = int(input("¿Cuántos términos deseas ver? "))

a, b = 0, 1
print(a)  
if n > 1:
    print(b) 

for i in range(2, n):
    c = a + b
    print(c)
    a, b = b, c
