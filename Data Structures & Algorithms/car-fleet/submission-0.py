class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [(p,s) for p, s in zip(position,speed)]#match them
        pair.sort(reverse=True) #descending

        fleets = 1 #always have at least 1
        prevTime= (target - pair[0][0]) / pair[0][1]
        #we calculate time if it doesnt catch up it joins the flee
        for i in range(1, len(pair)):
            currCar = pair[i]
            currTime = (target - currCar[0]) / currCar[1]
            if currTime>prevTime:
                fleets +=1 
                prevTime = currTime
        return fleets