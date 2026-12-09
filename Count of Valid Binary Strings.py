def count_binary_strings(n):
    if n == 0:
        return 0
    if n == 1:
        return 2  
    
    end_0, end_1 = 1, 1
    
    for _ in range(2, n + 1):
        new_end_0 = end_0 + end_1
        new_end_1 = end_0
        end_0, end_1 = new_end_0, new_end_1
        
    return end_0 + end_1

n = int(input("Enter length n: "))
print("Total valid binary strings:", count_binary_strings(n))
