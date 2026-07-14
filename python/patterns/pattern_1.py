class Pattern1:
    def __init__(self):
        print("Pattern1")
        
    def pattern(self, n):
        for i in range(1, n+1):
            for j in range(1, n+1):
                print("*", end="")
            print("")
            
    
    
    
if __name__ == "__main__":
    p = Pattern1()
    p.pattern(5)