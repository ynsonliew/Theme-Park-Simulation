'''
    Name: Ynson Liew
    ID: 23151583

    Patrons.py - class file of patrons and straight-line pathfinding (movement) for adventureworld.py
'''

# -----------------------------
# Import Packages and Classes
# -----------------------------

import matplotlib.pyplot as plt
import random
import math

class Patron():
    '''
        Patron - represents a single visitor to the theme park.
        
        Flow:
        SPAWN -> TO_PLAZA (centre) -> TO_RIDE (roaming) -> QUEUING -> RIDING -> EJECTED ->
        TO_NEXT_RIDE -> QUEUING -> RIDING -> EJECTED -> (Repeat if More) -> EXIT -> DESPAWN

        Attributes:
        - name:             	Patron's name (string)
        - xpos, ypos:       	Patron's current position (float)
        - colour:           	Representation on the plot, based on Patron's first letter of name
        - state: 	    	    current state in the lifecycle
        - rides: 	    	    list of 2 ride objects chosen at spawn
        - current_target_index: 0 (first ride) or 1 (second ride)
        - target: 		        (x,y) current movement goal
        - path: 		        straight-line 10-step path toward target
        - time_on_ride: 	    counts ride time while in 'riding' state
    '''

    def __init__(self, name, xpos, ypos, rides, exit_pos, num_rides, obstacles):	#2.1, #2.3
        self.name = name
        self.xpos = xpos
        self.ypos = ypos

        # colour of Patron based on the first letter of their name
        first_letter = name[0].upper()
        if "A" <= first_letter <= "G":
            self.colour = "red"
        elif "H" <= first_letter <= "N":
            self.colour = "orange"
        elif "O" <= first_letter <= "T":
            self.colour = "blue"
        else:
            self.colour = "purple"

        # state of Patron
        self.state = "to_plaza"                 # always begins in roaming
        
        # selection of rides
        self.rides = random.sample(rides, num_rides)    # randomly selects 2 rides from 'rides' list in adventureworld.py
        self.current_target_index = 0
        self.next_ride_index = 0
        self.exit_pos = exit_pos
        
        # motion and timing parameters
        self.speed = 1.5                        # step size
        self.target = None
        self.path = []
        self.path_step = 0
        self.time_on_ride = 0.0
        
        self.set_target(self._random_plaza_point(obstacles), None)

    def _random_plaza_point(self, obstacles):
        for _ in range(200):                        # find an empty spot in 200 attempts
            plaza_x = random.randint(80, 120)
            plaza_y = random.randint(80, 120)
            if (plaza_x, plaza_y) not in obstacles:
                return (plaza_x, plaza_y)
        return (self.xpos, self.ypos)               # stop is cannot find

    # -----------------------------------------
    # Obstacles and Targeting for Pathfinding - #2.2
    # -----------------------------------------
    
    def set_target(self, target, obstacles):	# a straight, 10-step straight line path to target.
        self.target = target
        self.path = [(self.xpos + (target[0]-self.xpos)*t/10,
                      self.ypos + (target[1]-self.ypos)*t/10) for t in range(1,11)]
        self.path_step = 0

    def move_along_path(self, obstacles):			# moves along path if possible (i.e. no obstacles). If next step is blocked, patron stops and does not pass obstacle.
        if len(self.path) == 0 or self.path_step >= len(self.path):
            return

        tx, ty = self.path[self.path_step]
        dx = tx - self.xpos
        dy = ty - self.ypos
        dist = math.hypot(dx, dy)

        if dist < 0.1:
            self.path_step += 1
            return
            
        step = min(self.speed, dist)
        new_x = self.xpos + (dx / dist) * step
        new_y = self.ypos + (dy / dist) * step

        # checks for obstacles - uses a simple detour (stepping to the side).

        moved = True                                        # assume a valid move initially

        if obstacles is not None:
            coord = (int(round(new_x)), int(round(new_y)))
            if coord in obstacles:
                detour_options = [                          # try one of the 4 directions
                        (self.xpos, self.ypos - step),      # down
                        (self.xpos, self.ypos + step),      # up
                        (self.xpos - step, self.ypos),      # left
                        (self.xpos + step, self.ypos)       # right
                        ]
                moved = False
                for nx, ny in detour_options:
                    if (int(round(nx)), int(round(ny))) not in obstacles:
                        new_x = nx
                        new_y = ny
                        moved = True
                        moved = True

        # commit move if valid position is found
        if moved == True:
            self.xpos = new_x
            self.ypos = new_y

        # if arrived near the sub-target
        if math.hypot(tx - self.xpos, ty - self.ypos) < 0.5:
            self.path_step += 1
    
    # --------------------------
    # Ride Boundary Handling - #2.2
    # --------------------------
    
    def _ride_boundary_points(self, ride):
        # Return all points along the rectangle boundary (any point on the boundary is considered to enter the queue)
        points = []
        x_start = int(round(ride.xpos))
        x_end   = int(round(ride.xpos + ride.width))
        y_start = int(round(ride.ypos))
        y_end   = int(round(ride.ypos + ride.height))

        # top & bottom edges
        for x in range(x_start, x_end + 1):
            points.append((x, y_start))
            points.append((x, y_end))

        # left & right edges
        for y in range(y_start + 1, y_end):
            points.append((x_start, y))
            points.append((x_end, y))

        return points

    def _nearest_boundary_point(self, ride):
        # Return the closest boundary point to Patron's current position.
        points = self._ride_boundary_points(ride)
        return min(points, key=lambda p: math.hypot(p[0]-self.xpos, p[1]-self.ypos))

    def _is_at_ride_boundary(self, margin=2.0):
        # Define what is considered 'close' to the boundary box
        if self.current_target_index >= len(self.rides):
            return False
        ride = self.rides[self.current_target_index]
        nearest = self._nearest_boundary_point(ride)
        return abs(self.xpos - nearest[0]) <= margin and abs(self.ypos - nearest[1]) <= margin

    #----------------------------
    # Straight-Line Pathfinding - #2.2, #3.1 (COMP1005b, 2025)
    # ---------------------------

    def update(self, obstacles):
        # Moves the patron according to its state.

        # TO_PLAZA: moving to central plaza, then set target to first ride boundary
        if self.state == "to_plaza" or self.state == "between_rides":
            self.move_along_path(obstacles)
            if self.path_step >= len(self.path):
                # now head to next ride (if there is another ride left to go onto)
                if self.next_ride_index < len(self.rides):
                    next_ride = self.rides[self.next_ride_index]
                    boundary_point = self._nearest_boundary_point(next_ride)
                    self.set_target(boundary_point, obstacles)
                    self.current_target_index = self.next_ride_index
                    self.state = "to_ride" if self.current_target_index == 0 else "to_next_ride"
                # if no more rides, go to the exit
                else:
                    self.set_target(self.exit_pos, obstacles)
                    self.state = "exiting"

        # TO_RIDE or roaming to ride boundary
        elif self.state == "to_ride" or self.state == "to_next_ride":
            self.move_along_path(obstacles)
            # check if patron reached the boundary (touching or slightly outside)
            if self._is_at_ride_boundary():
                # try to join the queue
                self.state = "at_ride_boundary"

        # QUEUING: stay stationary at queue position
        elif self.state == "queuing":
            # stationary; nothing to move, wait for boarding (handled externally by ride logic)
            pass

        # RIDING: increment ride timer
        elif self.state == "riding":
            self.time_on_ride += 1

        # EJECTED: after ride finish, the patron is placed at eject point and will be set to move to next target (ride or exit)
        elif self.state == "ejected":
            self.move_along_path(obstacles)

        # EXITING: move to exit and despawn when close to the exit point
        elif self.state == "exiting":
            self.move_along_path(obstacles)

    def plot_me(self, p):   # plots the individual Patrons
        p.scatter(self.xpos, self.ypos, color=self.colour, s=30, zorder=10)
        p.text(self.xpos+0.5, self.ypos+0.5, self.name[0], fontsize=7, zorder=11)
