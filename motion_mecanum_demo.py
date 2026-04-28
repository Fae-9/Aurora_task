#!/usr/bin/env python3
"""Mecanum X-config: omnidirectional motion and four wheel traces (FL, FR, RL, RR)."""

from __future__ import annotations # from feature (annotation) we import module(future)

import math# importing of the mathematimatical feauture library
import os #importing of  the os (allows comunication between the code and the os)module

import matplotlib.pyplot as plt #importing the module that allow creation of animation and co

import AuroraMR as amr # imports the AuroraMR (tracking module)

os.environ.setdefault("MPLBACKEND", "Agg") # indicate that the os environment defines the rendering backendb  
params = amr.MecanumParams(half_length_y=0.28, half_width_x=0.22, max_wheel_speed=2.5) #indicating an attribute as a variable
#from Motionsession creating an object.
session = amr.MotionSession.create( 
    amr.pose(0.0, 0.0, 0.0), #setting the initial position and direction of the mecanum in the world frame 
    amr.KinematicsModel.MECANUM, # classifing the object kind
    dt=0.04, #indicating the time interval
    mecanum=params, #giving the Mecanum the attribute 
)

session.forward(1.0, 0.7) #prompting the Mecanum to go forward with the 1.0m and 0.7m/s
session.strafe_right(0.8, 0.6) #prompting the Mecanum to move sideways without changing postion
session.turn_left(math.pi / 3, 1.0)#to turn left with the angle of 60 degrees and 1.0  
session.mecanum_drive_wheels(0.5, -0.2, 0.0, 0.8, duration=1.0) #setting the speed of the wheels at the time of  1.0s

goal = amr.pose(1.5, 0.5, math.pi / 6) # the target given to the Mecanum 
session.drive_to_pose(goal, linear_speed=0.6, angular_speed=1.0, position_tol=0.1, angle_tol=0.12) # a command for the Mecanum to go the the goal with the linear speed, angular speed, position and angular

#fig, ax = plt.subplots(figsize=(8, 8)) #this sets the figure size to 8 by 8 
#amr.plot_motion(session, ax=ax, show=True)# this  command is set to show the mecanum live  
#fig.savefig(os.path.join(os.path.dirname(__file__), "motion_mecanum_demo.png"), dpi=150)
#print("Saved motion_mecanum_demo.png") #this command is to save the mecanum as a picture
amr.play_motion(session, interval_ms=20, log=True, log_every_n_frames=10, show=True)# shows the animatition page of the robot