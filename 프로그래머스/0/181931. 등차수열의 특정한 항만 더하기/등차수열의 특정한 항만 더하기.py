def solution(a, d, included):
    new_list = [a]
    new_value = a
    
    for i in range(len(included)-1):
        new_value += d
        new_list.append(new_value)
    
    result = 0
    for j in range(len(included)):
        if included[j] == True:
            result += new_list[j]
    
    return result
