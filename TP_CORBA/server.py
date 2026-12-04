from omniORB import CORBA
import Calculator_idl
import CalculatorModule__POA

# Implement the remote Calculator interface
class CalculatorImpl(CalculatorModule__POA.Calculator):
    def add(self, a, b):
        print("Request received:", a, "+", b)
        return a + b

# Initialize the ORB
orb = CORBA.ORB_init([], CORBA.ORB_ID)

# Get the Root POA
poa = orb.resolve_initial_references("RootPOA")

# Create the servant
calculator = CalculatorImpl()

# Activate the servant
poa.activate_object(calculator)

# Activate the POA manager
poa._get_the_POAManager().activate()

# Get the CORBA object reference
obj = poa.servant_to_reference(calculator)

# Convert the object reference into an IOR
ior = orb.object_to_string(obj)

# Save the IOR in a file
with open("calculator.ior", "w") as f:
    f.write(ior)

print("CORBA server is running!")
print("Object reference saved in calculator.ior")

# Wait for client requests
orb.run()