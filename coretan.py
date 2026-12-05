# def upper_to_lower(TEXT):

#     text = TEXT.lower()
#     return text

# print(upper_to_lower("RIDWAN"))


# chars = list(map(chr, range(97, 123)))
# print(chars)





# thisdict =	{
#   1: 2,
#   2: 2,
#   3: 3
# }
# for x in thisdict.keys():
# 	print(x)
# print("-----")
# j = max(thisdict.keys())
# print(f"Nilai Maksimum: {j}")



numbers = [1,2,3,4,5,6]

def is_even(a):
    if a%2 == 0:
        return True
    else:
        return False

bilangan_genap = list(map(is_even, numbers))
print(bilangan_genap)        
# output: [False, True, False, True, False, True]

bilangan_genap = map(is_even, numbers)
print(bilangan_genap)        
# output: [False, True, False, True, False, True]


bilangan_genap = list(map(lambda x: x%2 == 0, numbers))
print(bilangan_genap)        
# output: [False, True, False, True, False, True]

