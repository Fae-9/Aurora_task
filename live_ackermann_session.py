#!/usr/bin/env python3
"""Ackermann motion built in code, then played live at 0.5× speed with logging.

Shows the same parameters as :func:`amr.play_motion_by_kind` but with a custom path.

Run::

    PYTHONPATH=. python examples/live_ackermann_session.py

Optional: append logs to a file by setting ``LOG_PATH`` below.
"""

from __future__ import annotations #a library that that reads the code before it runs completely

import math #imports the library for mathematical annotations
import sys #imports the system

import AuroraMR as amr

# Set to a path string to tee logs to a file, or None for stdout only
LOG_PATH: str | None = None


def main() -> None: #defines the code for the robot
    params = amr.AckermannParams(#sets the attribute for the class object
        wheelbase=1.65,
        track_width=0.57,
        max_steering_angle=0.8,
        max_speed=100,
    )
    session = amr.MotionSession.create( # setting the simullation environment
        amr.pose(0.0, 0.0, math.pi/2),#sets the initial position and direction 
        amr.KinematicsModel.ACKERMANN,#commands the ackerman to use the car steering way
        dt=0.01,#sets the simulation time interval
        ackermann=params,
    )#setting the methods for the class object
    session.forward(1.5, 0.7)
    target_angle = math.radians(30)
    steps = 8
    target_angle_steps= target_angle / steps
    session.turn_left(target_angle_steps, 0.75)
    session.forward(1.2, 0.45)

    log_stream = open(LOG_PATH, "w", encoding="utf-8") if LOG_PATH else None #setting a path to save the code 
    try:#sets 

        class Tee:#a class to set out to two paths at once
            def __init__(self, *streams: object) -> None:#takes in multiple files
                self.streams = streams#attaches a variable 

            def write(self, data: str) -> None:#defining the data output
                for s in self.streams:#sends the code to every output given
                    s.write(data)#writes the data 
                    s.flush()#ensures that all the data is written

            def flush(self) -> None:
                for s in self.streams:
                    s.flush()

        out: object = Tee(sys.stdout, log_stream) if log_stream else sys.stdout#

        opts = amr.PlaybackLogOptions(#configures the looks of the simulation
            enabled=True,
            every_n_frames=8,
            detailed_block=True,
            include_velocity=True,
            file=out,  # type: ignore[arg-type]
        )

        amr.play_motion(#activates the animation 
            session,
            interval_ms=30,
            playback_speed=0.5,
            title="Ackermann (custom path)",
            show=True,
            log_options=opts,
        )
    finally:#runs the following lines
        if log_stream is not None:# checking if there is a file
            log_stream.close()#closes the file


if __name__ == "__main__":
    main()
