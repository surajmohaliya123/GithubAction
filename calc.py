import os

a = int(os.environ.get("NUM_A", 0))
b = int(os.environ.get("NUM_B", 0))
c = a + b

print("Calculation complete!")
print("Result:", c)
