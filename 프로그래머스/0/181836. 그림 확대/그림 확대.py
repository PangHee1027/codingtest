def solution(picture, k):
    answer = []
    for row in picture :
        result = ''
        for c in row :
            result += c * k
        answer += [result] * k
        
    return answer