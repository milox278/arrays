import matplotlib.pyplot as plt
import math

x = list(range(361))
y = [math.sin(math.radians(n)) for n in x]
plt.plot(x,y)
plt.show()