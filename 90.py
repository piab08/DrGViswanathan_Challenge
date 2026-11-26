class Solution:
    def findJudge(self, n, trust):
        count = [0] * (n + 1)

        for a, b in trust:
            count[a] -= 1  # Person a trusts someone
            count[b] += 1  # Person b is trusted

        for i in range(1, n + 1):
            if count[i] == n - 1:
                return i

        return -1
