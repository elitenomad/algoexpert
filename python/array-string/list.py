# DYNAMIC SIZE
# CAN ALLOW ITEMS OF DIFFERENT TYPES
def operations():
  list = [10,20,30,40,50,60,70,10,80,90,100]
  # ACCESS
  print(list[0], list[-1], list[3], list[-2])
  # MUTATIONS - ADDITIONS
  list.append(200)
  list.insert(1,15)
  print(list, 15 in list, list.count(10), list.index(30))
  # MUTATIONS - REMOVALS
  list.remove(10)
  print(list)
  list.pop()
  print(list)
  list.pop(2)
  print(list)
  del list[1]
  print(list)
  del list[2:3]
  print(list)
  # UTILITIES
  print(sum(list), max(list), min(list))
  list.reverse()
  print(list)
  list.sort()
  print(list)
if __name__ == '__main__':
  operations()