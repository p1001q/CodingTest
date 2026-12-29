def solution(arr):
    s = [arr[0]]
    for x in arr[1:]:
        if s[-1] != x:
            s.append(x)
    return s
        
    

'''
0<n<=9
첫번째 뽑아서 스택에 넣고
다음 번째 이전 숫자랑 같은지 비교해서 같으면 다음 배열
다르면 스택에 넣고 다음 배열
끝까지 반복한 다음
스택 반환하면 끝 아님?
'''