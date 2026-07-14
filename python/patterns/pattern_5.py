# Given an integer n. You need to recreate the pattern given below for any value of N.
# Let's say for N = 5, the pattern should look like as below:
# *****
# ****
# ***
# **
# *

class Pattern5:
  def __init__(self):
    print("Pattern5")
  
  def pattern(self, n):
    for i in range(n, 0, -1):
      for j in range(0, i):
        print("*", end="")
      print("")
      
  def approach_2(self, n):
    for i in range(0, n):
      for j in range(0, n-i):
        print("*", end="")
      print("")
      
if __name__ == "__main__":
  p = Pattern5()
  p.pattern(5)
  p.approach_2(5)
  