def find_sum_of_three(nums, target):
   nums.sort()
   print(nums)
   for i in range(len(nums)):
     j = i + 1
     k = len(nums) - 1
     while j < k:
       if nums[i] + nums[j] + nums[k] == target:
          return True
       elif nums[i] + nums[j] + nums[k] < target:
          j+=1
       else:
          k-=1
         
   return False
 
 
if __name__ == '__main__':
  print(find_sum_of_three([12, 3, 1, 2, -6, 5, -8, 6], 0))
  print(find_sum_of_three([1,1,0], 0))
  print(find_sum_of_three([-1,2,1,-4,5,-3] , -8))