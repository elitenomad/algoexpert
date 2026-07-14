# Given an integer n. You need to recreate the pattern given below 
# for any value of N. Let's say for N = 5, 
# the pattern should look like as below:
# 1
# 22
# 333
# 4444
# 55555
class Pattern4:
    def __init__(self):
        print("Pattern4")
        
    def pattern(self, n):
        for i in range(1, n+1):
            for j in range(1, i+1):
                print(i, end="")
            print("")
            
            
if __name__ == "__main__":
  p = Pattern4()
  p.pattern(5)