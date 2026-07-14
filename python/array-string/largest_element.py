# FIRSt ANd SECOND BIGGEST NUMBERs
def largest_element(input):
  first = input[0]
  second = input[0]
  
  for value in input:
    temp = first
    if value > first:
      first = value
      second = temp
    
  return [first, second]

if __name__ == "__main__":
  print(largest_element([3,4,5,6,7,8,9,10, 10]))    