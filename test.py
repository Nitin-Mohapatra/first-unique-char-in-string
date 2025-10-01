def firstUniqChar(s):
    for idx,ele in enumerate(s):
            if idx+1 < len(s):
                if s[idx+1:].count(ele) == 1:
                    return idx
    else:
        return -1
        
        
    
print(firstUniqChar("loveleetcode"))
print(dict.fromkeys("loveleetcode"))

        