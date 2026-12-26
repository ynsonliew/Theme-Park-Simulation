'''
    Student Name : Ynson Liew
    Student ID   : 23151583
    
    testRidesClass.py - class file of theme park rides for testRides1.py and testRides2.py
'''

import numpy as np
import matplotlib.patches as patches

# --- #

class Pirate():
    '''
        Pirate - class for plotting swinging pirate ship
    '''

    def __init__(self, xpos, ypos, width, height, outlinecol, framecol, shipcol):
        self.xpos = xpos
        self.ypos = ypos
        self.width = width
        self.height = height
        self.outlinecol = outlinecol
        self.framecol = framecol
        self.shipcol = shipcol

        # define the ship's features for swing motion
        self.angle = 0.0                    # initial swing angle, upright (radians)
        self.direction = 1                  # 1 = right, -1 = left (direction)
        self.angular_speed = np.pi / 25     # speed of swing (radians/second)
        self.max_angle = np.pi / 9          # max swing angle (20 degrees)

    def plot_me(self, p):
        
        # plot the boundary for the pirate ship ride
        outline_x = np.array([
            self.xpos, 
            self.xpos + self.width, 
            self.xpos + self.width, 
            self.xpos, 
            self.xpos
        ])
        outline_y = np.array([
            self.ypos, 
            self.ypos, 
            self.ypos + self.height, 
            self.ypos + self.height, 
            self.ypos
        ])
        p.plot(outline_x, outline_y, color = self.outlinecol, zorder = 1)
        
        # plot the frame for the pirate ship ride
        frame_x = np.array([
            self.xpos, 
            0.5 * self.width + self.xpos, 
            self.xpos + self.width, 
            0.75 * self.width + self.xpos, 
            0.25 * self.width + self.xpos
        ])
        frame_y = np.array([
            self.ypos, 
            self.ypos + self.height, 
            self.ypos, 
            0.5 * self.height + self.ypos, 
            0.5 * self.height + self.ypos
        ])
        p.plot(frame_x, frame_y, color = self.framecol, zorder = 2)

        # plot the outline of the pirate ship, then rotate
        ship_x = np.array([
            0.5 * self.width + self.xpos, 
            self.xpos, 
            0.25 * self.width + self.xpos, 
            0.75 * self.width + self.xpos, 
            self.xpos + self.width, 
            0.5 * self.width + self.xpos, 
            self.xpos, 
            0.25 * self.width + self.xpos, 
            0.75 * self.width + self.xpos, 
            self.xpos + self.width
        ])
        ship_y = np.array([
            self.ypos + self.height, 
            0.5 * self.height + self.ypos, 
            0.125 * self.height + self.ypos, 
            0.125 * self.height + self.ypos, 
            0.5 * self.height + self.ypos, 
            self.ypos + self.height, 
            0.5 * self.height + self.ypos, 
            0.375 * self.height + self.ypos, 
            0.375 * self.height + self.ypos, 
            0.5 * self.height + self.ypos
        ])

        # define the pivot point (top centre of frame)
        pivot_x = self.xpos + 0.5 * self.width
        pivot_y = self.ypos + self.height

        # 1. translate the ship to the pivot point (0,0)
        ship_x_trans = ship_x - pivot_x
        ship_y_trans = ship_y - pivot_y

        # 2. rotate the ship [about (0,0)]
        cos = np.cos(self.angle)
        sin = np.sin(self.angle)
        R_matrix = np.array([[cos, -sin], [sin, cos]])
        rotated = R_matrix @ np.vstack((ship_x_trans, ship_y_trans))

        # 3. translate the ship back to fit inside boundary
        ship_x_rot = rotated[0, :] + pivot_x
        ship_y_rot = rotated[1, :] + pivot_y

        # 4. plot the ship
        p.plot(ship_x_rot, ship_y_rot, color = self.shipcol, linewidth = 2, zorder = 3)

    def step_change(self):
        # update the swing angle
        self.angle += self.direction * self.angular_speed

        # reverse direction of swinging at the extremes (i.e. when it rotates 20 degrees)
        if abs(self.angle) >= self.max_angle:
            self.direction *= -1

# --- #

class Ferris():
    '''
        Ferris - class for plotting rotating ferris wheel
    '''

    def __init__(self, xpos, ypos, width, height, outlinecol, framecol):
        self.xpos = xpos
        self.ypos = ypos
        self.width = width
        self.height = height
        self.outlinecol = outlinecol
        self.framecol = framecol
        self.rotation_angle = 0

    def plot_me(self, p):

        # define outline (bounding box) features then plot (stationary)
        outline_x = np.array([
            self.xpos,
            self.xpos + self.width,
            self.xpos + self.width,
            self.xpos, self.xpos
        ])
        outline_y = np.array([
            self.ypos,
            self.ypos,
            self.ypos + self.height,
            self.ypos + self.height, 
            self.ypos
        ])
        p.plot(outline_x, outline_y, color = self.outlinecol)

        # define frame features then plot (stationary)
        frame_x = np.array([
            self.xpos,
            self.xpos + 0.5 * self.width,
            self.xpos + self.width,
            self.xpos + 0.75 * self.width,
            self.xpos + 0.25 * self.width
        ])
        frame_y = np.array([
            self.ypos,
            self.ypos + 0.6 * self.height, 
            self.ypos,
            self.ypos + 0.3 * self.height, 
            self.ypos + 0.3 * self.height
        ])
        p.plot(frame_x, frame_y, color = self.framecol, zorder = 1)

        # define ferris wheel features then plot
        ax = p.gca()                                # use defined axes
        centre_x = self.xpos + 0.5 * self.width     # centre x-value of ferris wheel
        centre_y = self.ypos + 0.6 * self.height    # centre y-value of ferris wheel
        radius_ferris = 0.32 * self.height          # radius of ferris wheel
        radius_carriage = 0.08 * self.width         # radius of each individual carriage
        no_small = 8                                # number of carriages
        
        # plot the outline of the ferris wheel.
        ferris_circle = patches.Circle((centre_x, centre_y), radius_ferris, fill = False, color = 'goldenrod', linewidth = 2, zorder = 2)
        ax.add_patch(ferris_circle)

        # position of each carriage is defined by 'angle', then plotted with spokes.
        angle = np.linspace(0, 2 * np.pi, no_small, endpoint = False) + self.rotation_angle
        for theta in angle:
            x = centre_x + radius_ferris * np.cos(theta)
            y = centre_y + radius_ferris * np.sin(theta)
            p.plot([centre_x, x], [centre_y, y], color = 'goldenrod', linewidth = 1, zorder = 3)

            carriage = patches.Circle((x, y), radius_carriage, color = 'plum', ec = 'black', zorder = 4)
            ax.add_patch(carriage)

    def step_change(self):
        # rotation angle
        changeinangle = np.pi/16

        # update rotation angle after each rotation
        self.rotation_angle += changeinangle
        self.rotation_angle %= 2*np.pi

# --- #

class DropTower():
    '''
        DropTower - class for plotting a free-fall tower ride.
    '''

    def __init__(self, xpos, ypos, width, height, outlinecol, towercol, capsulecol):
        self.xpos = xpos
        self.ypos = ypos
        self.width = width
        self.height = height
        self.outlinecol = outlinecol
        self.towercol = towercol
        self.capsulecol = capsulecol

        # define motion parameters
        self.time = 0.0
        self.dt = 0.1                           # time step
        self.state = "ascend"                   # ride's state can be 'ascend'or 'drop'
        self.capsule_y = ypos + 0.15 * height   # initial height of ride at the bottom of the tower
        self.velocity = 0.0
        self.gravity = -9.8 * (height / 7)      # simulates gravity
        self.lift_speed = 0.8 * height          # speed of upward movement
        self.bounce_damping = 0.55              # amount of energy lost per bounce
        self.floor_y = ypos + 0.15 * height     # bottom limit
        self.top_y = ypos + 0.9 * height        # top limit

    def plot_me(self, p):
        # plot bounding box (outline)
        outline_x = np.array([
            self.xpos, 
            self.xpos + self.width, 
            self.xpos + self.width, 
            self.xpos, 
            self.xpos
        ])
        outline_y = np.array([
            self.ypos, 
            self.ypos, 
            self.ypos + self.height, 
            self.ypos + self.height, 
            self.ypos
        ])
        p.plot(outline_x, outline_y, color=self.outlinecol, zorder=2)

        # plot tower frame
        tower_x = [
            self.xpos + 0.3 * self.width,
            self.xpos + 0.3 * self.width,
            self.xpos + 0.4 * self.width,
            self.xpos + 0.4 * self.width,
            self.xpos + 0.6 * self.width,
            self.xpos + 0.6 * self.width,
            self.xpos + 0.7 * self.width,
            self.xpos + 0.7 * self.width
        ]
        tower_y = [
            self.ypos + 0.005 * self.height, 
            self.ypos + 0.1 * self.height,
            self.ypos + 0.1 * self.height,
            self.ypos + 0.9 * self.height,
            self.ypos + 0.9 * self.height,
            self.ypos + 0.1 * self.height,
            self.ypos + 0.1 * self.height,
            self.ypos + 0.005 * self.height
        ]
        p.plot(tower_x, tower_y, color=self.towercol, linewidth=2, zorder=1)

        # plot the moving capsule/ride as a trapezium
        top_width = 0.5 * self.width
        bottom_width = 0.35 * self.width
        capsule_height = 0.1 * self.height

        # centre the capsule on the tower's line of symmetry
        centre_x = self.xpos + 0.5 * self.width
        top_y = self.capsule_y + 0.5 * capsule_height
        bottom_y = self.capsule_y - 0.5 * capsule_height

        capsule_x = np.array([
            centre_x - 0.5 * top_width,
            centre_x + 0.5 * top_width,
            centre_x + 0.5 * bottom_width,
            centre_x - 0.5 * bottom_width,
            centre_x - 0.5 * top_width
        ])

        capsule_y = np.array([
            top_y,
            top_y,
            bottom_y,
            bottom_y,
            top_y
        ])

        p.fill(capsule_x, capsule_y, color = self.capsulecol, edgecolor = "goldenrod", zorder = 3)

    def step_change(self):
        # updates ride motion to fall/drop once the ride has reached max height
        if self.state == "ascend":
            # move upward until reaching top
            self.capsule_y += self.lift_speed * self.dt
            if self.capsule_y >= self.top_y:
                self.capsule_y = self.top_y
                self.velocity = 0.0
                self.state = "drop"

        elif self.state == "drop":
            # apply gravity during free fall
            self.velocity += self.gravity * self.dt
            self.capsule_y += self.velocity * self.dt
            
            # once the ride is at the bottom, apply the dampening effect
            if self.capsule_y <= self.floor_y:
                self.capsule_y = self.floor_y
                self.velocity = -self.velocity * self.bounce_damping
                
                # if ride has slowed down significantly, start ascending again
                if abs(self.velocity) < 0.5:
                    self.state = "ascend"

	# increase the time variable
        self.time += self.dt

# --- #

class Slingshot():
    '''
        Slingshot - class for plotting a slingshot ride that lanuches vertically.
    '''

    def __init__(self, xpos, ypos, width, height, outlinecol, towercol, capsulecol, bandcol):
        self.xpos = xpos
        self.ypos = ypos
        self.width = width
        self.height = height
        self.outlinecol = outlinecol
        self.towercol = towercol
        self.capsulecol = capsulecol
        self.bandcol = bandcol

        # motion parameters
        self.time = 0.0
        self.dt = 0.1                   # time increment each frame
        self.amplitude = 0.45 * height  # max displacement from the centre
        self.omega = 3.5                # frequency of oscillation
        self.damping = 0.45             # damping coefficient

    def plot_me(self, p):
        # bounding box (outline)
        outline_x = np.array([
            self.xpos,
            self.xpos + self.width,
            self.xpos + self.width,
            self.xpos,
            self.xpos
        ])
        outline_y = np.array([
            self.ypos,
            self.ypos,
            self.ypos + self.height,
            self.ypos + self.height,
            self.ypos
        ])
        p.plot(outline_x, outline_y, color=self.outlinecol, zorder=1)

        # (supporting) towers
        left_tower_x = [
                self.xpos + 0.15 * self.width, 
                self.xpos + 0.15 * self.width,
                self.xpos + 0.05 * self.width
        ]
        right_tower_x = [
                self.xpos + 0.85 * self.width, 
                self.xpos + 0.85 * self.width,
                self.xpos + 0.95 * self.width
        ]
        tower_y = [
                self.ypos, 
                self.ypos + 0.6 * self.height,
                self.ypos
        ]
        p.plot(left_tower_x, tower_y, color=self.towercol, linewidth=1, zorder=2)
        p.plot(right_tower_x, tower_y, color=self.towercol, linewidth=1, zorder=2)

        # capsule's vertical position and calculate oscillation (displacement) about the top of the towers (neutral position)
        centre_y = self.ypos + 0.6 * self.height    # centred about top of each tower
        displacement = self.amplitude * np.exp(-self.damping * self.time) * np.cos(self.omega * self.time)
        capsule_y = centre_y - displacement

        # keep the capsule to a restricted height range (15% to 95%)
        capsule_y = np.clip(capsule_y, self.ypos + 0.15 * self.height, self.ypos + 0.95 * self.height)

        # plot the elsatic bands/ropes
        band_connect_y = self.ypos + 0.6 * self.height
        left_band_x = [
            self.xpos + 0.15 * self.width,
            self.xpos + 0.5 * self.width
        ]
        left_band_y = [
            band_connect_y, 
            capsule_y
        ]
        right_band_x = [
            self.xpos + 0.85 * self.width, 
            self.xpos + 0.5 * self.width
        ]
        right_band_y = [
            band_connect_y,
            capsule_y
        ]
        p.plot(left_band_x, left_band_y, color=self.bandcol, linewidth=2, zorder=3)
        p.plot(right_band_x, right_band_y, color=self.bandcol, linewidth=2, zorder=3)

        # plot the capsule/ride
        ax = p.gca()
        capsule_radius = 0.08 * self.width
        capsule = patches.Circle(
            (self.xpos + 0.5 * self.width, capsule_y),
            capsule_radius,
            color=self.capsulecol,
            ec="black",
            zorder=4
        )
        ax.add_patch(capsule)

    def step_change(self):
        # increase the time variable
        self.time += self.dt
