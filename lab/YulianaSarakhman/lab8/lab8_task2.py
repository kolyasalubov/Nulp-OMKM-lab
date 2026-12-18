array_size = 17
def input_array(name, array_size):
  """Fills an array from the keyboard (using commas or spaces)"""
  while True:
    raw_input = input(f"\nEnter {array_size} real numbers for the array {name} (using commas or spaces): ")
    parts = raw_input.replace(",", " ").split()

    if len(parts) != array_size:
      print(
          f"Error: {array_size} numbers required, {len(parts)} numbers given.Try again.")
      continue

    try:
      return [float(x) for x in parts]
    except ValueError:
      print("Error: All entries in the array must be floats.Try again.")


def print_array(name: str, arr: list):
   """Prints the array elements on the screen"""
   formatted = "  ".join(f"{x:.2f}" for x in arr)
   print(f"Array {name}: [ {formatted} ]")

def max_to_min_ratio(arr):
    """Returns the ratio of maximum value to minimum value"""
    max_val = max(arr)
    min_val = min(arr)
    if min_val == 0:
        return None
    return max_val / min_val


P = input_array("P", array_size)
Q = input_array("Q", array_size)
R = input_array("R", array_size)
S = input_array("S", array_size)

print("\nResults")
for name, arr in [("P", P), ("Q", Q), ("R", R), ("S", S)]:
  print_array(name, arr)
  ratio = max_to_min_ratio(arr)
  if ratio is None:
    print(f"Max/min ratio for {name}: impossible to calculate (min = 0)\n")
  else:
    print(f"Max/min ratio for {name}: {ratio}\n")
