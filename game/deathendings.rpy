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

transform cam_step_in(amount=0.02):
    linear 0.3 zoom (1.0 + amount)

image bg bloody hallway = "images/bg/bloody_hallway.png"
#image bg vamp_killed = im.Scale("images/bg/killed.png", config.screen_width, config.screen_height)
## DEATH ENDING 1
label death_ending_1:
    $ cam_z = 1.0
    camera:
        zoom cam_z
    window hide
    scene bg bloody hallway at elongated_bg
    with fade
    pause 2.5 

    "Lysette entered a long hallway marked with blood and paused in her steps."

    "As she observed the rampage in front, Lysette felt disgust at the perpetrator."

    #h_t "This hallway is marked with blood"

    h_t "With this much blood spilled, that lich must have committed a terrible massacre."
    h_t "I must hurry before it kills more innocents."

    play sound "audio/walking_floor.mp3"
    #pause 4.0
    show bg bloody hallway at fp_step_zoom(1.0, 1.05, 0.3), fp_step_bob
    #pause 0.5
    show bg bloody hallway at fp_step_zoom(1.0, 1.15, 3.1):
        linear 3.1 yalign 0.6
    show bg bloody hallway at fp_step_zoom(1.0, 1.95, 3.1):
        linear 3.1 yalign 0.7
        fp_step_bob 
    #play sound "sfx/footstep.ogg"
    pause 4

    play sound "audio/death_door.mp3"
    pause 4.0
    play music "audio/reitougohan_organ.mp3" fadein 1.0

    call cutscene_girl_falls from _call_cutscene_girl_falls
    #call cutscene_girl_falls
    
    #perhaps some mechanics to show taking a step back
    "Lysette takes a step back, entranced despite what lay before her."
    #zoom onto the lich like in enterhallway in the first meeting.
    "The young woman was like a porcelain doll with skin as white as paper and features so delicate they seemed handsculpted by the goddess herself."
    $ cam_z += 0.04
    camera:
        linear 0.3 zoom cam_z
    #"The blood across her across reminded Lysette of a rose, "
    "The stillness in her silhouette drew Lysette in, drawing her attention to the blood sprayed over her body."
    $ cam_z += 0.04
    camera:
        linear 0.3 zoom cam_z
    "It reminded her of a rose, a piece of heaven."
    $ cam_z += 0.04
    camera:
        linear 0.3 zoom cam_z
    "Its beauty so ethereal it made her heart ache."
    $ cam_z += 0.05
    camera:
        linear 0.3 zoom cam_z
    "As even just a simple gaze seemed to sully her otherworldy essence."
    $ cam_z += 0.06
    camera:
        linear 0.3 zoom cam_z
    "Unknowingly, Lysette has come dangerously close to the hung young woman's face, inching closer and closer until--"
    #"It was a beautiful young woman with long ."
    #"Strangely enough, Lysette felt a weird pull towards the young woman, inching closer and closer until--"
    #mechanic to show hero getting closer to lich
    with vpunch
    g "Don't hesitate now, child. Deal the final blow to the lich while she's incapacitated!"
    "Her words struck like a bolt of thunder as it shook Lysette out of her reverie."
    h_t "Lich???"
    #"Cold sweat dotted Lysette's as she had a blatant realization that she had been entranced by the lich's beauty."
    "Lysette broke out into cold sweat, at the blatant realization that she had just been entranced by the lich's beauty."
    h_t "What am I doing, being distracted by the enemy?"
    h_t "No wonder, Her Excellency had cautioned me of interacting with her."
    h_t "I hadn't even spoken to her yet and I have already been ensnared by her trap."
    window hide
    show hung twitch
    pause 0.15
    show hung n t0
    pause 0.15
    show hung twitch
    pause 0.15
    show hung n t0
    pause 0.15
    
    "Suddenly, the lich's eyelids started twitching, showing signs of waking."

    menu(time=3.0, timeout="too_slow"):
        "Take out your sword and kill the lich":
            stop music
            # zoom in like in the swing scene
            play sound "audio/sword_drawn.mp3"  # SWORD IS DRAWN 
            show sword_drawn
            with easeinbottom  
            pause 1.0

            camera: # LUNGES
                easeout 0.20 zoom 1.25 yoffset -40   # fast forward push
            pause 0.2
      
            scene black
            play sound "audio/stabbing.mp3"     # STABBING
            with vpunch
            pause 2.0
            camera:
                zoom 1.0

            show vampdeath hung b1:
                zoom 0.7
                xalign 0.3
                yalign 0.45
            with Dissolve(2.0)
            pause 0.8
            show vampdeath hung b2
            pause 0.8
            show vampdeath hung b3
            #"The lich's body is now bloody and gory."
            pause 2.0
            window show

            h "Ugh, I never thought killing would be this repulsive."

            #blood would fill the screen
            show 1death 1
            with fade
            with vpunch

            play sound "audio/heart_beat.mp3"

            #show effect of falling

            window show

            h "{sc}Kehhh...huh..."

            h "{sc}My head's getting dizzy."
            window hide
            # same dying sequence as swing 1

            # show 1death 2

            # CHANGE FALLING SCENE
            # OLD: show vampdeath neutral at fp_step_zoom(0.7, 0.9, 0.3)

            # NEW
            camera:
                xalign 0.5
                yalign 0.5
                easeout 0.13 zoom 1.10 yoffset 50 rotate 2
                easein 0.10 zoom 1.05 yoffset 10 rotate -1
                linear 0.10 zoom 1.12 yoffset -5 rotate 0
            pause 1.0
            h "{sc=3}What is happening to me?"

            show 1death 2
            with dissolve

            h "{sc=5}Am I dying?"

            # OLD 
            #show vampdeath neutral at stumble_cam
            #pause 0.7
            #play sound "falling.mp3"
            #show vampdeath neutral:
            #    rotate 75
            #    zoom 1.2
            #    xalign 0.4
            #    yalign 0.3
            
            # NEW !!! stagger / stumble in place
            show vampdeath hung b3:
                xalign 0.4
                yalign 0.4
                easeout 0.13 zoom 1.10 yoffset 100 rotate 2
                easein 0.10 zoom 1.05 yoffset 90 rotate -1
                linear 0.10 zoom 1.12 yoffset 80 rotate 0
            pause 1.0

            # start fall with sound + impact
            play sound "falling.mp3"
            show vampdeath hung b3 at fall_down
            with vpunch
            pause 3
            
            h_t "{sc=3}Sigh..."

            h_t "{sc=3}Forgive me, Goddess Solaine..."

            h_t "{sc=3}This would be a sin, but as I am dying, let this sinner confess..."

            window hide
            show vampdeath hung b3:
                yalign 0.45
                xalign 0.45
            with MoveTransition(4)
            pause 1.0

            h_t "{sc=3}Ah... Even in death, she is still beautiful..."
            h_t "{sc=3}My dying heart aches for her..."

            window hide
            stop sound
            scene bg death_scene with fade
            pause 2.0
    
            jump daytwo

        "Question the lich's state":
            "Wait, why's the lich in this state?"
            jump too_slow

    label too_slow:
        stop music
        #"lich's eyes suddenly open, crying bloody tears."
        window hide
        show hung twitch
        pause 0.15
        show hung n t0
        pause 0.15
        show hung twitch 
        pause 0.15
        show hung n t0
        pause 0.15
        
        # cg with "lich eyes suddenly open, crying bloody tears"
        # CRYING
        show hung n t0
        pause 0.2
        show hung n t1 
        pause 0.4
        show hung n t2 
        pause 0.4
        show hung n t3
        pause 2.0

        play sound "audio/jumpscare.mp3"
        #"She appears soulless and lunges at the hero and devours her"
        show hung n t3:
            anchor (0.5, 0.5)
            easeout 0.07 zoom 1.7 yoffset 150 xoffset 20
        with vpunch
        pause 0.2
        #play sound "bite.mp3"

        # cg to make it seem like the lich is lunging at the hero

        # hero dies
        
        scene deadending1:
            zoom 1.3
        camera:
            zoom 1.0
        scene black
        with hpunch
        "The hero sees the world as she knew it being crumpled up like a piece of paper until it completely shatters."
        scene bg death_scene
        pause 4.0

        jump daytwo

label hallway_too_slow: # DEATH ENDING IN HALLWAY
    stop music
    show swing hahah red:
        linear 0.1 zoom 1.75
    play sound "audio/jumpscare.mp3"
    show red_flash:
        alpha 0.0
        linear 0.05 alpha 1.0
        linear 0.15 alpha 0.0
    with vpunch

    play sound "bite.mp3"

    scene black
    with hpunch

    "The hero sees the world as she knew it being crumpled up like a piece of paper until it completely shatters."
    scene bg death_scene
    pause 3.0

    jump daytwo

label cutscene_girl_falls:

    window hide
    # 1) Show hallway first
    scene black
    with fade
    pause 0.3
    camera:
        zoom 1.1
        xalign 0.5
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
    show hung n t0 at girl_fall_in:
        zoom 0.55
    with None           # use the transform animation, no dissolve
    pause 0.5           # let her "land" and be visible

    # 3) Player recoils / steps back
    #show bg room at recoil_back
    #show cg vamp_hung at recoil_back
    camera:
        linear 0.08 zoom 1.15
        linear 0.10 zoom 1.0
    with vpunch         # screen shake on recoil
    pause 0.5

    h "W-what the hell?!"

    return


