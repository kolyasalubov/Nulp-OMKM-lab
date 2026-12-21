SIZE_array = 12

def create_array(name):
  print('Enter elements of array %s:' % name)
  m = []
  for i in range(SIZE_array):
    m.append(float(input('%s[%d] = ' % (name, i + 1))))
  return m

def print_array(m):
  for a in m:
    print("%7.2f, " % a, end='')
  print()

def min_el(m):
  min_value = m[0]  
  for a in m:  
    if a < min_value:
      min_value = a
  return min_value

def max_number(m):
  k = 0 
  for i in range(SIZE_array):
    if m[i] > m[k]:
      k = i
  return k + 1  

M = create_array('M')
P = create_array('P')

min_m = min_el(M)
S = [] 
for i in range(SIZE_array):
  if P[i] > 0:
    S.append(min_m) 
  else:
    S.append(P[i])  

print('Array M:')
print_array(M)  
print("Number of the maximum element %d\n" % max_number(M))

print('Array P:')
print_array(P)
print("Number of the maximum element %d\n" % max_number(P))

print('Array S:')
print_array(S)
print("Number of the maximum element %d\n" % max_number(S))