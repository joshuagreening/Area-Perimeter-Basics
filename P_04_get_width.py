# Ask user for width and loop until they
# Enter a number that is more than zero

error = "Please enter a number that is more than \n0" \
"zero"
while True:

    try:
        width = float(input("Width:  "))
     
        if width > 0:
            break
        else:
            print(error)
    
    except ValueError:
        print(error)
        