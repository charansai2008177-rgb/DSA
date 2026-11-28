class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        change = [0,0,0]
        for bill in bills:
            if bill == 5 :
                change[0] += 1
            else:
                if bill == 10:
                    if change[0] > 0:
                        change[0] -= 1
                        change[1] +=1
                    else:
                        return False
                else:
                    if change[0] > 0 and change[1] >0:
                        change[0] -= 1
                        change[1] -=1
                        change[2] +=1
                    elif change[0] >= 3:
                         change[0] -= 3
                         change[2] +=1
                    else:
                        return False
        return True





        