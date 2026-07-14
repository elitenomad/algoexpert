def reverse(input):
  if(len(input) <= 0): 
    return []
  
  i = 0
  j = len(input) - 1
  while(i < len(input) and j > 0):
    temp = input[i]
    input[i] = input[j]
    input[j] = temp
    i+=1
    j-=1

  return input

if __name__ == "__main__":
  print(reverse([1]))
  print(reverse([]))
  print(reverse([1,2,3,4]))