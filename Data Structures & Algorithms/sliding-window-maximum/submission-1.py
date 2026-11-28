class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res=[]
        q = deque() #index

        for r in range(len(nums)):
            while q and nums[q[-1]]<nums[r]:
                q.pop()
            q.append(r)

            if q[0]<r-k+1: #if the greatest deque elem >left
                q.popleft()
            
            if r-k+1>=0: #window is full size, we start appending. otherwise, if we dont have this condition, since l starts negative we start appending even at window size 1.. (every loop) but e.g. if k=3, we only want to start at l=0 k=2 
                res.append(nums[q[0]]) #nums q0 because q stores indices
        return res
