'''
    Name: Ynson Liew
    ID: 23151583

    testRides.py - program (driver code) to test the plotting of rides
'''

# import packages
import matplotlib.pyplot as plt

# import classes
from testRidesClass import Pirate, Ferris, DropTower, Slingshot

# rides
rides = []
rides.append(Pirate(25, 30, 45, 60, "lightskyblue", "black", "plum"))
rides.append(Ferris(130, 30, 45, 60, "lightskyblue", "black"))
rides.append(DropTower(130, 115, 45, 65, "lightskyblue", "black", "plum"))
rides.append(Slingshot(25, 115, 45, 65, "lightskyblue", "black", "plum", "goldenrod"))

# plot
for a in rides:
    a.plot_me(plt)

title = f"Test the Plotting of Rides"
plt.title(title)    
plt.xlabel("x")
plt.ylabel("y")
plt.xlim((0,200))
plt.ylim((0,200))
plt.show()
