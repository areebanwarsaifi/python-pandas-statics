import sys
from fractions import Fraction
from decimal import Decimal 

ideal_temperature = 95.5
current_temperature = 95.49

print(f"ideal temp {ideal_temperature}")
print(f"current temp {current_temperature}")
print(f"difference temp {ideal_temperature - current_temperature}")
print(sys.float_info)

