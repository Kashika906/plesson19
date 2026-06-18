test_dict = {
    "apple": 2,
    "banana": 3,
    "mango": 2,
    "grapes": 4,
    "orange": 2
}

print("Original Dictionary:", test_dict)

K = 2
res = 0

for key in test_dict:
    if test_dict[key] == K:
        res += 1

print("Frequency of", K, "is", res)