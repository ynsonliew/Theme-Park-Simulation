'''
    Name: Ynson Liew
    ID: 23151583

    testPatrons1Class.py - class file of patrons (based on older file) to test testPatrons1.py
'''

# --------------------
# import packages and classes
# --------------------

import random
import matplotlib.pyplot as plt

class Patron():
    '''
        Patron - represents a single visitor to the theme park.
            Attributes:
            - name:             Patron's name (string)
            - xpos, ypos:       Patron's current position (float)
            - colour:           Representation on the plot, based on Patron's first letter of name
            - state:            'roaming', 'queuing', or 'riding'
            - rides_to_visit:   Number of rides the patron plans to go onto (2)
            - rides_visited:    Counter checking how many rides each patron has completed
    '''

    def __init__(self, name, xpos, ypos):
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
        self.state = "roaming"          # always begins in roaming
        self.rides_to_visit = 2         # if random, /random.choice([2, 3, 4])/
        self.rides_visited = 0          # initially has not rode anything yet

    def plot_me(self, p):
        '''
            plot_me - plots the Patron on the theme park. Represented as a dot/scatter point.
        '''

        p.scatter(self.xpos, self.ypos, color=self.colour, s=30)            # plots the Patron (note to self: needs /zorder=/)
        p.text(self.xpos + 0.5, self.ypos + 0.5, self.name[0], fontsize=7)  # labels Patron's first name (note to self: needs /zorder=/)
    
    def step_change(self):
        '''
            step_change - updates the Patron's behaviour each timestep.
        '''
        if self.state == "roaming":
            # code to move across the theme park
            pass
        elif self.state == "queuing":
            # wait for the ride
            pass
        elif self.state == "riding":
            # remain stationary and disapear while on ride
            pass
