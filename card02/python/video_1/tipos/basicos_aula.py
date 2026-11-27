nums = [1, 2, 3, 4] # lista: mutavel, aceita repetidos e tem indice
print(type(nums))

nums.append(2)
nums.append(3)

print(len(nums))

nums[0] = 23

print(nums)

nums.insert(1, 120) # insert coloca na posição, indice -1 pega o ultimo

print(nums[-1])