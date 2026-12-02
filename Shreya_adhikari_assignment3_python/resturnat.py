
# Q1: Restaurant Bill Splitter
# Calculate the restaurant bill and split it among three friends.

# Step 1: Store item prices and quantities

momo_price = 180
momo_quantity = 2

thakali_price = 450
thakali_quantity = 1

lassi_price = 120
lassi_quantity = 3

# Step 2: Calculate subtotal

subtotal = (
    momo_price * momo_quantity
    + thakali_price * thakali_quantity
    + lassi_price * lassi_quantity
)

# Step 3: Calculate service charge and VAT

service_charge = subtotal * 10 / 100

vat = (subtotal + service_charge) * 13 / 100

# Step 4: Calculate grand total

grand_total = subtotal + service_charge + vat

# Step 5: Split the bill among three friends

number_of_friends = 3

each_friend_pays = grand_total / number_of_friends

# Step 6: Calculate Rs 500 notes and remaining amount

note_value = 500

notes_needed = int(grand_total // note_value)

remaining_amount = grand_total % note_value

# Step 7: Display the results

print(f"Subtotal       : Rs {subtotal}")
print(f"Service (10%)  : Rs {service_charge}")
print(f"VAT (13%)      : Rs {vat}")
print(f"Grand total    : Rs {grand_total:.2f}")
print(f"Each friend    : Rs {each_friend_pays:.2f}")

print(
    f"Rs 500 notes needed: {notes_needed} "
    f"| remaining Rs {remaining_amount:.2f}"
)

# Step 8: Display data types

print(type(subtotal))
print(type(grand_total))