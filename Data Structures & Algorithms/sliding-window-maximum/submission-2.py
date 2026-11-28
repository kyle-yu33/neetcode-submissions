class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res=[] #index
        q=deque()

        for r in range(len(nums)):
            while q and nums[q[-1]]<nums[r]:
                q.pop() #now we know val is in the right spot
            q.append(r) #the index

            if q[0]<r-k+1:
                q.popleft()

            if r-k+1>=0: #once window right size add largest
                res.append(nums[q[0]])
        return res