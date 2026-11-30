class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score, res = [], 0
        for ops in operations:
            if ops == "+":
                res += score[-1] + score[-2]
                score.append(score[-1] + score[-2])

            elif ops == "D":
                res += 2 * score[-1]
                score.append(2 * score[-1])
                
            elif ops == "C":
                res -= score.pop()
            else:
                score.append(int(ops))
                res += int(ops)
        return res