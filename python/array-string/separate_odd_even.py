def separate_odd_even(input):
  #foo = [x for x in bar if x.occupants > 1]
  return [[y for y in input if y % 2 == 0],[x for x in input if x % 2 != 0] ]

if __name__ == "__main__":
  print(separate_odd_even([1,2,3,4,5,6,7,8,9]))