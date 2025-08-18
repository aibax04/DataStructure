class Solution(object):
    def minDays(self, arr, m, k):
        n = len(arr)
        # If not enough flowers, return -1
        if m * k > n:
            return -1

        # Helper function to check if we can make m bouquets in given days
        def canMake(day):
            bouquets = flowers = 0
            for bloom in arr:
                if bloom <= day:
                    flowers += 1
                    if flowers == k:
                        bouquets += 1
                        flowers = 0
                else:
                    flowers = 0
            return bouquets >= m

        low, high = min(arr), max(arr)
        while low < high:
            mid = (low + high) // 2
            if canMake(mid):
                high = mid
            else:
                low = mid + 1
        return low
