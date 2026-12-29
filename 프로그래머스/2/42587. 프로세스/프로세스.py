from collections import deque

def solution(priorities, location):
    pr = deque(priorities)
    lo = location
    m = max(pr)
    n = 0
    
    while pr:
        if pr[0] < m:
            pr.append(pr[0])
            pr.popleft()
            lo -= 1
            if lo < 0:
                lo = len(pr) - 1
            
        if pr[0] >= m:
            if lo == 0:
                n += 1
                return n
            
            pr.popleft()
            n += 1
            m = max(pr)
            lo -= 1
        
'''
대기 큐 하나 꺼내
우선순위 높은 거 있으면 방금 꺼낸거 다시 넣어
없으면 그대로 실행 후 종료
pr 중요도 (높을 수록 중요)
lo 위치
해당 프로세스의 실행순서

꺼냇다가 다시 넣으면 뒤로 가잖여

m = pr에서 가장 큰 숫자 = max(pr)
pr[lo] = 3

pr[0] < m
실행 못해
나와서 뒤로 ㄱ 
lo-1

pr[0] >= m
만약 lo가 0이라면?
실행횟수 +1 후 출력
실행 가능 나가라
실행 횟수 +1
lo-1
m = max(pr) (최대값 빠진 상태에서 다시 갱신)

lo 가 음수면? 꼴찌 됐다는 소리라서 
lo = len(pr) - 1
'''