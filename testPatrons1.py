'''
    Name: Ynson Liew
    ID: 23151583

    testPatrons1.py - code to test theme park and plotting of patrons at entrance gate
'''

# --------------------
# import packages and classes
# --------------------

import matplotlib.pyplot as plt
import random

from testRidesClass import Pirate, Ferris, DropTower, Slingshot
from testPatrons1Class import Patron

# --------------------
# rides
# --------------------

rides = []
rides.append(Pirate(25, 25, 45, 60, "lightskyblue", "black", "plum"))
rides.append(Ferris(130, 30, 45, 60, "lightskyblue", "black"))
rides.append(DropTower(130, 115, 45, 65, "lightskyblue", "black", "plum"))
rides.append(Slingshot(25, 115, 45, 65, "lightskyblue", "black", "plum", "goldenrod"))

# --------------------
# patrons
# --------------------

names = [               # (note to self: this will be a list of 30 names, imported as a .csv file)
        "Andrew","Cathy","Henry","Jacky","Liam",
        "Oscar","Randy","Sandy","Tilly","Vander"
        ]
num_patrons = 10        # (note to self: change later depending on seasons[10, 20, 30])
patrons = []

for i in range(num_patrons):
    name = names[i]
    patrons.append(Patron(name, random.randint(90,110), random.randint(6,15)))

# --------------------
# plot (interactive)
# --------------------

plt.ion()

for time in range(30):
    for r in rides:
        r.plot_me(plt)
        r.step_change()

    # plot the fence (square boundary) #
    fence_x = [5, 195, 195, 5, 5]
    fence_y = [5, 5, 195, 195, 5]
    plt.plot(fence_x, fence_y, color = "brown", linewidth = 2, zorder = 0)
    
    # plot patrons
    for p in patrons:
        p.plot_me(plt)

    # labelling #
    title = f"Theme Park (Timestep = {time})"
    plt.title(title)    
    plt.xlabel("x")
    plt.ylabel("y")
    plt.xlim((0,200))
    plt.ylim((0,200))
    
    plt.pause(0.3)
    
    plt.clf()

plt.ioff()
