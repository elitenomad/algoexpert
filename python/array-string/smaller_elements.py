def smaller_elements(input,  x):
  # result = []
  # for value in input:
  #   if value < x:
  #     result.append(value)
  return [y for y in input if y < x]

if __name__ == "__main__":
  print(smaller_elements([3,4,5,6,7,8,9,10], 6))    