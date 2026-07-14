class Pattern2:
    def __init__(self):
      print("Pattern2")

    def pattern(self, n):
      for i in range(0, n):
        for j in range(0, i+1):
          print("*", end="")
        print("")
        

if __name__ == "__main__":
    p = Pattern2()
    p.pattern(5)