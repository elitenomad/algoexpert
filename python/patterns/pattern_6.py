# Given an integer n. 
# You need to recreate the pattern given below for any value of N. 
# Let's say for N = 5, the pattern should look like as below:
# 12345
# 1234
# 123
# 12
# 1
class Pattern6:
    def __init__(self):
        print("Pattern6")
        
    def pattern(self, n):
        for i in range(n, 0, -1):
            for j in range(1, i+1):
                print(j, end="")
            print("")
            
    def approach_2(self, n):
        for i in range(0, n):
            for j in range(1, n-i+1):
                print(j, end="")
            print("")
            
if __name__ == "__main__":
    p = Pattern6()
    p.pattern(5)
    p.approach_2(5)