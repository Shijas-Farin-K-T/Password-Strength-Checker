password=input("Enter your password : ")
has_lower=False
has_upper=False
has_digit=False
has_special=False
for i in password:
    if i.islower():
        has_lower=True
    elif i.isupper():
        has_upper=True
    elif i.isdigit():
        has_digit=True
    else:
        has_special=True
length=len(password)
flag_count=0
if has_lower:
    flag_count+=1
if has_upper:
    flag_count+=1
if has_digit:
    flag_count+=1
if has_special:
    flag_count+=1
if length<6 or flag_count==1:
    strength="Weak"
elif length>=8 or flag_count==4:
    strength="Strong"
else:
    strength="Medium"
print("Password strength : ",strength)
features=[]
if has_lower:features.append("lowercase")
if has_upper:features.append("uppercase")
if has_digit:features.append("digit")
if has_special:features.append("special characters")
print("Password includes : ",features)