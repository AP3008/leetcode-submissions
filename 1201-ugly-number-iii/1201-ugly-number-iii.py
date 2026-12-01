class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # We want to iterate from 1...inf and we decrement n every time we find a number divisible by a,b, or c. 
        # This works but runs in O(n) time, but we probably need a O(log(n)) time complexity solution using a binary search. 
        # We just need to find the search range which will be from 1 to ...

        def enough(num):
            # Inclusion exclusion principal
            total = mid//a+mid/b+mid//c-mid//ab-mid//ac-mid//bc+mid//abc
            return total >= n
        
        ab = a*b//math.gcd(a,b)
        ac = a * c // math.gcd(a, c)
        bc = b * c // math.gcd(b, c)
        abc = a * bc // math.gcd(a, bc)
        left, right = 1, 10 ** 10
        while left < right:
            mid = left + (right - left) // 2
            if enough(mid):
                right = mid
            else:
                left = mid + 1
        return left