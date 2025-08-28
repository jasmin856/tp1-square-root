def bad_int_sqrt(x):

  for i in range(x + 1):
    if i * i > x:
      return i - 1
    
  return x


def bad_float_sqrt(x, precision=10):

  for i in range((x + 1)*precision):
    i /= precision
    if i * i > x:
      return i
    
  return x

print(bad_int_sqrt(110))
print(bad_float_sqrt(110, 1000))