import time 
print("<Space> require after sentence for better result.\n" )
def trend():
    text = str(input("Enter a text: "))
    for i in range(len(text)):
        i + 1
        time.sleep(0.1)
        print(text[0:i], i)
trend()