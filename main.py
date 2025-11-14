
def run_bakery_chatbot() 
    print('Hello Welcome to the chatbot bakery!')
    print('I can help you with your order!')
    print('Please enter your name.')
  
  # get customer name
name = input("Please enter your name.")
print("Welcome {name}!")

 #place customer order
print('Here is our menu. Please select what you would like today.') 


menu = {"pie": 15.00, "muffins": 3.00, "cookie": 1.50}
  
for item, price in menu.items():
   print(f"- {item.capitalize()}: ${price:.2f}")

   while True:
        user_choice = input("You: What would you like to order? (Type item name or 'done' to finish)\nBot: ").strip().lower()
        
        if user_choice == 'done':
          
            break
        elif user_choice in menu:
            try:
                quantity = int(input(f"You: How many {user_choice}s would you like?\nBot: ").strip())
                if quantity > 0:
                    
                    order[user_choice] = order.get(user_choice, 0) + quantity
                    print(f" Added {quantity} {user_choice}(s) to your order.")
                else:
                    print(" Quantity must be at least 1.")
            except ValueError:
                print("Invalid input. Please enter a number.")

                if order:
        total = sum(menu[item] * quantity for item, quantity in order.items())
        print(f" Thank you for your order, {name}!")
        print(" Order Summary:")
        for item, quantity in order.items():
            print(f"- {quantity} {item}(s)")
        print(f" Total: ${total:.2f}")
        print(" Your order will be ready for pickup in 20 minutes.")
   else:
         print("No items ordered. Goodbye!") 