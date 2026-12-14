<img width="238" height="204" alt="image" src="https://github.com/user-attachments/assets/be44cf8d-0dcb-44d1-b873-ee1f7a28f111" />


# FBM Toolkit Experiments  

Experiments for the Human Neuron Lab (HNL) are in the "experiments" folder. All relevand documents will be in the "docs" folder.

**Contact**  
Pierre Megevand – pierre.megevand@unige.ch  
Lora Fanda – lorafanda7@gmail.com  


## 1. Demo Video
[▶️ Click to watch/download](docs/Demo_Video.mp4)


## 2. How to Run an Experiment  

0. Connect the **photodiode** to the acquisition system and attach it to the **top-left corner** of the experiment laptop. 
1. Navigate to the corresponding experiment folder under `experiments/`.  
2. Double-click the executable file:  
   - **Category Localizer:** `FBM-CategoryLocalizer***.exe`  
   - **Language Mapping:** `FBM-LanguageMapping***.exe`  
   - **Motor Mapping:** `FBM-MotorMapping***.exe`  
3. A command window will open. The experiment starts after a few seconds.  
4. Fill in the required fields in the pop-up window and press **OK**. If you would like to add serial digital event triggers, select "use serial triggers?: yes" in the initialization window before pressing "OK".
5. Run the experiment until completion.  
6. Verify the behavioral output in the experiment’s `Results/` folder.  

## 3. Setup Guidelines and Setup Time  
 
**Offline setup: 5 to 10 minutes**  
No software prerequisites and no programming needed.
 
1. Download the latest release on a Windows laptop (see section 6).  
2. Place each executable inside the corresponding experiment folder.  
3. Add the picture naming stimuli (see section 5).  
4. Double-click the executable, fill in the pop-up window and run a short test.  
 
**Setup in the patient room**  
This can vary by center, as equipment and clinical recordings can vary. In our clinical setup:
 
1. Connect the **photodiode/serial cable** to the laptop and the clinical data acquisition system (1-5 minutes, depending on if channels need to be added to the montage or not).  
2. Place the experiment laptop in front of the patient and start a new recording in the clinical system (1-2 minutes).  
3. Once the patient completes the experiment, unplug everything and resume the clinical recordings (1-5 minutes, depending on if the montage needs to be put back and the research data labeled).  


## 4. How to Add or Replace Stimuli  
 
- Stimulus presentation timing and the experimental procedure are fixed. Stimuli can be replaced **as long as file format and folder structure are preserved**.  
- Stimuli languages can be added for Language Mapping as easily as creating respective folders for reading_completion_*** and auditory_naming_***, where *** is the chosen language 3 letter code (i.e. ALB for Albanian, GRE for Greek, etc)
- Stimulus duration and timing are unaffected by file replacement.  
- Supported stimulus formats: `.wav`, `.txt`, `.png`.
 
**Example**  
To replace the German auditory stimulus `06_CHAT.wav`, create a new `.wav` file and save it using the **exact same filename** inside the corresponding language folder.
 
 
## 5.1 Picture Naming Stimuli (not included)  
 
- The picture naming task uses the **Snodgrass and Vanderwart (1980)** pictures.  
- These pictures are copyrighted, so they are **not included** in this toolbox.  
- You can find them here, as long as you have access to the copyrighted material: https://psycnet.apa.org/fulltext/1981-06756-001.pdf  
- Save them as `.png` files inside `experiments/LanguageMapping/picture_naming/`.  
- Name each file `<number>_<name>.png`.  

**Example**  
`100_frog.png`

## 5.2 Natural Sounds for the Auditory Category Localizer (not included)

- The auditory category localizer uses the **165 natural sounds** from Norman-Haignere et al. (2015).
- These sounds are **not included** in this toolbox.
- You can download them here: https://mcdermottlab.mit.edu/svnh/Natural-Sound/Stimuli.html
- Save the `.wav` files inside `experiments/CategoryLocalizer/Audio/AudCatLoc_natsounds165/wav/`.
 
 
## 6. Downloads (Windows)
 
Latest release of the FBM experiment suite include:
 
- Language Mapping  
- Category Localizer  
- Motor Mapping  
 
You can find them at:
➡️ https://github.com/HumanNeuronLab/FBM_Experiments/releases/latest
 
Each executable must be placed inside the corresponding experiment folder for the tool to function correctly.
```
experiments/
├─ LanguageMapping/
│  ├─ FBM-LanguageMapping-v#.#.#.exe
│  └─ ...
├─ CategoryLocalizer/
│  ├─ Audio
│  ├─ Visual
|  ├─ FBM-CategoryLocalizer-v#.#.#.exe
│  └─ ...
├─ MotorMapping/
│  ├─ FBM-MotorMapping-v#.#.#.exe
│  └─ ...
```
 
Executables were built on Windows 10 with Python 3.6.8, PsychoPy 2021.1.3 and PyInstaller 4.2 (see `docs/requirements.txt`).
 
 
## 7. Output Files  
 
Each run saves one behavioral file in the experiment’s `Results/` folder:
 
`sub-<ID>_task-<task>_run-<n>_events.tsv`
 
- `<task>` is `LanguageMapping***` (where *** is the language code), `CategoryLocalizerVisual`, `CategoryLocalizerAudio` or `motormapping`.  
- `<n>` goes up by one with every new run, so files are never overwritten.  
 
**Example**  
`sub-01_task-LanguageMappingFRE_run-1_events.tsv`
 
**Language Mapping and Category Localizer columns**
 
- `onset`: stimulus onset, in seconds from the start of the task.  
- `duration`: stimulus duration in seconds.  
- `trial_type`: `go` for Language Mapping. For the Category Localizer, `go` for repeated stimuli and `no_go` for the rest.  
- `category`: task block (Language Mapping) or stimulus category (Category Localizer).  
- `exemplar`: stimulus number.  
- `response_type`: `correct` or `wrong` (Language Mapping); `hit`, `miss`, `correct_rejection` or `false_alarm` (Category Localizer).  
- `response_time`: seconds from the "?" to the experimenter’s key press (Language Mapping), or seconds from stimulus onset to the key press (Category Localizer, 0 if no key press).  
- `trial_duration`: duration of the whole trial in seconds (baseline + stimulus + response for Language Mapping, baseline + stimulus for the Category Localizer).  
- `acq_time`: date and time of the trial (YYYY-MM-DDThh:mm:ss).  
 
**Motor Mapping columns**
 
- `onset`: movement cue onset, in seconds from the start of the task.  
- `duration`: movement cue duration in seconds.  
- `trial_type`: movement block (i.e. `Hand Movement (Left)`).  
- `trial`: trial number within the block.  
- `baseline_duration`: baseline duration in seconds.  
- `trial_duration`: duration of the whole trial in seconds (baseline + movement).  
- `acq_time`: date and time of the trial (YYYY-MM-DDThh:mm:ss).  
 
**Keep in mind**  
- `onset` is counted from the start of the task on the experiment laptop. Use the **photodiode** signal or the serial triggers to align the events with the iEEG recording.  
- The `events.json` file is optional in BIDS and is not created by the toolbox.  
 
 
## 8. Photodiode and Serial Triggers  
 
**Photodiode**  
- A black rectangle appears in the **top-left corner** of the screen during each stimulus or movement cue.  
- The Category Localizer and Motor Mapping also flash the rectangle a few times at the start of the experiment (and at the end for the Category Localizer).  
 
**Serial trigger codes**
 
- **Language Mapping:** `1` picture, `2` audio, `3` sentence, `10` "?" (response).  
- **Category Localizer:** `1` visual stimulus, `2` audio stimulus, `10` fixation (stimulus offset), `11` repeated stimulus.  
- **Motor Mapping:** `1` and `2` for the start flashes, `7` for baseline and for movement cue.  
 
 
## 9. License  
 
- The source code and the executables are under the **GNU General Public License v3.0** (see `LICENSE`).  
- The executables include PsychoPy, which is also under GPLv3.  
