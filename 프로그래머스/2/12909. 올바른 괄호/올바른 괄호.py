def solution(s):
    st=[]
    for x in s:
        if x == "(":
            st.append(1)
        else:
            if not st:
                return False
            st.pop()
    
    if not st:
        return True
    else:
        return False
'''
첫번째부터 )가 오면 나가리네
첫번째 )면 바로 거짓 리턴
첫번째 (면 스택 담아
다음거랑 비교해 )면 스택팝하고 다음
비교할 필요가 없네? 무튼 (면 다시 스택 담아
끝나고 나서 스택이 빈스택이면 진실 반환 아니면 거짓 반환
스택팝 하려다가도 뺄 게 없으면 거짓 반환
>>이거 첫번째부터 ) 상황 잡네
'''