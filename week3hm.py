print("=== Museum Admission Calculator ===")
print("Enter exhibit type: general, special, or vip")
print("Type 'done' when finished selecting exhibits\n")

while True:
    exhibit = input("Enter exhibit type: ").lower()

    if exhibit == "done":
        break
    elif exhibit == "general":
        price = 9
    elif exhibit == "special":
        price = 14
    elif exhibit == "vip":
        price = 20
    else:
        print("Invalid exhibit type. Please try again.")
        continue

    total += price
    count += 1
    print(f"Price: ${price:.2f}")
    print(f"Current total: ${total:.2f}\n")

print("\n=== Admission Summary ===")
print(f"Subtotal: ${total:.2f}")

# Group discount: if 5 or more exhibits were chosen, discount $8
if count >= 5:
    discount = 8
else:
    discount = 0

final_total = total - discount

print(f"Group Visit Discount: -${discount:.2f}")
print(f"Final Total: ${final_total:.2f}")
print("Thank you for visiting!")