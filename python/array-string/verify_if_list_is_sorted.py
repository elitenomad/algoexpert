def sorted(input):
  result = True
  # VERIFY FIRST IF ITS ASCENDING
  for index in range(0, len(input)):
    if index > 0 and not(input[index - 1] <= input[index]):
      print (index)
      result = False
      
  # VERIFY SECOND IF ITS DESCENDING
  for index in range(0, len(input)):
    if index > 0 and not result and not(input[index - 1] >= input[index]):
      result = False
  # IF EITHER ONE OF IT IS NOT TRUE, WE RETURN FALSE
  return result


if __name__ == "__main__":
  print(sorted([1,2,3,4]))
  print(sorted([1,3,2,4]))
  print(sorted([1,1,1,1]))