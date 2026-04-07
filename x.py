numbers = []

while True: 
    num = input("Enter a number (or 'done' to finish): ")
    if num.lower() == 'done':
        break
    else:
        if num.isdigit():
            numbers.append(int(num))
    