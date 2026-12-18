import math

def exp_sqrt(u, v, sign=1):
  """Calculates e^(sign * sqrt(u + v))"""
  return math.exp(sign * math.sqrt(u + v))

p = float(input("Enter the value of p (> 0): "))
q = float(input("Enter the value of q (> 0): "))
r = float(input("Enter the value of r (> 0): "))

if p <= 0 or q <= 0 or r <= 0:
  print("Error. The numbers p,q,r must be positive.")
else:
  numerator = exp_sqrt(p, q, 1) - exp_sqrt(p, r, -1)
  denominator = exp_sqrt(p, r, -1) + exp_sqrt(q, r, 1)
  y = numerator / denominator

  print(f"Result y = {y:.6f}")


