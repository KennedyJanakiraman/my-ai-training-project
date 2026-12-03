# Import a whole module
import math
print(math.sqrt(144))

# Import specific names
from datetime import date
print(date.today().year)

# Import with a short alias
import statistics as st
print(st.mean([70, 80, 90]))