def solution(participant, completion):
    d = {}
    
    for x in participant:
        if x in d:
            d[x] += 1
        else:
            d[x] = 1

    for x in completion:
        if x in d:
            d[x] -= 1

    for k, v in d.items():
        if v == 1:
            return k

'''
participant 참가자 - completion 완주자
미완주자 이름 출력 미완주자는 무조건 1명
참가자 리스트엔 있고 완주자 리스트엔 없으면 출력
중복 이름 어카지
ㅈㅈ하게 모르겠는데 하나도
참여자 리스트 딕셔너리에 차곡차곡 쌓아 다 1로 만들어
없으면 1. 이름 있으면 +1 > 그럼 이름 중복자만 안에 값이 2일거임
완주자 리스트로 딕셔너리에 넣어
완주자 리스트 이름이 딕셔너리에 이미 존재하면 -1
없을 경우는 없지
최종 딕셔너리에 값 0이면 완주자 아니면 미완주자
값이 1인 애 찾아서 이름 반환 
'''
    
        
        