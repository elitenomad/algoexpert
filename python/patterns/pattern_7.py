# N  = 5
#     *
#    ***
#   *****
#  *******
# *********

class Pattern7:
    def __init__(self):
        print("Pattern7")
        
    def pattern(self, n):
        for i in range(1, n+1):
            for j in range(1, n-i+1):
                print(" ", end="")
            for k in range(1, i*2):
                print("*", end="")
            print("")
            
    def approach_2(self, n):
        for i in range(0, n):
            for j in range(0, n-i-1):
                print(" ", end="")
            for k in range(0, i*2+1):
                print("*", end="")
            print("")

if __name__ == "__main__":
    p = Pattern7()
    p.pattern(5)
    p.approach_2(5)