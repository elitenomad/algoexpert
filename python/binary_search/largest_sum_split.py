def largest_sum(input, m):
  l = max(input)
  r = sum(input)
  res = r
  while l <= r:
    mid = l + (r - l)//2
    if(canSplit(input, mid, m)):
      res = mid
      r = mid - 1
    else:
      l = mid + 1
    
  return res
      
      
def canSplit(input, largest, m):
  subarray = 0
  currSum = 0
  
  for n in input:
    currSum += n
    if(largest < currSum):
      subarray += 1
      currSum = n
    
  return subarray + 1 <= m



if __name__ == '__main__':
  i = [7, 2, 5, 10, 8]
  print(largest_sum(i, 2))