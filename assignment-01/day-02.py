# Question 3: Apply discounts based on price range and membership.
# Approach: Adjust the price for its range, then apply the member discount when eligible.

#num3
price = float(input("Enter the price: "))
member = input("Are you a member? (yes/no): ")
if price < 50:
    price=price
elif price>= 50 and price<=100:
    price= price*.90
elif price>100:
    price=price*.80

if member=="yes":
    price=price*.95
    print("final total : " , price)
else:
 print("final total : " , price)
 
    

    
# Question 4: Find the names that appear in both comma-separated lists.
# Approach: Split both inputs into lists, then keep names present in both.

#num4
text1 = input("Enter the first list of names: ")
text2 = input("Enter the second list of names: ")
list3=[]
list1 = []
for name in text1.split(","):
    list1.append(name)

list2 = []
for name in text2.split(","):
    list2.append(name)

for name in list1:
    if name in list2:
        list3.append(name)

print("Common names:", list3)
