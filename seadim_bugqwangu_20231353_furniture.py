pricePine = 100 
priceOak = 250
priceMahogany = 350 
totalCost = 0

typeWood = int(input("""Please input the type of wood you would like: 
1)Pine
2) Oak 
3)Mahogany """))

if typeWood == 1:
    totalCost = pricePine 
elif typeWood == 2:
    totalCost = priceOak 
elif typeWood == 3:
    totalCost = priceMahogany
else: 
    totalCost = 0
    print("Enter a valid number")
print("Your total cost is R",totalCost)
    