num = 3749


# Denne funker, men ser relativt stygg ut lol
# Jeg tenkte først at replace bare gjorde det med første element, men det er feil, 
# så denne koden kan bli forenklet ved å bare fjerne alle while løkkene også
# Den forenklede versjonen av den er under denne, så lar bare denne stå slik den er

def int_to_roman(num):
    roman = "I" * num

    M = "I"*1000
    CM = "I"*900
    D = "I"*500
    CD = "I"*400
    C = "I"*100
    XC = "I"*90
    L = "I"*50
    XL = "I"*40
    X = "I"*10
    IX = "I"*9
    V = "I"*5
    IV = "I"*4

    while (M in roman):
        roman = roman.replace(M, "M")
    while (CM in roman):
        roman = roman.replace(CM, "CM") 
    while (D in roman):
        roman = roman.replace(D, "D")
    while (CD in roman):
        roman = roman.replace(CD, "CD")
    while (C in roman):
        roman = roman.replace(C, "C")
    while (XC in roman):
        roman = roman.replace(XC, "XC")
    while (L in roman):
        roman = roman.replace(L, "L")
    while (XL in roman):
        roman = roman.replace(XL, "XL")
    while (X in roman):
        roman = roman.replace(X, "X")
    while (IX in roman):
        roman = roman.replace(IX, "IX")
    while (V in roman):
        roman = roman.replace(V, "V")
    while (IV in roman):
        roman = roman.replace(IV, "IV")

    return roman

print(int_to_roman(num))




# Dette er egentlig akkuratt samme tanke som den over, bare ryddet den opp mye mer
# At this point er dictionaries/Hashmaps svaret på alt, og jeg elsker det

def integer_to_roman(num):
    roman = "I"*num

    numerals_map = {
        "I"*1000: "M",
        "I"*900: "CM",
        "I"*500: "D",
        "I"*400: "CD",
        "I"*100: "C",
        "I"*90: "XC",
        "I"*50: "L",
        "I"*40: "XL",
        "I"*10: "X",
        "I"*9: "IX",
        "I"*5: "V",
        "I"*4: "IV"
    }

    for i in numerals_map:
        roman = roman.replace(i, numerals_map[i])

    return roman

print(integer_to_roman(num))
    


