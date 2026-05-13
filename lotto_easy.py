import random
n1=int(input("請輸入第一個獎號(1-39之間的整數):"))
n2=int(input("請輸入第二個獎號(1-39之間的整數):"))
n3=int(input("請輸入第三個獎號(1-39之間的整數):"))
n4=int(input("請輸入第四個獎號(1-39之間的整數):"))
n5=int(input("請輸入第五個獎號(1-39之間的整數):")) #記得input進來的值預設是字串，需要轉成整數

my_nums=[n1,n2,n3,n4,n5]
lotto_nums=random.sample(range(1,40),5) #注意：range()中放在後面的數字不包含在範圍內
match=0

my_nums.sort()
lotto_nums.sort()

for n in my_nums:
    if n in lotto_nums: #注意這裡的寫法為：如果n(傳進來的各個數字)有在中獎獎號中
        match+=1

print("中獎獎號為:"+str(lotto_nums))
print("你中了"+str(match)+"個獎號")
