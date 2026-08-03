cart=[]
total=0

print("===== Welcome to Shopping Cart. =====")
while True:
    print("\n1.Add Product")
    print("2.View Cart")
    print("3.Exit")

    choice=input("Enter Your Choice :")

    if choice=="1":
        product=input("Enter product name :")
        price=float(input("Enter product price :"))
        cart.append([product,price])
        print(product,"added successfully!")

    elif choice=="2":
        print("\n===== Your Cart =====")
        if len(cart)==0:
            print("Cart is empty.")
        else:
            for item in cart:
                print(item[0],"-",item[1])    
                total=total+item[1]
            print("-----------------------")    
            print("Total Bill =",total)
    elif choice=="3":
        print("Thankyou for Shopping!")        
        break
    else:
        print("Invalid Choice...")
