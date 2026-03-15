# Darjo = 2
# Darno = 5
# Waginem = 6

# print(f"Darjo punya: Dua({Darjo})")
# print(f"Darno punya: Lima({Darno})")
# print(f"Waginem punya: Enam({Waginem})")

# kilometer = 12.25
# mil = 7.38

# mil_ke_kilometer = mil * 1.61
# kilometer_ke_mil = kilometer / 7.38

# print(f"{mil} mil sama dengan {mil_ke_kilometer} kilometer")
# print(f"{kilometer} kilometer sama dengan {kilometer_ke_mil} mil")
# var = 2
# var = 3
# print(var)
# a = '1'
# b = "1"
# print(a + b)
# a = 6
# b = 3
# a /= 2 * b
# print(a)
# x = 5 + 2 * 3 / (2 - 3) ** 2
# print(x)
# bil = int(input("Masukan bilangan bulat: "))

# if(bil%2 == 0):
#     print("genap")
# else:
#     print("ganjil")
# print("Masukan nilai koordinat")
# x = int(input("Nilai x: "))
# y = int(input("Nilai y: "))

# if x>0 and y>0:
#     print("Koordinat ("+ str(x) + ","+ str(y) +") berada pada Kuadran I" )
# elif x<0 and y>0:
#     print("Koordinat ("+ str(x) + ","+ str(y) +") berada pada Kuadran II" )    
# elif x<0 and y<0:
#     print("Koordinat ("+ str(x) + ","+ str(y) +") berada pada Kuadran III" )
# elif x>0 and y<0:
#     print("Koordinat ("+ str(x) + ","+ str(y) +") berada pada Kuadran IV" )
# else:
#     pass
# num1 = int(input("First Number : "))
# num2 = int(input("Second Number : "))
# num3 = int(input("Third Number : "))

# #set number1 sebagai yang terbesar
# largestNum = num1

# #deteksi apakah num2 > num1
# if num2 > largestNum:
#     largestNum = num2

# #deteksi apakah num3 > num2
# if num3 > largestNum:
#     largestNum = num3

# print("The largest number is: ", largestNum)
# plant = input("Please input a best plant = ")

# if plant == "Spathiphyllum":
#     print("Yes - Spathiphyllum is the best plant ever!")
# elif plant == "spathiphyllum":
#     print("No, I want a big Spathiphyllum!")
# else:
#     print("Spathiphyllum! Not "+ plant +"!")
# x = 5
# y = 10
# z = 8

# print(x > y)
# print(y > z)
# x, y, z = 5, 10, 8

# print(x > z)
# print((y - 5) == x)
# x, y, z = 5, 10, 8
# x, y, z = z, y, x

# print(x > z)
# print((y - 5) == x)
# import time

# for i in range(5):
#     print(i," Missisipi")
#     time.sleep(1)
hatList = [1, 2, 3, 4, 5]

hatList[2] = int(input("Masukkan angka pengganti: "))

del hatList[-1]

print(len(hatList))
print(hatList)