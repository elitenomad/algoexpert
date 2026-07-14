def mean(input):
  size = len(input)
  sum = 0
  for value in input:
    sum += value
  
  return sum/size

if __name__ == "__main__":
  print(mean([1,2,3,4,5,6,7,8,9]))