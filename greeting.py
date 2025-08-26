import time 
name = input("Enter your name:")
current_time = int(time.strftime("%H"))
print(current_time)

if(current_time>=0 and current_time<12):
    print("Good morning",name)
elif(current_time >= 12 and current_time<16):
    print("Good afternoon",name)
else:
    print("Good night",name)



