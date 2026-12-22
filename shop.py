import sys  # Program ko beech mein band karne ke liye

# 1. Dukaan ka fixed menu (dictionary: item ka naam -> price)
menu = {
    "pen": 10,
    "pencil": 5,
    "notebook": 50,
    "file": 30,
    "marker": 25
}

# Valid coupon codes ki list (sab lowercase taaki user ke input se match ho sake)
coupen_code = ["student10", "hostel10", "new10"]

print("--- College Stationery Shop ---")
print(menu)

# Khali dictionary jisme customer ke kharide hue items aur unki total quantity save hogi
cart = {}


# Final receipt print karne ka alag function
def bill(total_qty, cart, amount, discount, final_bill):
    print("\n--- FINAL RECEIPT ---")

    max_item = ""  # Sabse zyada kharide gaye item ka naam rakhne ke liye khali string
    max_qty = 0    # Sabse badi quantity compare karne ke liye 0 se start

    # Cart ke har item par ek-ek karke loop chalega
    for item in cart:
        item_qty = cart[item]          # Is item ki total quantity cart se nikali
        price = menu[item] * item_qty  # Menu se 1 piece ka rate lekar quantity se multiply kiya
        print(f"{item} x {item_qty} = ₹{price}")

        # Check karo ki kya ye item ab tak ke sabse bade item se zyada hai
        if item_qty > max_qty:
            max_qty = item_qty
            max_item = item

    print("---------------------")
    print(f"Total Pieces: {total_qty}")
    print(f"Subtotal: ₹{amount}")
    print(f"Discount: ₹{discount}")
    print(f"Final Bill: ₹{final_bill}")
    print(f"Sabse zyada kharida gaya item: {max_item} ({max_qty})")


amount = 0     # Total bill (discount se pehle) jodte jaane ke liye
total_qty = 0  # Total pieces jodte jaane ke liye

# 2. Customer se order lene ka infinite loop (jab tak 'done' na likhe)
while True:
    # .strip() extra space hatata hai, .lower() sab small letters mein kar deta hai
    item = input("Item ka naam (ya 'done'): ").strip().lower()

    if item == "done":
        break  # Loop yahin khatam

    if item not in menu:
        print(f"Sorry: '{item}' is not in menu list")
        continue  # Galat item par neeche ka code chhod kar wapas upar jao

    qty = input("Quantity: ").strip()

    # Try-except: agar user number ki jagah text (jaise 'abc') daale toh program crash na ho
    try:
        qty = int(qty)
        if qty <= 0:
            print("Enter valid positive number")
            continue
    except ValueError:
        print("Enter valid number")
        continue

    # Agar item pehli baar aaya hai toh 0 se shuru karo, phir quantity jodo (purana data nahi mitega)
    if item not in cart:
        cart[item] = 0
    cart[item] += qty

    # Update subtotal aur total pieces  
    price = menu[item]
    total_qty += qty
    amount += price * qty


# 3. Agar bina kuch kharide seedha 'done' likh diya toh program yahin band ho jayega
if len(cart) == 0:
    print("Koi item nahi kharida gaya.")
    sys.exit(0)


# 4. Coupon check aur discount calculation
code = input("Coupon code hai kya? (nahi hai toh Enter dabao): ").strip().lower()

if code == "":
    discount = 0
    final_bill = amount

elif code in coupen_code:
    print("Coupon applied! 10% off.")
    discount = (amount * 10) / 100
    final_bill = amount - discount

else:
    print("Invalid Coupon: bina discount ke bill ban raha hai.")
    discount = 0
    final_bill = amount


# 5. Sab calculate hone ke baad receipt function ko 1 baar call kiya
bill(total_qty, cart, amount, discount, final_bill)
