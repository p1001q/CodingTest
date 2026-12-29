from collections import deque

def solution(progresses, speeds):
    pg = deque(progresses)
    sp = deque(speeds)
    
    day = 1
    st = []
    n = 0
    
    while pg:
        
        if pg[0] + day*sp[0] < 100:
            day += 1
            if n > 0:
                st.append(n)
                n=0
            
        if pg[0] + day*sp[0] >= 100:
            n += 1
            pg.popleft()
            sp.popleft()
    
    if n > 0:
        st.append(n)
        
    return st
            
            
            
        
        

'''
기능 개발 100배포
프로그레스 > 배포되어야하는 순서대로 작업의 진도?
스피드 > 각 작업의 개발 속도
각 배포마다 몇 개 기능
배포 하루에 한 번
스피드가 하루에 올라가는 진전도
프로그레스 현제 진행률 + 앞에서부터 100퍼 되야함 뒤에서 100퍼 되어도 못뺌 > ㅇㅇ큐

리턴, 몇개씩 배포 되는지

하루 지나면 [93, 30, 55]
pg[0] + sp[0] 93+1
pg[1] + sp[1] 30+30
pg[2] + sp[2] 55+5
맨앞 100 이상인지 검사
넘었으면 프로그레스,스피드 디큐, n +1 다시 맨앞 검사.
안 넘었으면 패스 
숫자 0아니면 n을 스택에 쌓기
다시 하루 지나면 검사
프로그레스 빈큐 되면 종료하고 스택 반환
 
 # 폐기   
 #   for x in range(len(pg)):
 #       pg[x] += sp[x]

아놔 근데 다 더해야되냐?
1번째가 100이 넘는 순간의 날짜를 구하고
뒤에 애들 상태 보면 되지 않나????
'''