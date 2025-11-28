import sys
def cal_speed(distance,time):
    """REturns the calculated speed"""
    return (distance/time)

if __name__ == "__main__":
   distance = 50
   time = 2
   result = cal_speed(distance,time) 
   print("speed calculated=",result)
                  
        