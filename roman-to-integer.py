

# I oppgaven står det at det alltid er et valid romersk tall
# Men jeg startet likevel på å returnere forskjellige feilmeldinger
# Det er fremdeles noen rare rekkefølger av romerske tall den aksepterer som ikke er på standard skrive måte
# Men de mest åpenbare feilaktige romersk tall skrivemåtene er i hvert fall gjort rede for

roman_num = "MCMXCIV"


def roman_to_integer(roman: str) -> str:
    roman = roman.upper()
    value_map = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}

    for i in roman:
        if (i not in value_map):
            return (f"! Invalid roman number !\n{i} is not a roman number")



    total = 0
    repeating = 0
    for i in range(len(roman)):
        value = value_map[roman[i]]
        value_of_one_higher_order = 0
        value_of_two_higher_order = 0

        if (i < len(roman)-1):
            next_value = value_map[roman[i+1]]
            if (value != 1000):
                value_of_one_higher_order = value_map[list(value_map)[list(value_map).index(roman[i])+1]]
                if (value != 500):
                    value_of_two_higher_order = value_map[list(value_map)[list(value_map).index(roman[i])+2]]
            
            if (next_value == value_of_one_higher_order or next_value == value_of_two_higher_order):
                value *= -1
            elif (value < next_value):
                return (f"! Invalid roman number !\n{roman[i]} can't go before {roman[i+1]}")
            
            if (value == next_value):
                repeating += 1
                if ((repeating > 2 and (str(value)[0] == '1')) or (repeating > 0 and (str(value)[0] == '5'))):
                    return (f"! Invalid roman number !\n{roman[i]} is repeated too many times")

            else:
                repeating = 0

        total += value


    return (roman + " = " + str(total))




print(roman_to_integer(roman_num))




# Dette er en mye enklere variant jeg kom på, hvis inputen uansett kun er gyldige romerske tall


def roman_to_int(roman: str) -> str:
    value_map = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0

    for i in range(len(roman)):
        value = value_map[roman[i]]
        if (i < len(roman)-1):
            if (value < value_map[roman[i+1]]):
                value *= -1

        total += value
    
    return total


print(roman_to_int(roman_num))



# Her er enda en variant jeg kom på som kanskje er mest simplistisk og ryddigst
# Eneste er at den ser litt brute-force ut, selv om den definitivt er like valid som de andre

def rome_to_int(roman: str) -> str:
    value_map = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0

    roman = roman.replace("IV", "IIII")
    roman = roman.replace("IX", "VIIII")
    roman = roman.replace("XL", "XXXX")
    roman = roman.replace("XC", "LXXXX")
    roman = roman.replace("CD", "CCCC")
    roman = roman.replace("CM", "DCCCC")

    for i in roman:
        total += value_map[i]
    
    return total


print(rome_to_int(roman_num))


