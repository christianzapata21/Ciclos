import random  

x = 0
y = 0

for i in range(1, 101):
    
    direccion = random.randint(1, 4)
    
    if direccion == 1:
        y = y + 1 
    elif direccion == 2:
        y = y - 1  
    elif direccion == 3:
        x = x + 1  
    elif direccion == 4:
        x = x - 1  

print("Después de 100 tropiezos, el borracho terminó en la ubicación:")
print("x =", x, ", y =", y)