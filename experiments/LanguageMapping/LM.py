"""
GNU General Public License v3.0

Copyright (c) 2026 Lora Fanda
This program is free software: you can redistribute it and/or modify it under
the terms of the GNU General Public License, version 3.
See LICENSE file in the project root for full license information.
"""
import os
import glob
import time
import codecs
import numpy as np
import serial
import psychopy
from datetime import datetime
import psychtoolbox as ptb

# Set preferences
psychopy.prefs.hardware['audioLib'] = ['sounddevice','PTB','pyo', 'pygame']
from psychopy import visual, core, event, gui, sound

Center = [0,0]
BaseTime=[1.1,1.2,1.3,1.4]
CueTime=[1] # Official
ResponseTime=[2] # Official

Timing=[BaseTime,CueTime,ResponseTime]
now=datetime.now()
timestamp = str(now.hour)+'h'+str(now.minute)+'m'+str(now.second)+'s'
now="-".join([str(now.day),str(now.month),str(now.year)])

Exp=True
folder_path = os.path.dirname(os.path.abspath(__file__))
Respath= os.path.join(folder_path,'Results')
ExperimentType='1'
# choose_experiment = ['Picture Naming','Auditory Definition','Sentence Completion']

choose_language=[]
'''
# Define global constants and variables
CENTER = [0, 0]
BASE_TIME = [1.1, 1.2, 1.3, 1.4]
CUE_TIME = [1]
RESPONSE_TIME = [2]
TIMING = [BASE_TIME, CUE_TIME, RESPONSE_TIME]
FOLDER_PATH = os.path.dirname(os.path.abspath(__file__))
RES_PATH = os.path.join(FOLDER_PATH, 'Results')
CHOOSE_EXPERIMENT = ['Picture Naming', 'Auditory Definition', 'Sentence Completion', 'Motor Tasks']
CHOOSE_LANGUAGE = [filename[-3:] for filename in glob.glob(os.path.join(FOLDER_PATH, 'auditory_*'))]
'''

for filename in glob.glob(os.path.join(folder_path,'auditory_*')): #assuming gif
    choose_language.append(filename[-3:])

def onetrial(mywin,Stim,fix,Timing,FileName,TrialNumber,BlockNumber,isImage=False,isText=False,isSound=False):
    # Exit=onetrial(mywin,s,fix,Timing,FileName,n+1)

    quitnow=False
    # 10112026 LF start change6 R2-Clock
    # tic=time.time()
    tic=core.getTime()
    # 10112026 LF end change6 R2-Clock
    # 10112026 LF start change16 R2-BIDS-timestamp
    trial_tic = tic
    # 08122026 LF start change17 R2-BIDS-timestamp
    acq_time = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
    # 08122026 LF end change17 R2-BIDS-timestamp
    # 10112026 LF end change16 R2-BIDS-timestamp
    event.clearEvents(eventType=None)
    # if isSound==True: Sound = sound.Sound(Stim) 
    if isSound==True: Sound = sound_cache[Stim]    
    if isText==False:
        BlockName = os.path.basename(os.path.dirname(Stim))
        StimNameTemp = os.path.splitext(os.path.basename(Stim))[0]
        StimNumber, StimName = StimNameTemp.split('_')
    else:
        BlockName = 'reading_completion'
        StimNumber, StimSentence, StimName = Stim.split('_')
    
    # 0: Define time durations base, cue and response
    np.random.shuffle(Timing[0])
    BaseTime= Timing[0][0]
    CueTime=Timing[1][0] # Cue is always only the first value
    ResponseTime=Timing[2][0]
    
    ## 1: BASELINE
    # circle_gray.draw()
    fix.draw()
    mywin.flip()
    # 10112026 LF start change6 R2-Clock
    # el1=time.time()-tic
    el1=core.getTime()-tic
    # 10112026 LF end change6 R2-Clock
    core.wait(BaseTime-el1)
    # 10112026 LF start change6 R2-Clock
    # print('¦--- Baseline (fix) duration: '+ str(time.time()-tic)[0:7] + '   right: '+ str(BaseTime))
    print('¦--- Baseline (fix) duration: '+ str(core.getTime()-tic)[0:7] + '   right: '+ str(BaseTime))
    # 10112026 LF end change6 R2-Clock

    ## 2: CUE
    # 10112026 LF start change6 R2-Clock
    # tic=time.time()
    tic=core.getTime()
    # 10112026 LF end change6 R2-Clock
    # 11122026 LF start change21 R2-Clock
    # onset_tic = tic - start_tic
    # 11122026 LF end change21 R2-Clock
    mywin.frameIntervals = []
    mywin.recordFrameIntervals = True
    if isImage: # if image
        # StimVisual=visual.SimpleImageStim(win=mywin,image=Stim)
        StimVisual = image_cache[Stim]
        StimVisual.draw()
        rectangle.draw()
        mywin.callOnFlip(port.write, bytes(bytearray([1]))) if WithTriggers == 'Yes' else None
        # 11122026 LF start change21 R2-Clock
        # mywin.flip()
        onset_flip = mywin.flip()
        # 11122026 LF end change21 R2-Clock
        core.wait(1)

    elif isText:
        # StimVisual=visual.TextStim(win=mywin,text="",color='black',height=50)
        # StimVisual.setText(text=StimSentence)
        StimVisual = text_cache[Stim]
        StimVisual.draw()
        rectangle.draw()
        mywin.callOnFlip(port.write, bytes(bytearray([3]))) if WithTriggers == 'Yes' else None
        # 11122026 LF start change21 R2-Clock
        # mywin.flip()
        onset_flip = mywin.flip()
        # 11122026 LF end change21 R2-Clock
        if Selected_language=="GER":
            CueTime=5.5
            core.wait(5.5)
        elif Selected_language=="FRE" or Selected_language=="ITA": 
            CueTime=4.0
            core.wait(4.0)
        else:
            CueTime=3.5
            core.wait(3.5)
    else:
        fix.draw() 
        rectangle.draw()
        mywin.callOnFlip(port.write, bytes(bytearray([2]))) if WithTriggers == 'Yes' else None
        next_flip = mywin.getFutureFlipTime(clock='ptb')
        Sound.play(when=next_flip)        
        # 11122026 LF start change21 R2-Clock
        # mywin.flip()
        onset_flip = mywin.flip()
        # 11122026 LF end change21 R2-Clock
        CueTime =Sound.getDuration()
        core.wait(Sound.getDuration())  
    # 11122026 LF start change21 R2-Clock
    onset_tic = onset_flip - start_tic
    # 11122026 LF end change21 R2-Clock
    # 10112026 LF start change6 R2-Clock
    # el2=time.time()-tic
    el2=core.getTime()-tic
    # 10112026 LF end change6 R2-Clock
    core.wait(CueTime-el2)
    # 10112026 LF start change6 R2-Clock
    # duration = time.time()-tic
    duration = core.getTime()-tic
    # 10112026 LF end change6 R2-Clock
    mywin.recordFrameIntervals = False
    print('¦--- Cue (stim) duration:    '+  str(duration)[0:7]+ '   right: '+ str(CueTime))

    ## 3: RESPONSE
    # 10112026 LF start change6 R2-Clock
    # tic=time.time()
    tic=core.getTime()
    # 10112026 LF end change6 R2-Clock
    ResponseText=visual.TextStim(win=mywin,text="",color='black',height=40)
    ResponseText.setText(text='?')
    ResponseText.draw()
    mywin.callOnFlip(port.write, bytes(bytearray([10]))) if WithTriggers == 'Yes' else None
    # 11122026 LF start change20 R2-Clock
    # mywin.flip()
    tic = mywin.flip()
    # 11122026 LF end change20 R2-Clock

    if len(event.getKeys(keyList='q'))>0 or len(event.getKeys(keyList='num_9'))>0:
        quitnow = True
    
    while True:
        if len(event.getKeys(keyList='space'))>0 or len(event.getKeys(keyList='num_4'))>0 or len(event.getKeys(keyList='103'))>0: #CORRECT
            # 10112026 LF start change6 R2-Clock change10 PAPER-2.4
            # [trial_type,response_type,ReactionTime,duration,ValidTrial]=['go',"correct",time.time()-tic,time.time(),1]
            [trial_type,response_type,ReactionTime,ValidTrial]=['go',"correct",core.getTime()-tic,1]
            # 10112026 LF end change6 R2-Clock change10 PAPER-2.4
            break        
        if len(event.getKeys(keyList='x'))>0 or len(event.getKeys(keyList='num_6'))>0: #WRONG ANSWER
            # 10112026 LF start change6 R2-Clock change10 PAPER-2.4
            # [trial_type,response_type,ReactionTime,duration,ValidTrial]=['go',"wrong",time.time()-tic,time.time(),0]
            [trial_type,response_type,ReactionTime,ValidTrial]=['go',"wrong",core.getTime()-tic,0]
            # 10112026 LF end change6 R2-Clock change10 PAPER-2.4
            break
        if len(event.getKeys(keyList='n'))>0 or len(event.getKeys(keyList='num_8'))>0: #NEXT BLOCK
            # 10112026 LF start change10 PAPER-2.4
            # [trial_type,response_type,ReactionTime,duration,ValidTrial,quitnow] = ["go","wrong", 0,0, 0,True]
            [trial_type,response_type,ReactionTime,ValidTrial,quitnow] = ["go","wrong", 0, 0,True]
            # 10112026 LF end change10 PAPER-2.4
            break
        if len(event.getKeys(keyList='q'))>0 or len(event.getKeys(keyList='num_9'))>0: #QUIT EXPERIMENT
            # 10112026 LF start change10 PAPER-2.4
            # [trial_type,response_type,ReactionTime,duration,ValidTrial,Exp,quitnow] = ["go","wrong",0,0,0 ,False,True]
            [trial_type,response_type,ReactionTime,ValidTrial,Exp,quitnow] = ["go","wrong",0,0 ,False,True]
            # 10112026 LF end change10 PAPER-2.4
            break

        # 10112026 LF start change10 PAPER-2.4
        # duration = time.time()-tic
        # ReactionTime = time.time()
        # 10112026 LF end change10 PAPER-2.4

    Resp=[ValidTrial,ReactionTime]
    print('¦----- ReactionTime: '+str(ReactionTime)[0:7])

    with open(FileName,"a") as FileData:
        ####################change on#####################################
        # 'onset,duration,trial_type,category,exemplar,response_type,response_time'
        # 10112026 LF start change16 R2-BIDS-timestamp
        # txt=[str(onset_tic)[0:10],str(duration)[0:7],trial_type,BlockName,StimNumber,response_type,str(Resp[1])]
        txt=[str(onset_tic)[0:10],str(duration)[0:7],trial_type,BlockName,StimNumber,response_type,str(Resp[1]),str(core.getTime()-trial_tic)[0:7],acq_time]
        # 10112026 LF end change16 R2-BIDS-timestamp
        # CategoryLocalizer,63,word,1664293981.9973466,0,0
        # txt=[str(BlockName),StimNumber,StimName,str(timeOfRepeat),str(Resp[0]),str(Resp[1])]
        #####################change off ####################################
        txt=[str(t) for t in txt]
        FileData.write("\t".join(txt))
        FileData.write('\n')
    return quitnow


# 10112026 LF start change15 PAPER-2.4
def initialize_experiment():
    global SbjNumber, Volume, PortName, WithTriggers, Selected_language, choice_screen, disp_size, FileName
    Exp = True
# 10112026 LF end change15 PAPER-2.4
    while True:
        DlgInit = gui.Dlg(title="Functional Brain Mapping Initialisation")    
        DlgInit.addText("Subject Info", color="Green")
        DlgInit.addField("Subject ID:")
        DlgInit.addText("Experiment Settings", color="red")
        DlgInit.addField("Volume (0-1): ",1)
        DlgInit.addField("PORT (COMX): ",'COM3')
        DlgInit.addField("Use serial triggers?: ",choices= ["No","Yes"])
        DlgInit.addField("Choose language: ",choices= choose_language)
        DlgInit.addField("Choose screen: ",choices= [0,1,2])
        DlgInit.addField("Display resolution: ",choices= [[1920,1080],[1800,800],[1280,1024]])
        DlgInit.show()
        InitialData = DlgInit.data
        if DlgInit.OK: # InitialData==['', '', 'M', 'R', 1,'COM9','No']:# Cancel if press
            SbjNumber = InitialData[0]
            Volume = InitialData[1]
            PortName = InitialData[2]
            WithTriggers = InitialData[3]
            Selected_language = InitialData[4]
            # Selected_experiment = InitialData[5]
            choice_screen = InitialData[5]
            # 10112026 LF start change1 R2-BIDS-filename
            # FileName='sub-'+SbjNumber+'_task-LanguageMapping_datetime-'+ now +'('+timestamp+')_language-'+Selected_language+'_events.tsv'
            run = 1
            while os.path.isfile(os.path.join(Respath,'sub-'+SbjNumber+'_task-LanguageMapping'+Selected_language+'_run-'+str(run)+'_events.tsv')):
                run = run + 1
            FileName='sub-'+SbjNumber+'_task-LanguageMapping'+Selected_language+'_run-'+str(run)+'_events.tsv'
            # 10112026 LF end change1 R2-BIDS-filename
            print(FileName)
            FileName=os.path.join(Respath,FileName)
            disp_size = InitialData[6]
            if os.path.isfile(FileName):
                DlgFile = gui.wx.MessageDialog(None,"File exist. Do you want to continue or define other parameters(yes) or overwrite file(no)",style=gui.wx.YES|gui.wx.NO|gui.wx.ICON_QUESTION)
                Resp = DlgFile.ShowModal()

                if Resp == gui.wx.ID_YES:
                    # continue
                    pass
                elif Resp == gui.wx.ID_NO:
                    # overwrite
                    with open(FileName, 'w') as FileData:
                        # 10112026 LF start change3 R2-BIDS-support
                        # FileData.write('SubjectNumber : ' + SbjNumber + '\n')
                        # 10112026 LF end change3 R2-BIDS-support
                        # 10112026 LF start change16 R2-BIDS-timestamp
                        # FileData.write('onset\tduration\ttrial_type\tcategory\texemplar\tresponse_type\tresponse_time\n')
                        FileData.write('onset\tduration\ttrial_type\tcategory\texemplar\tresponse_type\tresponse_time\ttrial_duration\tacq_time\n')
                        # 10112026 LF end change16 R2-BIDS-timestamp
            else:
                with open(FileName,'w') as FileData:
                    # 10112026 LF start change3 R2-BIDS-support
                    # FileData.write('SubjectNumber : '+SbjNumber+'\n')
                    # 10112026 LF end change3 R2-BIDS-support
                    ######################change on #################################
                    # 10112026 LF start change16 R2-BIDS-timestamp
                    # FileData.write('onset\tduration\ttrial_type\tcategory\texemplar\tresponse_type\tresponse_time')
                    FileData.write('onset\tduration\ttrial_type\tcategory\texemplar\tresponse_type\tresponse_time\ttrial_duration\tacq_time')
                    # 10112026 LF end change16 R2-BIDS-timestamp
                    ######################change off#################################
                    FileData.write('\n')
                break
        else:
            Exp=False
            break
    # 10112026 LF start change15 PAPER-2.4
    return Exp
    # 10112026 LF end change15 PAPER-2.4

# START THE EXPERIMENT
# 10112026 LF start change15 PAPER-2.4
# if Exp:
def run_experiment():
    global port, rectangle, image_cache, sound_cache, text_cache, start_tic
# 10112026 LF end change15 PAPER-2.4

    # Add file paths
    SoundFile= os.path.join(folder_path,'auditory_naming_'+Selected_language,'*.wav')
    ImageFiles= os.path.join(folder_path,'picture_naming','*.png')
    # reading_list = open(os.path.join(folder_path,'reading_completion_'+Selected_language,'reading_completion_'+Selected_language+'.txt'),encoding='utf-8')
    # # reading_list = codecs.open(os.path.join(folder_path,'reading_completion_'+Selected_language,'reading_comp_'+Selected_language+'.txt'),encoding='utf-8')
    # reading_list = reading_list.read().split('\n')
    # # reading_list = open(os.path.join(folder_path,'reading_completion_'+Selected_language,'reading_comp_'+Selected_language+'.txt')).read().split('\n')
    # print(choose_language)

    # image_list = []
    # sound_list = []
    # for filename in glob.glob(ImageFiles): #assuming gif
    #     image_list.append(filename)
    # for filename in glob.glob(SoundFile): #assuming gif
    #     sound_list.append(filename)

    reading_list = open(os.path.join(folder_path, 'reading_completion_' + Selected_language,'reading_completion_' + Selected_language + '.txt'), encoding='utf-8')
    reading_list = reading_list.read().split('\n')
    print(choose_language)

    image_list = []
    sound_list = []
    for filename in glob.glob(ImageFiles):
        image_list.append(filename)
    for filename in glob.glob(SoundFile):
        sound_list.append(filename)


    print('¦...... Folder Used is:  ', folder_path)
    print('¦............ Number of Images:  ', np.size(image_list))
    print('¦............ Number of Sounds:  ', np.size(sound_list))

    if WithTriggers == 'Yes':
        port = serial.Serial(PortName,9600, timeout=5) #COM4 is the right one

    # 0. Initialize the window
    mywin = visual.Window(disp_size, pos=[0,0], monitor="default",screen=choice_screen,waitBlanking=True,units="pix",color='white',fullscr=True,allowGUI=True)
    mywin.recordFrameIntervals = False
    mywin.frameIntervals = []

    # PRELOAD STIMULI
    image_cache = {fname: visual.SimpleImageStim(win=mywin, image=fname) for fname in image_list}
    sound_cache = {fname: sound.Sound(fname) for fname in sound_list}

    text_cache = {}
    for stim in reading_list:
        if stim.strip() == "":
            continue
        StimNumber, StimSentence, StimName = stim.split('_')
        text_cache[stim] = visual.TextStim(win=mywin, text=StimSentence, color='black', height=50)

    # circle_gray = visual.Circle(pos= [-900,480],win=mywin,units="pix",radius=60,fillColor=[0, 0, 0],lineColor=[0, 0, 0]) 
    # circle = visual.Circle(pos= [-900,480],win=mywin,units="pix",radius=60,fillColor=[-1, -1, -1],lineColor=[-1, -1, -1]) 
    # rectangle_gray = visual.Rect(win=mywin,width=70*4,height=140*4,fillColor="black",lineColor="black",pos=[-1 * disp_size[0] / 2 + 50 / 2,disp_size[1] / 2 - 100 / 2],units="pix")
    rectangle = visual.Rect(
        win=mywin,
        width=70,
        height=140,
        fillColor="black",
        lineColor="black",
        pos=[-1 * disp_size[0] / 2 + 50 / 2, disp_size[1] / 2 - 100 / 2],
        units="pix",
    )    

    fix = visual.TextStim(win=mywin,text="+",pos=[0,0], color='black',height=30)
    repeatNum = 1 # how many repetitions of each item

    # 1.1 show intro image
    IntroFile = os.path.join(folder_path,'instructionscreen.png')
    Intro = visual.SimpleImageStim(win=mywin,image=IntroFile)
    # circle_gray.draw()
    Intro.draw()
    mywin.flip()
    # 1.2 Press SPACE key to continue
    while True:
        if len(event.getKeys(keyList='space'))>0 or len(event.getKeys(keyList='num_4'))>0:
            break
        if len(event.getKeys(keyList='q'))>0 or len(event.getKeys(keyList='num_9'))>0:
            exit()

    # 2.1 Picture Naming Block
    Exit = False
    IntroText = visual.TextStim(win=mywin,text="",color='black')
    IntroText.setText(text='Picture Naming:\nName the picture when the question mark appears. Lets start with 3 Training examples.\n\nPress x or numpad 6 for bad trial.\nPress space or numpad 4 to continue\nPress n or numpad 8 to skip the block.\nPress q or numpad 9 to quit')
    # circle_gray.draw()
    IntroText.draw()
    mywin.flip()

    #2.2 Press SPACE key to continue
    while True:
        if len(event.getKeys(keyList='space'))>0 or len(event.getKeys(keyList='num_4'))>0:
            break
        if len(event.getKeys(keyList='q'))>0 or len(event.getKeys(keyList='num_9'))>0:
            exit()

    # 10112026 LF start change6 R2-Clock
    # start_tic = time.time()
    # onset = time.time()
    start_tic = core.getTime()
    onset = core.getTime()
    # 10112026 LF end change6 R2-Clock
    timeOfRepeat = 0
    ReactTime = 0

    # 2.3 TRAINING
    CountText = visual.TextStim(win=mywin,text="",color='black')
    Count = [3,2,1]
    for i in Count:
        CountText.setText(text=i)
        CountText.draw()
        # circle_gray.draw()
        mywin.flip()
        core.wait(1)
    np.random.shuffle(image_list)
    for i,s in enumerate(image_list):
        if Exit or i==3: break
        print('\nTrial '+str(i+1)+'¦ Block Training')
        Exit=onetrial(mywin,s,fix,Timing,FileName,i+1,0,isImage=True)
        # Exit=onetrial(mywin,s,fix,Timing,FileName,i+1,0,isImage=True,save=False)
    ResponseText = visual.TextStim(win=mywin,text="",color='black')
    ResponseText.setText(text='Training has ended. \nPress space to continue')
    ResponseText.draw()   
    # circle_gray.draw()
    mywin.flip()   
    while True:
        if len(event.getKeys(keyList='space'))>0 or len(event.getKeys(keyList='num_4'))>0:
            break
        if len(event.getKeys(keyList='q'))>0 or len(event.getKeys(keyList='num_9'))>0:
            exit()

    # 2.3 Countdown
    CountText = visual.TextStim(win=mywin,text="",color='black')
    Count = [3,2,1]
    for i in Count:
        CountText.setText(text=i)
        CountText.draw()
        # circle_gray.draw()
        mywin.flip()
        core.wait(1)

    # 2.4 PICTURE naming: Loops for repeatNum times 
    Exit = False
    for n in range(repeatNum):
        #shuffle image order shown
        np.random.shuffle(image_list)
        for i,s in enumerate(image_list):
            if i>50: Exit=True
            if Exit: break
            print('\nTrial '+str(i+1)+'¦ Block '+str(n+1))
            Exit=onetrial(mywin,s,fix,Timing,FileName,i+1,n+1,isImage=True)
    ResponseText=visual.TextStim(win=mywin,text="",color='black')
    ResponseText.setText(text='Picture Naming has ended. \nPress space to continue')
    ResponseText.draw()
    # circle_gray.draw()     
    mywin.flip()       
    while True:
        if len(event.getKeys(keyList='space'))>0 or len(event.getKeys(keyList='num_4'))>0:
            break
        if len(event.getKeys(keyList='q'))>0 or len(event.getKeys(keyList='num_9'))>0:
            exit()

    # 3.1 AUDIO Naming Block
    Exit = False
    IntroText = visual.TextStim(win=mywin,text="",color='black')
    IntroText.setText(text='Auditory Naming: \nRespond with the word that best explains the sentence when the question mark appears. We will start with 3 Training examples. \n\nPress x or numpad 6 for bad trial.\nPress space or numpad 4 to continue\nPress n or numpad 8 to skip the block.\nPress q or numpad 9 to quit')
    IntroText.draw()
    # circle_gray.draw()
    mywin.flip()
    #3.2 Press SPACE key to continue
    while True:
        if len(event.getKeys(keyList='space'))>0 or len(event.getKeys(keyList='num_4'))>0:
            break
        if len(event.getKeys(keyList='q'))>0 or len(event.getKeys(keyList='num_9'))>0:
            exit()

    # 3.3 AUDIO naming: Loops for repeatNum times
    for n in range(repeatNum):
        #shuffle image order shown
        np.random.shuffle(sound_list)
        for i,s in enumerate(sound_list):
            if Exit or i == 3: break
            print('\nTrial '+str(i+1)+'¦ Block '+str(n+1))
            Exit = onetrial(mywin,s,fix,Timing,FileName,i+1,n+1,isSound=True)
    ResponseText = visual.TextStim(win=mywin,text="",color='black')
    ResponseText.setText(text='Training has ended. \nPress space to continue')
    ResponseText.draw()     
    mywin.flip()   
    while True:
        if len(event.getKeys(keyList='space'))>0 or len(event.getKeys(keyList='num_4'))>0:
            break
        if len(event.getKeys(keyList='q'))>0 or len(event.getKeys(keyList='num_9'))>0:
            exit()

    # Countdown
    CountText = visual.TextStim(win=mywin,text="",color='black')
    Count = [3,2,1]
    for i in Count:
        CountText.setText(text=i)
        CountText.draw()
        mywin.flip()
        core.wait(1)

    # 3.3 AUDIO naming: Loops for repeatNum times
    for n in range(repeatNum):
        #shuffle image order shown
        np.random.shuffle(sound_list)
        for i,s in enumerate(sound_list):
            if Exit: break
            print('\nTrial '+str(i+1)+'¦ Block '+str(n+1))
            Exit=onetrial(mywin,s,fix,Timing,FileName,i+1,n+1,isSound=True)
    ResponseText=visual.TextStim(win=mywin,text="",color='black')
    ResponseText.setText(text='Auditory Naming has ended. \nPress space to continue')
    ResponseText.draw()     
    mywin.flip()       
    while True:
        if len(event.getKeys(keyList='space'))>0 or len(event.getKeys(keyList='num_4'))>0:
            break
        if len(event.getKeys(keyList='q'))>0 or len(event.getKeys(keyList='num_9'))>0:
            exit()
    core.wait(1)

    # 5.1 READING repetition Block
    Exit = False
    IntroText = visual.TextStim(win=mywin,text="",color='black')
    IntroText.setText(text='Reading Sentence Completion (Verify Keyboard Language before beginning):\nRead quietly and complete the sentence vocally to the best of your ability. \n\nPress x or numpad 6 for bad trial.\nPress space or numpad 4 to continue\nPress n or numpad 8 to skip the block.\nPress q or numpad 9 to quit')
    IntroText.draw()
    mywin.flip()
    #5.2 Press SPACE key to continue
    while True:
        if len(event.getKeys(keyList='space'))>0 or len(event.getKeys(keyList='num_4'))>0:
            break
        if len(event.getKeys(keyList='q'))>0 or len(event.getKeys(keyList='num_9'))>0:
            exit()

    # 5.3 TRAINING READING repetition: Loops for repeatNum times
    for n in range(repeatNum):
        #TODO: shuffle image order shown only once
        np.random.shuffle(reading_list)
        for i,s in enumerate(reading_list):
            if Exit or i == 3: break
            print('\nTrial '+str(i+1)+'¦ Block '+str(n+1))
            Exit=onetrial(mywin,s,fix,Timing,FileName,i+1,n+1,isText=True)
    # Countdown        
    CountText = visual.TextStim(win=mywin,text="",color='black')
    Count=[3,2,1]
    for i in Count:
        CountText.setText(text=i)
        CountText.draw()
        mywin.flip()
        core.wait(1)
    # 5.2 READING repetition: Loops for repeatNum times
    for n in range(repeatNum):
        # shuffle word order shown
        np.random.shuffle(reading_list)
        for i,s in enumerate(reading_list):
            if Exit: break
            print('\nTrial '+str(i+1)+'¦ Block '+str(n+1))
            Exit=onetrial(mywin,s,fix,Timing,FileName,i+1,n+1,isText=True)
    ResponseText = visual.TextStim(win=mywin,text="",color='black')
    ResponseText.setText(text='Word Repetition has ended.\n\nPress SPACE BAR to continue')
    ResponseText.draw()     
    mywin.flip()       
    while True:
        if len(event.getKeys(keyList='space'))>0 or len(event.getKeys(keyList='num_4')):
            break
        if len(event.getKeys(keyList='q'))>0 or len(event.getKeys(keyList='num_9'))>0:
            exit()

    # 3. END OF TASK
    ResponseText = visual.TextStim(win=mywin,text="",color='black',height=20)
    ResponseText.setText(text='Congrats! \nYou are done!\n\nPress SPACE BAR to end the experiment \n\nData saved as: \n...'+ FileName[-70:-1])
    ResponseText.draw()     
    mywin.flip()       
    while True:
        if len(event.getKeys(keyList='space'))>0 or  len(event.getKeys(keyList='num_4')):
            break
        if len(event.getKeys(keyList='q'))>0 or len(event.getKeys(keyList='num_9'))>0:
            exit()


# 10112026 LF start change15 PAPER-2.4
if __name__ == "__main__":
    Exp = initialize_experiment()
    if Exp:
        run_experiment()
# 10112026 LF end change15 PAPER-2.4
