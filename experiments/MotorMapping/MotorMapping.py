"""
GNU General Public License v3.0

Copyright (c) 2026 Lora Fanda
This program is free software: you can redistribute it and/or modify it under
the terms of the GNU General Public License, version 3.
See LICENSE file in the project root for full license information.
"""
import os
import time
import numpy as np
import serial
from psychopy import visual, core, event, gui


import sys
from pathlib import Path

def get_base_dir() -> Path:
    """
    Base directory for resources:
    - normal run: folder containing this .py
    - PyInstaller onefile: the temporary _MEIPASS folder
    """
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent

BASE_DIR = get_base_dir()
RESULTS_DIR = BASE_DIR / "Results"
IMAGES_DIR  = BASE_DIR / "images"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)



# Define block configuration
blocks = [
    ("Hand Movement (Left)", [3.1, 3.2, 3.3, 3.4], 3),
    ("Hand Movement (Right)", [3.1, 3.2, 3.3, 3.4], 3),
    ("Foot Movement (Left)", [3.1, 3.2, 3.3, 3.4], 3),
    ("Foot Movement (Right)", [3.1, 3.2, 3.3, 3.4], 3),
    ("Mouth Movement", [3.1, 3.2, 3.3, 3.4], 3),
]

# Write trial data to a file  
def write_to_file(file_name, data):
    with open(file_name, "a") as file:
        file.write("\t".join(map(str, data)) + "\n")

# Run a single trial
# 10112026 LF start change4 R2-BIDS-support change15 PAPER-2.4
# def run_trial(win, fix_black, fix_green, rectangle, baseline_durations, stim_durations, trial_number, block_name, file_name, serial_port):
def onetrial(win, fix_black, fix_green, rectangle, baseline_durations, stim_durations, trial_number, block_name, file_name, serial_port, start_tic=0):
# 10112026 LF end change4 R2-BIDS-support change15 PAPER-2.4

    if 'q' in event.getKeys(): core.quit()
    
    # 10112026 LF start change16 R2-BIDS-timestamp
    trial_tic = core.getTime()
    # 08122026 LF start change17 R2-BIDS-timestamp
    acq_time = time.strftime("%Y-%m-%dT%H:%M:%S")
    # 08122026 LF end change17 R2-BIDS-timestamp
    # 10112026 LF end change16 R2-BIDS-timestamp
    # Baseline phase
    baseline_duration = np.random.choice(baseline_durations)
    fix_black.draw()
    win.callOnFlip(serial_port.write, bytes(bytearray([7]))) if serial_port else None

    win.flip()

    core.wait(baseline_duration)

    # Stimuli phase (3 seconds)
    stim_duration = int(stim_durations)
    print("Trial number: " + str(trial_number) + "   Block name: "+str(block_name))  # Fixed 3 seconds for stimuli
    fix_green.draw()
    rectangle.draw()  # Draw the black circle in the top-left corner
    win.callOnFlip(serial_port.write, bytes(bytearray([7]))) if serial_port else None
    win.flip()
    # 10112026 LF start change4 R2-BIDS-support
    onset = core.getTime() - start_tic
    # 10112026 LF end change4 R2-BIDS-support
    core.wait(stim_duration)

    # Record trial data
    # 10112026 LF start change4 R2-BIDS-support change16 R2-BIDS-timestamp
    # trial_data = [block_name, trial_number, baseline_duration, stim_duration]
    trial_data = [onset, stim_duration, block_name, trial_number, baseline_duration, core.getTime() - trial_tic, acq_time]
    # 10112026 LF end change4 R2-BIDS-support change16 R2-BIDS-timestamp
    write_to_file(file_name, trial_data)

# Run the motor mapping experiment
# 10112026 LF start change15 PAPER-2.4
# def run_motor_mapping(serial_port, experiment_settings):
def run_experiment(serial_port, experiment_settings):
# 10112026 LF end change15 PAPER-2.4
    # Initialize display window
    # 10112026 LF start change12 PAPER-2.4
    # win_size=[1920, 1080]
    win_size = display_settings["Resolution"]
    # 10112026 LF end change12 PAPER-2.4
    win = visual.Window(size=win_size, color="white", units="pix", fullscr=True, screen=display_settings["Screen"])  # Full screen mode
    fix_black = visual.TextStim(win, text="+", color="black", height=50)
    fix_green = visual.TextStim(win, text="+", color="green", height=50)
    # Create a black circle stimulus for the top-left corner
    # black_circle = visual.Circle(win, radius=40, fillColor='black', lineColor='black', pos=(-win.size[0]/2 + 40, win.size[1]/2 - 40))  # Adjust position for top-left corner
    rectangle = visual.Rect(
        win=win,
        width=70,
        height=140,
        fillColor="black",
        lineColor="black",
        pos=[-1 * win.size[0] / 2 + 50 / 2,
            win.size[1] / 2 - 100 / 2],
        units="pix"
    )
    
    # four black circles, 0.5 seconds appart
    for i in range(4):
        win.callOnFlip(serial_port.write, bytes(bytearray([1]))) if serial_port else None
        win.flip()
        core.wait(0.5)
        rectangle.draw()  # Draw the black circle in the top-left corner
        win.callOnFlip(serial_port.write, bytes(bytearray([2]))) if serial_port else None
        win.flip()
        core.wait(0.5)
   
    # Output file
    timestamp = time.strftime("%Y%m%d-%H%M%S")

    subject_id = subject_info["Subject ID"]
    # 10112026 LF start change1 R2-BIDS-filename
    # file_name = str(RESULTS_DIR / f"sub-{subject_id}_task-motormapping_datetime-{timestamp}.tsv")
    run = 1
    while (RESULTS_DIR / f"sub-{subject_id}_task-motormapping_run-{run}_events.tsv").is_file():
        run = run + 1
    file_name = str(RESULTS_DIR / f"sub-{subject_id}_task-motormapping_run-{run}_events.tsv")
    # 10112026 LF end change1 R2-BIDS-filename



    with open(file_name, "w") as file:
        # 10112026 LF start change4 R2-BIDS-support change16 R2-BIDS-timestamp
        # file.write("Block\tTrial\tBaselineDuration\tStimuliDuration\n")
        file.write("onset\tduration\ttrial_type\ttrial\tbaseline_duration\ttrial_duration\tacq_time\n")
        # 10112026 LF end change4 R2-BIDS-support change16 R2-BIDS-timestamp
    
    # Experiment Introduction
    intro_text = f"Welcome to the Motor Mapping Experiment\n\n"
    intro_text += f"Subject ID: {subject_info['Subject ID']}\n"
    intro_text += f"Trigger Type: {subject_info['Trigger Type']}\n"
    intro_text += f"Total Blocks: {len(blocks)}\n\n"
    intro_text += f"Press the space key to begin the experiment."
    
    # Display introduction
    intro_stim = visual.TextStim(win, text=intro_text, color="black", height=30)
    intro_stim.draw()
    win.flip()
    # Before intro wait loop
    event.clearEvents()
    waiting = True
    while waiting:
        keys = event.getKeys()
        if 'space' in keys: waiting = False
        if 'q' in keys: core.quit()
        core.wait(0.01)

    # 10112026 LF start change4 R2-BIDS-support
    start_tic = core.getTime()
    # 10112026 LF end change4 R2-BIDS-support

    # Run experiment blocks
    for block_name, baseline_durations, stim_durations in blocks:
        if not experiment_settings[block_name]["Run"]:
            continue  # Skip the block if it is unchecked
               
        # Display block instructions
        instructions = visual.TextStim(win, text=f"Starting block: {block_name}\n\nRepeat the movement while + is green", color="black", height=30)
        instructions_image = visual.ImageStim(win, image=str(IMAGES_DIR / f"{block_name[0:4]}.png"),size=(300, 300),pos=(0, -250))
        instructions.draw()
        instructions_image.draw()
        win.flip()

        # Wait for "space" response before starting block
        waiting = True
        while waiting == True:
            keys = event.getKeys()
            if 'space' in keys: waiting = False
            if 'q' in event.getKeys(): core.quit()

        # Run trials for the block based on the number of trials provided in experiment_settings
        num_trials = experiment_settings.get(block_name, {}).get("Number of Trials")
        for trial_number in range(1, num_trials + 1):  # Variable number of trials per block
            # 10112026 LF start change4 R2-BIDS-support change15 PAPER-2.4
            # run_trial(win, fix_black, fix_green, rectangle, baseline_durations, stim_durations, trial_number, block_name, file_name, serial_port)
            onetrial(win, fix_black, fix_green, rectangle, baseline_durations, stim_durations, trial_number, block_name, file_name, serial_port, start_tic)
            # 10112026 LF end change4 R2-BIDS-support change15 PAPER-2.4

    # End of experiment
    goodbye_message = visual.TextStim(win, text="Thank you for participating! \nFile name: \n"+file_name, color="black", height=40)
    goodbye_message.draw()
    win.flip()
    core.wait(3)
    win.close()

# Initialize the serial connection
def initialize_serial(portname='0'):
    # Initialize the serial port for triggering
    try:
        port = serial.Serial(portname, 9600, timeout=5)  # Adjust the port name as necessary
        print("Serial connection established.")
        return port
    except serial.SerialException as e:
        print(f"Error connecting to serial port: {e}")
        return None

# GUI initialization
# 10112026 LF start change15 PAPER-2.4
# def initialize_gui():
def initialize_experiment():
# 10112026 LF end change15 PAPER-2.4
    dialog = gui.Dlg(title="Motor Mapping Experiment Initialization")
    dialog.addText("Subject Information", color="blue")
    dialog.addField("Subject ID:", 'Test')
    # 10112026 LF start change12 PAPER-parallel
    # dialog.addField("Trigger Type:", choices=["Photodiode", "Serial", "Parallel"])
    dialog.addField("Trigger Type:", choices=["Photodiode", "Serial"])
    # 10112026 LF end change12 PAPER-parallel
    dialog.addField("Choose serial port (if applicable):", 'COM?')
    
    dialog.addText("Choose experiments to run:", color="green")
    dialog.addField("Hand Movement (Left)", initial=True)
    dialog.addField("Hand Movement (Right)", initial=True)
    dialog.addField("Foot Movement (Left)", initial=True)
    dialog.addField("Foot Movement (Right)", initial=True)
    dialog.addField("Mouth Movement", initial=True)
    dialog.addField("Number of trials", '30')
    
    dialog.addText("Display Settings", color="red")
    dialog.addField("Choose screen:", choices=[0, 1, 2])
    dialog.addField("Display resolution:", choices=[[1920, 1080], [1280, 1024], [800, 600]])
    
    dialog.show()
    
    if dialog.OK:
        data = dialog.data
        
        subject_info = {
            "Subject ID": data[0],
            "Trigger Type": data[1],
            "Serial Port": data[2] if data[1] == "Serial" else None
        }

        experiment_settings = {
            "Hand Movement (Left)": {"Run": data[3], "Number of Trials": int(data[8])},
            "Hand Movement (Right)": {"Run": data[4], "Number of Trials": int(data[8])},
            "Foot Movement (Left)": {"Run": data[5], "Number of Trials": int(data[8])},
            "Foot Movement (Right)": {"Run": data[6], "Number of Trials": int(data[8])},
            "Mouth Movement": {"Run": data[7], "Number of Trials": int(data[8])},
        }

        display_settings = {
            "Screen": data[-2],
            "Resolution": data[-1]
        }
        
        return subject_info, experiment_settings, display_settings
    else:
        return None, None, None

# Main execution
if __name__ == "__main__":


    # 10112026 LF start change15 PAPER-2.4
    # subject_info, experiment_settings, display_settings = initialize_gui()
    subject_info, experiment_settings, display_settings = initialize_experiment()
    # 10112026 LF end change15 PAPER-2.4
    
    if not subject_info:
        core.quit()

    # Initialize serial port if required
    serial_port = None
    if subject_info["Trigger Type"] == "Serial":
        serial_port = initialize_serial(subject_info["Serial Port"])

    if serial_port is None and subject_info["Trigger Type"] == "Serial":
        print("Failed to initialize serial port. Exiting experiment.")
        core.quit()

    # Run the motor mapping experiment
    # 10112026 LF start change15 PAPER-2.4
    # run_motor_mapping(serial_port, experiment_settings)
    run_experiment(serial_port, experiment_settings)
    # 10112026 LF end change15 PAPER-2.4

    # Close the serial connection after the experiment
    if serial_port:
        serial_port.close()