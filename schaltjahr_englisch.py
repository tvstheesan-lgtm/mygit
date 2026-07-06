while True:
    print("Please enter a year.")
    print("End the program with 'end'.")

    year_str = input("Year> ")

    if year_str.lower() == 'end':
        break

    try:
        # this line may cause an error
        year = int(year_str)
    except:
        print("Sorry, but your input >" + year_str + "< is not understandable.")
        continue

    # apply the three rules
    is_leap_year = (year % 4 == 0) and (not(year % 100 == 0) or (year % 400 == 0))

    # output result
    if is_leap_year == True:
        print("The entered year is a leap year.")
    else:
        print("The entered year is NOT a leap year.")
