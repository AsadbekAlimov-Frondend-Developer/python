# son = int(input("son kiriting: "))
#
#
# sonlar = 0
# for i in str(son):
#     sonlar+=int(i)
#
# print(sonlar)

# son = input("son kiriting: ")
#
#
# i = 0
# sonlar = 0
#
# while i < len(son):
#     sonlar += int(son[i])
#     i += 1
#
# print(sonlar)





N = input("son kiriting: ").split()
salm = []
sumer = 0
for i in N:
    i = int(i)
    if i % 2 == 1:
        salm.append(i)
    else:
        print("toq son emas")
sumer = sum(salm)
print(salm,sumer)




















