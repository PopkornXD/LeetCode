nums1 = [1,3]
nums2 = [2]


# Oppgaven ba om en time complexity på O(log(n+m))
# Denne har O((n+m)log(n+m)), på grunn av sorted() funksjonen

def median(nums1, nums2):
    nums = sorted(nums1 + nums2)
    if (len(nums) % 2 == 0):
        average = (nums[(len(nums)-1)//2] + nums[(len(nums)-1)//2+1])/2
        return(average)
    else:
        return(nums[(len(nums)-1)//2])

print(median(nums1,nums2))


# Inntill videre forblir den slik, så kommer jeg tilbake til denne senere
