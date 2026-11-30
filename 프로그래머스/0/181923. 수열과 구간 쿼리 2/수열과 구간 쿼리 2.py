def solution(arr, queries):
    answer = []
    for s, e, k in queries :
        q = [x for x in arr[s : e + 1] if x > k]
        answer.append(min(q) if q else -1)
    return answer