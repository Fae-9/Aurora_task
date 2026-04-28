#!/usr/bin/env python3
"""Two-wheel (v, ω) model: forward, turn, backward, drive_to_pose with dotted tire traces."""

from __future__ import annotations # a class that explains a code before it runs completely

import math #importing of  mathematical features
import os #allows communication between the code and the operating system

import matplotlib.pyplot as plt

import AuroraMR as amr #importing the AuroraMR library

os.environ.setdefault("MPLBACKEND", "Agg") #conttrols the softwares environmet 

p0 = amr.pose(0.0, 0.0, 0.0) #sets the origin position and direction in the world frame
params = amr.TwoWheelParams(track_width=0.45, max_linear_speed=1.2, max_angular_speed=1.5) #gives the robot the values for the speed and track width
session = amr.MotionSession.create(p0, amr.KinematicsModel.TWO_WHEEL, dt=0.015, unicycle=params) # creates an interval of 0.015 between the wheels

session.forward(1.5, 0.6)#makes the robot move forward with 1.5m and 0.6m/s
session.turn_left(math.pi / 2, 1.0)#the robot turns left with an angle of 90 degrees and speed of 1.0m/s
session.forward(1.0, 0.6) #robot moves forward with 1.0m and 0.6m/s
session.backward(0.5, 0.4) #reverse back with 0.5m and 0.4 m/s
goal = amr.pose(0.5, 2.0, math.pi / 6)# the target  set for the robot 
session.drive_to_pose(goal, linear_speed=0.7, angular_speed=1.2, position_tol=0.08, angle_tol=0.08) #commands the robot to drive to goal that was set

fig, ax = plt.subplots(figsize=(8, 8))#sets the figure for the picture as 8 by 8
amr.plot_motion(session, ax=ax, show=False) #commands the simulation tab not to show
fig.savefig(os.path.join(os.path.dirname(__file__), "motion_two_wheel_demo.png"), dpi=150) #saves the picture
print("Saved motion_two_wheel_demo.png, final pose:", session.pose)# shows that the immage has been saved
