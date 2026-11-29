def solution(scores):
    wanho = scores[0]
    wanho_sum = sum(wanho)

    # 근무 태도 점수 내림차순, 동료 평가 점수 오름차순
    scores.sort(key=lambda x: (-x[0], x[1]))

    max_peer = 0
    rank = 1

    for a, b in scores:

        # 완호가 인센티브를 받을 수 없는 경우
        if wanho[0] < a and wanho[1] < b:
            return -1

        # 이전 사원들의 동료 평가 최고 점수보다 낮으면 제외
        if b < max_peer:
            continue

        max_peer = max(max_peer, b)

        # 완호보다 합계가 높은 사원만 석차에 반영
        if a + b > wanho_sum:
            rank += 1

    return rank