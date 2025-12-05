def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def celsius_to_kelvin(c):
    return c + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def fahrenheit_to_kelvin(f):
    return celsius_to_kelvin(fahrenheit_to_celsius(f))

def kelvin_to_fahrenheit(k):
    return celsius_to_fahrenheit(kelvin_to_celsius(k))


print("Temperature Converter")
print("1. Celsius → Fahrenheit")
print("2. Fahrenheit → Celsius")
print("3. Celsius → Kelvin")
print("4. Kelvin → Celsius")
print("5. Fahrenheit → Kelvin")
print("6. Kelvin → Fahrenheit")

choice = int(input("Choose an option (1–6): "))
temp = float(input("Enter temperature: "))

if choice == 1:
    print("Result:", celsius_to_fahrenheit(temp), "°F")
elif choice == 2:
    print("Result:", fahrenheit_to_celsius(temp), "°C")
elif choice == 3:
    print("Result:", celsius_to_kelvin(temp), "K")
elif choice == 4:
    print("Result:", kelvin_to_celsius(temp), "°C")
elif choice == 5:
    print("Result:", fahrenheit_to_kelvin(temp), "K")
elif choice == 6:
    print("Result:", kelvin_to_fahrenheit(temp), "°F")
else:
    print("Invalid option!")
