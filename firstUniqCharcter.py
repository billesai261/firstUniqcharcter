def firstUniqChar(s):
    d = {}
    # Count the occurrences of each character
    for i in range(len(s)):
        if s[i] in d:
            d[s[i]] += 1
        else:
            d[s[i]] = 1
    
    # Loop through the string again to find the first unique character
    for i in range(len(s)):
        if d[s[i]] == 1:
            return i  # Return the index of the first unique character
    
    return -1  # If no unique character exists, return -1

s = input("Enter the String: ")
print(firstUniqChar(s))
