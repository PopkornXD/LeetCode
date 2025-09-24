target = 6
nums = [3,2,4]


#* 1
# Denne fungerer egentlig ikke, siden den ikke klarer to like tall D:
# Så forsøk 2 er bare mye bedre

def func():
    for j in nums:
        if (i+j == target and nums.index(i) != nums.index(j)):
            print([nums.index(i),nums.index(j)])
            return True        

for i in nums:
    if (func()):
        break




#* 2
# Prøvde å få den raskere enn O(n^2), men tydeligvis har remove() en time complexity på O(n), så det ble ikke egentlig raskere.
# Renere kode da (og faktisk fungerende) :D

for i in nums:
    num = nums[::]
    num.remove(i)
    if ((target - i) in num):
        print([nums.index(i), num.index(target-i)+1])
        break



#* 3
# Med hashmap fikk jeg O(n) time complexity :D :D

num_map = {}
for index, value in enumerate(nums):
    if (target-value) in num_map:
        print([num_map[target-value],index])
    num_map[value] = index
    