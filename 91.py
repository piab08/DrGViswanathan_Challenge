class Solution:
    def gcdOfStrings(self, str1, str2):
        
        # Check if both strings have the same pattern
        if str1 + str2 != str2 + str1:
            return ""
        
        # Find GCD of both string lengths
        import math
        n = math.gcd(len(str1), len(str2))
        
        return str1[:n]
