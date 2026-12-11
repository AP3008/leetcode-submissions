class Solution:
    def countBits(self, n: int) -> list[int]:
        # dp[i] stores the number of 1s in the bin representation of i
        # Base case is dp[0] = 0 because 0 has 0, 1 bits.
        dp = [0] * (n+1)
        # sub represents the larget power of 2 <= the current num i 
        sub = 1
        for i in range(1, n+1):
            # whenever we reach the next power of 2 we update sub 
            # powers of 2 contain exactly one set bit
            
            if sub * 2 == i:
                sub = i

            # subtracting the largest power of 2 removes the leftmost set 
            # The remaining number's set bit count has laready been computed 
            # add 1 to account for the set bit we removed.
            # ex. i = 13 (1101), sub = 8 (1000)
            # 13 - 8 = 5 (0101)
            # dp[13] = dp[5] + 1 = 3
            dp[i] = dp[i-sub]+1
        return dp  