def check_weather(temperature):
    if temperature > 30:
        return "It's very hot."
    elif temperature >= 20:
        return "It's warm and pleasant."
    elif temperature >= 10:
        return "It's cool."
    else:
        return "It's cold."


def main():
    try:
        temp = float(input("Enter the temperature in Celsius: "))
        print(check_weather(temp))
    except ValueError:
        print("Please enter a valid number.")


if __name__ == "__main__":
    main()
