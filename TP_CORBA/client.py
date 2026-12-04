from omniORB import CORBA
import Calculator_idl
from CalculatorModule import Calculator

# Initialize the ORB
orb = CORBA.ORB_init([], CORBA.ORB_ID)

# Read the object reference
with open("calculator.ior", "r") as f:
    ior = f.read().strip()

# Convert the IOR into a CORBA object reference
obj = orb.string_to_object(ior)

# Narrow the object reference to the Calculator interface
calculator = obj._narrow(Calculator)

if calculator is None:
    raise RuntimeError("Cannot connect to Calculator object")

# Get input values from the user
a = int(input("Enter the first integer: "))
b = int(input("Enter the second integer: "))

# Invoke the remote method
result = calculator.add(a, b)

# Display the result
print("Addition result:", result)