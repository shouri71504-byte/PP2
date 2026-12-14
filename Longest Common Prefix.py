def longest_common_Prefix(words):
    if not words:
        return ""
    words.sort()
    first=words[0]
    last =words[-1]

    i=0
    while i<len(first) and i<len(last) and first[i]==last[i]:
        i+=1
    return first[ :i]
words=input("Enter words separated by space:").split()
result=longest_common_Prefix(words)
print("Longest Common Prefix is:",repr(result))
