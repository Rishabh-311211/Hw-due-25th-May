
test_dict = {'Codingal' : 3, 'is' : 2, 'best' : 2, 'for' : 2, 'Coding' : 1}

print("Test Dictionary:", test_dict)

k = int(input("Enter the value you want to check the frequency for: "))

res = list(test_dict.values()).count(k)

print("Frequency of", k, "is :", res)
