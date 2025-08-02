import random
import string
length=int(input("enter the desired password length:"))
characters=string.ascii_letters + string.digits + string.punctuation
password= ''.join(random.choice(characters)for _ in range(length))
print("your generated password is:",password)
