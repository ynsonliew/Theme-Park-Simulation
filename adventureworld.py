'''
    Name: Ynson Liew
    ID: 23151583

    adventureworld.py - program (driver code) to simulate the theme park
'''

# -----------------------------
# Import Packages and Classes
# -----------------------------

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random
import numpy as np
import sys
import os

from Rides import Pirate, Ferris, DropTower, Slingshot
from Patrons import Patron

# -------------------------------
# Usability - User Input Script - #5.1 (COMP1005c, 2025), #5.2 (COMP1005d, 2025), #5.3
# -------------------------------

print("\nYnson Liew's Theme Park Simulation\n")
mode = input("Choose Mode [(I)nteractive or (B)atch]: ").upper()

if mode == "I":
    print("\nYou have selected: Interactive Mode")
    
    try:
        season = input("What is your Favourite Season? [(S)ummer, (A)utumn/Spring, (W)inter]: ").upper()
        while season not in ("S", "A", "W"):
            print("\nInvalid Input. Try Again.")
            season = input("What is your Favourite Season? [(S)ummer, (A)utumn/Spring, (W)inter]: ").upper()
    except ValueError:
        sys.exit("\nInvalid Input. Program Stopped.\n")

    try:
        num_rides = int(input("Enter the number of rides (2, 3, or 4): "))
        while num_rides not in (2, 3, 4):
            print("\nInvalid Input. Try Again.")
            num_rides = int(input("Enter the number of rides (2, 3, or 4): "))
    except ValueError:
        sys.exit("\nInvalid Input. Program Stopped.\n")
    
    try:
        num_stalls = int(input("Enter the number of stalls (5, 10, or 15): "))
        while num_stalls not in (5, 10, 15):
            print("\nInvalid Input. Try Again.")
            num_stalls = int(input("Enter the number of stalls (5, 10, or 15): "))
    except ValueError:
        sys.exit("\nInvalid Input. Program Stopped.\n")

elif mode == "B":
    print("\nYou have selected: Batch Mode")
    map_file = input("Enter the Terrain file name (.csv): ")
    param_file = input("Enter the Parameters file name (.csv): ")

    # check if files exist
    if not os.path.exists(map_file):
        sys.exit(f"\nError: {map_file} not found. Program Stopped.")
    if not os.path.exists(param_file):
        sys.exit(f"\nError: {param_file} not found. Program Stopped.")

    # read in Terrain file
    mapobj = open(map_file, 'r')
    maplines = mapobj.readlines()
    mapobj.close()

    season = maplines[0].strip()

    if season not in ("S", "A", "W"):
        sys.exit("\nInvalid Input. Program Stopped.\n")

    num_stalls = int(maplines[1].strip())

    if num_stalls not in (5, 10, 15):
        sys.exit("\nInvalid Input. Program Stopped.\n")

    # read in Parameters file
    paramobj = open(param_file, "r")
    paramlines = paramobj.readlines()
    paramobj.close()

    num_rides = int(paramlines[0].strip())

    if num_rides not in (2, 3, 4):
        sys.exit("\nInvalid Input. Program Stopped.\n")

else:
    sys.exit("\nInvalid Mode Selection. Program Stopped.\n")

# ----------------------------------
# Parameters - Not Modified by User
# ----------------------------------

#4.3
if season == "S":
    grasscol = "#4CAF50"
    num_patrons = 30
    dirt_base = (0.8, 0.7, 0.5)
    seasontitle = "Summer"
elif season == "A":
    grasscol = "#C19A6B"
    num_patrons = 20
    dirt_base = (0.7, 0.5, 0.3)
    seasontitle = "Autumn/Spring"
elif season == "W":
    grasscol = "white"
    num_patrons = 10
    dirt_base = (0.9, 0.9, 0.9)
    seasontitle = "Winter"
else:
    raise ValueError("\nSeason is not Valid. Program Stopped.\n")

# Variation of Queue Lengths and Ride Times - #3.2
# Pirate Ship
queue1 = 5
board1 = 10
ride1 = 10

# Ferris Wheel
queue2 = 8
board2 = 20
ride2 = 20

# Drop Tower
queue3 = 6
board3 = 15
ride3 = 15

# Slingshot
queue4 = 5
board4 = 10
ride4 = 15

exit_location = (100, 190)	#4.2

# --------------------
# Setup Rides
# --------------------

rides = []
rides.append(Pirate(25, 25, 45, 60, "midnightblue", "black", "plum", queue1, board1, ride1))
rides.append(Ferris(130, 25, 45, 60, "midnightblue", "black", queue2, board2, ride2))
rides.append(DropTower(130, 115, 45, 65, "midnightblue", "black", "plum", queue3, board3, ride3))
rides.append(Slingshot(25, 115, 45, 65, "midnightblue", "black", "plum", "goldenrod", queue4, board4, ride4))

# -----------------------------------------------
# Obstacles (Fence, Ride Boundaries, and Stalls)
# -----------------------------------------------

obstacles = set()	#4.4

# fence - #4.2
for x in range(0, 200):
    obstacles.add((x, 5))
    obstacles.add((x, 195))
for y in range(0,200):
    obstacles.add((5, y))
    obstacles.add((195,y))

# ride boundaries
for r in rides:
    for xi in range(int(r.xpos), int(r.xpos + r.width) + 1):
        for yi in range(int(r.ypos), int(r.ypos + r.height) + 1):
            obstacles.add((xi, yi))
# stalls	#4.5
stall_coords = set()
while len(stall_coords) < num_stalls:
    x = random.randint(10, 190)
    y = random.randint(10, 190)
    if (x, y) not in obstacles and not (80 < x < 120 and 0 < y < 200):
        stall_coords.add((x, y))
        obstacles.add((x, y))           # treats stalls as obstacle for patrons

# --------------------
# Patrons
# --------------------

names = ["Andrew","Cathy","Henry","Jacky","Liam",
        "Oscar","Randy","Sandy","Tilly","Vander",
        "Ben", "Indigo", "Kieran", "Mark", "Queen Elizabeth",
        "Darren", "Ellis", "Frankie", "Ynson", "Zander",
        "Grant", "Jerry", "Marie", "Neel", "Pat",
        "Usher", "Will", "Xavier", "Aiden", "Max"]

patrons = []
for i in range(num_patrons):
    name = names[i]
    spawn_x = random.randint(90,110)
    spawn_y = random.randint(6,15)
    p = Patron(name, spawn_x, spawn_y, rides, exit_location, num_rides, obstacles)
    patrons.append(p)

# -------------------------
# Plot and Simulation Loop - #4.1 (Douglass, 2016)
# -------------------------

plt.ion()
fig, ax = plt.subplots()

texture_width = 40
texture_height = 200
dirt_noise = np.random.rand(texture_height, texture_width)
dirt_color = np.zeros((texture_height, texture_width, 3))
dirt_color[..., 0] = dirt_base[0] + 0.05 * dirt_noise
dirt_color[..., 1] = dirt_base[1] + 0.04 * dirt_noise
dirt_color[..., 2] = dirt_base[2] + 0.03 * dirt_noise

for time in range(500):
    
    # Grass Terrain
    grass = patches.Rectangle((0,0), 200, 200, color = grasscol, zorder = 0)
    ax.add_patch(grass)
    
    # Path Terrain
    ax.imshow(dirt_color, extent = (80, 120, 0, 200), origin = 'lower', zorder = 1)

    # (1) update ride visuals and internal timers
    for r in rides:
        r.plot_me(plt)
        r.step_change()

    # (2) plot the fence and stalls
    for stallx, stally in stall_coords:
        stall = patches.Rectangle((stallx - 0.5, stally - 0.5), 1, 1, color = "brown", zorder = 2)
        ax.add_patch(stall)

    fence_x = [5, 195, 195, 5, 5]
    fence_y = [5, 5, 195, 195, 5]
    plt.plot(fence_x, fence_y, color = "brown", linewidth = 2, zorder = 3)
    
    # (3) update patrons (thse who remain roaming at this timestep
    next_patrons = []

    # (3a) handle ride boarding triggers (boarding interval reached OR queue is full)
    for r in rides:
        if len(r.queue) > 0:
            # increment timer if queue not empty
            r.boarding_timer += 1

            # board if queue full OR timer exceeded boarding_interval
            if len(r.queue) >= r.queue_limit or r.boarding_timer >= r.boarding_interval:
                r.board_now()
        else:
            r.boarding_timer = 0     # reset if no patrons in the queue

        # check on_ride patrons for completion of ride_duration
        finished = []
        for p_on in r.on_ride:
            if p_on.time_on_ride >= r.ride_duration:    # if patron has finished riding
                finished.append(p_on)

        # eject finished riders
        for p_finished in finished:
            if p_finished in r.on_ride:
                r.on_ride.remove(p_finished)

            # reset ride timer
            p_finished.time_on_ride = 0

            # place patron at eject point
            p_finished.xpos, p_finished.ypos = r.eject_x, r.eject_y

            # track next ride index
            p_finished.next_ride_index = p_finished.current_target_index + 1

            # set intermediate plaza target before next ride
            plaza_target = p_finished._random_plaza_point(obstacles)
            p_finished.set_target(plaza_target, obstacles)
            p_finished.state = "between_rides"

    # (3b) update individual movement and/or state - #3.1
    for p in patrons:
        p.update(obstacles)
        p.plot_me(plt)

        # ride access is handled here
        if p.state == "at_ride_boundary":
            # the patron is at the boundary for their current target ride
            ride = p.rides[p.current_target_index]
            # If queue has room: join queue and place on queue line
            if len(ride.queue) < ride.queue_limit:
                ride.queue.append(p)
                p.state = "queuing"
                # place patron on queue line (stationary) with horizontal offset based on queue position
                qpos = len(ride.queue) - 1
                offset_x = 2 + qpos * 4         # horizontal spacing of 4 units per queued patron
                p.xpos = ride.xpos + offset_x
                p.ypos = ride.queue_y
                # if queue is full or timer exceeded: skip the queue
                if len(ride.queue) >= ride.queue_limit or ride.boarding_timer >= ride.boarding_interval:
                    ride.board_now()
            else:
                # queue full: skip the queue
                p.state = "riding"
                p.time_on_ride = 0
                p.xpos, p.ypos = -10, -10
                ride.on_ride.append(p)

        elif p.state == "queuing":
            # remain stationary
            pass

        elif p.state == "riding":
            # increment ride timer to know when to eject the patron
            p.time_on_ride += 1

        elif p.state == "ejected":
            # put patron into next_patrons list
            pass

        elif p.state == "to_ride" or p.state == "to_next_ride":
            # if path finished but not detected boundary, check again
            if p.path_step >= len(p.path):
                # set state to at_ride_boundary so driver handles queueing
                p.state = "at_ride_boundary"

        elif p.state == "exiting":
            # if close enough to exit then despawn and do not append to next_patrons
            if abs(p.xpos - exit_location[0]) < 2 and abs(p.ypos - exit_location[1]) < 2:
                # do not add to next_patrons
                pass

        # retain patron in simulation if not at the exit point
        if p.state != "exiting" or (abs(p.xpos - exit_location[0]) >= 2 or abs(p.ypos - exit_location[1]) >= 2):
            next_patrons.append(p)

    patrons = next_patrons

    # (4) draw queued patrons (their plot_me already uses their xpos,ypos) so they are visible on the queue line automatically - from above plot_me() function

    # (5) plot labels & limits
    plt.title(f"Theme Park (Season = {seasontitle}) (No.Rides/Patron = {num_rides}) (No.Stalls = {num_stalls}) (Timestep = {time})")    
    plt.xlabel("x")
    plt.ylabel("y")
    plt.xlim((0,200))
    plt.ylim((0,200))
    plt.pause(0.2) 
    ax.cla()

plt.ioff()
plt.show()
