import math

x = 121


#* 1
# med å konvertere til streng

strx = str(x)
if (strx == strx[::-1]):
    print(True)
else:
    print(False)



#* 2
# Fungerer med å ikke konvertere til streng, bruker import math da, som leetcode nettsiden ikke aksepterte

talliste = []
if (x <= 0):
    print(False)
else:
    for i in range(math.floor(math.log10(x))+1):
        y = math.floor(x*10**-i)%10
        talliste.append(y)

    if (talliste == talliste[::-1]):
        print(True)
    else:
        print(False)
        
        
        





