import os
import deeplabcut as dlc

task = "first_test"  # Enter the name of your experiment Task
experimenter = "Mate"  # Enter the name of the experimenter
video = [
    "./test_vids/male_strong_2nd_vid_short_length.mp4"
]  # Enter the paths of your videos OR FOLDER you want to grab frames from.
path_config_file = dlc.create_new_project(task, experimenter, video, copy_videos=True)

print("asdf")
