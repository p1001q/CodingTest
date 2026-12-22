def solution(nums):
    d={}
    for x in nums:
        if x in d:
            d[x] += 1
        else:
            d[x] = 1
    
    if len(nums) // 2 < len(d):
        return len(nums)//2
    else:
        return len(d)
        
        

'''
N마리 폰켓몬의 종류 번호가 담긴 배열 nums가 매개변수
n/2 고르는데 거기서 가장 많은 종류의 폰켓몬을 확보해야됨
n마리중에 종류 중복이 여러마리일 수도
6마리 중에 5마리 중복이면 가장 많은 종류는 2

일단 n/2를 구하고
딕셔너리에 숫자로 쌓아버려
1:2 3:4 2:2
이러면 총 8마리 3종류고 4개 고르잖
딕셔너리 키 개수 뽑아 3
n/2는 4 
n/2 < 키 개수 = n/2가 최대 종류
n/2 >= 키 개수 = 키 개수가 최대 종류
ㅇㅋ
    d={}
    for x in nums:
        if nums in d:
            d[nums] += 1
        else
        d[nums] = 1
    
    if nums.num/2 < d.item.num:
        return nums.num/2
    else
    return d.item.num
엉망진창ㅋㅋ!!
'''