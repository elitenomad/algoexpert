# *******
#  *****
#   ***
#    *

class Pattern8:
    def __init__(self, n):
        self.n = n

    def pattern_8(self, n):
        for i in range(n, 0, -1):
            for j in range(n - i):
                print(" ", end="")
            for j in range(2 * i - 1):
                print("*", end="")
            print()
            
    def approach_2(self, n):
      for i in range(1, n + 1):
            print((i-1) * " ", end="")
            for j in range(0, (2 * (n - i)) + 1):
                print("*", end="")
            print()