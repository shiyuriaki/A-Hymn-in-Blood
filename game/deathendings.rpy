transform girl_fall_in:
    xalign 0.5        # center horizontally
    yalign -0.5       # start above the top of the screen
    zoom 0.9
    linear 0.8 yalign 0.5 zoom 1.05   # fall to middle + slight zoom in
    linear 0.10 zoom 1.0               # settle

transform recoil_back:
    xalign 0.5
    yalign 0.5
    zoom 1.0
    yoffset 0
    linear 0.12 zoom 0.90 yoffset 40   # quick "step back"
    linear 0.20 zoom 1.0 yoffset 0     # ease back to normal

image bg bloody hallway = "images/bg/bloody_hallway.png"
#image bg vamp_killed = im.Scale("images/bg/killed.png", config.screen_width, config.screen_height)
## DEATH ENDING 1
label death_ending_1:
    window hide
    scene bg bloody hallway at elongated_bg
    with fade
    pause 2.5 

    "Lysette entered a long hallway marked with blood and paused in her steps."

    "As she observed the rampage in front, Lysette felt disgust at the perpetrator."

    #h_t "This hallway is marked with blood"

    h_t "With this much blood spilled, that lych must have committed a terrible massacre."

    h_t "I must hurry before kills more innocents."

    play sound "audio/footsteps_in_forest.wav"
    #pause 4.0
    show bg bloody hallway at fp_step_zoom(1.0, 1.05, 0.3), fp_step_bob
    #pause 0.5
    show bg bloody hallway at fp_step_zoom(1.0, 1.15, 3.1):
        linear 3.1 yalign 0.6
    show bg bloody hallway at fp_step_zoom(1.0, 1.55, 3.1):
        linear 3.1 yalign 0.7
        fp_step_bob 
    #play sound "sfx/footstep.ogg"
    pause 2.5

    play sound "audio/death_door.mp3"
    pause 4.0
    play music "audio/reitougohan_organ.mp3" fadein 1.0

    call cutscene_girl_falls
    #call cutscene_girl_falls 

    #perhaps some mechanics to show taking a step back
    "Lysette takes a step back, entranced despite what lay before her."
    
    #zoom onto the lych like in enterhallway in the first meeting.
    "The young woman was like a porcelain doll with skin as white as paper and features so delicate they seemed handsculpted by the goddess herself."

    #"The blood across her across reminded Lysette of a rose, "

    "The stillness in her silhuotte drew Lysette in, drawing her attention to the blood sprayed over her body."

    "It made reminded her of a rose, a piece of heaven."

    "Its beauty so ethereal it made her heart ache."

    "As even just a simple gaze seemed to sully her otherworldy essence."

    "Unknowingly, Lysette has come dangerously close to the hung young woman's face, inching closer and closer until--"
    

    #"It was a beautiful young woman with long ."

 

    #"Strangely enough, Lysette felt a weird pull towards the young woman, inching closer and closer until--"
    #mechanic to show hero getting closer to lich

    g "Don't hesitate now, child. Deal the final blow to the lich while she's incapacitated!"

    "Her words struck like a bolt of thunder as it shook Lysette out of her reverie."

    h_t "Lich???"

    #"Cold sweat dotted Lysette's as she had a blatant realization that she had been entranced by the lich's beauty."

    "Lysette broke out into cold sweat, at the blatant realization that she had just been entranced by the lich's beauty."

    h_t "What am I doing, being distracted by the enemy?"

    h_t "No wonder, Her Excellency cautioned me of interracting with her."

    h_t "I hadn't even spoked to her yet and I have already been ensnared by her trap."

    "Suddenly, the lich showed signs of waking up, her eyelids twitching"
    
    menu(time=3.0, timeout="too_slow"):
        "Take out your sword and kill the lich":
            stop music
            scene black
            play sound "audio/stabbing.mp3"
            with vpunch
            pause 2.0
            scene bg vamp_killed
            with Dissolve(2.0)
            #"The lich's body is now bloody and gory."

            window show

            h "Ugh, I never thought killing woud be this repulsive"

            #blood would fill the screen
            scene bg l_coughing with fade

            with vpunch

            play sound "audio/heart_beat.mp3"

            #show effect of falling

            window show

            h "Kehhh...huh..."

            h "My head's getting dizzy"

            scene bg l_dying at stumble_cam
            with None

            pause 0.7
            
            h "What's happening to me?"

            scene bg death_scene with fade
    
            jump loopingpoint

        "Question the lich's state":
            "Wait, why's the lich in this state?"
            jump too_slow

    label too_slow:
        stop music
        "lich's eyes suddenly open, crying bloody tears."
        with vpunch
        "She appears soulless and lunges at the hero and devours her"
        scene deadending1:
            zoom 1.3
        scene black
        with hpunch
        "The hero sees the world as she knew it being crumpled up like a piece of paper until it completely shatters."
        scene bg death_scene

        $ looping += 1
        jump loopingpoint


label cutscene_girl_falls:

    window hide
    # 1) Show hallway first

    scene black
    with fade
    pause 0.3

    scene bg room
    with fade
    pause 0.2

    play sound "audio/jumpscare.mp3"

    show red_flash:
        alpha 0.0
        linear 0.05 alpha 1.0
        linear 0.15 alpha 0.0
    with vpunch   # vertical shake

    pause 0.1

    # (Optional) creepy sound as she drops

    # 2) Girl falls from the top into view
    play sound "audio/body-drop.mp3"
    show vamp_hung at girl_fall_in
    with None           # use the transform animation, no dissolve
    pause 0.5           # let her "land" and be visible

    # 3) Player recoils / steps back
    #show bg room at recoil_back
    #show cg vamp_hung at recoil_back
    with vpunch         # screen shake on recoil
    pause 0.5

    h "W-what the hell?!"

    return


