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

    h "This hallway is marked with blood"

    play sound "audio/footsteps_in_forest.wav"

    #pause 4.0

    show bg bloody hallway at fp_step_zoom(1.0, 1.05, 0.3), fp_step_bob

    #pause 0.5

    show bg bloody hallway at fp_step_zoom(1.0, 1.15, 1.1)

    show bg bloody hallway at fp_step_zoom(1.0, 1.25, 2.1), fp_step_bob 
    #play sound "sfx/footstep.ogg"
    pause 2.5

    play sound "audio/death_door.mp3"

    pause 4.0

    play music "audio/reitougohan_organ.mp3" fadein 1.0

    call cutscene_girl_falls
    #call cutscene_girl_falls 

    g "Don't hesitate now. Deal the final blow while she's unconscious!"

    window hide

    menu(time=3.0, timeout="too_slow"):
        "Take out your sword and kill the princess":
            scene black
            play sound "audio/stabbing.mp3"
            with vpunch
            pause 2.0
            scene bg vamp_killed
            with Dissolve(2.0)
            #"The vampire's body is now bloody and gory."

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

            scene bg blood with fade
            "YOU DIED"
            jump loopingpoint

        "Question the vampire's state":
            "Wait, why's the vampire in this state?"
            jump too_slow

    label too_slow:
        stop music
        "Vampire's eyes suddenly open, crying bloody tears."
        with vpunch
        "She appears soulless and lunges at the hero and devours her"
        scene deadending1:
            zoom 1.3
        scene black
        with hpunch
        "The hero sees the world as she knew it being crumpled up like a piece of paper until it completely shatters."

        "YOU DIED..."
        $ looping += 1
        jump loopingpoint


label reveal_hanging_girl:

    window hide      # hide textbox for full-screen impact

    # Step 1: Fade to black for a breath of silence
    scene black
    with fade
    pause 0.3

    # Step 2: Optional jumpscare sound
    # (replace with your own sting, screech, heartbeat, etc.)
    play sound "audio/jumpscare.mp3"

    # Step 3: Flash + screen shake
    show red_flash:
        alpha 0.0
        linear 0.05 alpha 1.0
        linear 0.15 alpha 0.0
    with vpunch   # vertical shake

    pause 0.1

    scene bg room with fade

    # Step 4: Hard cut to the hanging girl CG with shock zoom
    #scene cg vamp_hung at shock_zoom
    scene cg vamp_hung at girl_fall_in
    with None      # no dissolve; just BAM

    pause 2.0      # let the image sit in silence

    show cg_vamp_hung at recoil_back

    with vpunch

    # Step 5: Bring UI back and continue
    window show

    h "W-what is that?"

label cutscene_girl_fall:

    window hide          # hide textbox for full visual impact

    scene black

    pause 0.5

    # Optional: creepy sound as she starts falling

    # She falls from above into the center
    play sound "audio/body-drop.mp3"
    show cg deadending1 at girl_fall_in
    with None           # no dissolve, just immediate animation
    pause 1.2

    show cg deadending1 at recoil_back
    with vpunch         # screen shake on "landing"

    window show         # bring textbox back
    h "W-what the hell?!"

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

    window show
    h "W-what the hell?!"

    return


