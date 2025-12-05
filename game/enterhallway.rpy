label loop1_enterhallway:
    scene bg hallway at elongated_bg
    with fade
    pause 0.5 

    h "This is truly one long hallway."

    play sound "audio/walking_floor.mp3"  # CHANGE FOOTSTEP NOISE
    #pause 4.0
    show bg hallway at fp_step_zoom(1.0, 1.05, 0.3), fp_step_bob
    #pause 0.5
    show bg hallway at fp_step_zoom(1.0, 1.15, 3.1):
        linear 3.1 yalign 0.6
    show bg hallway at fp_step_zoom(1.0, 1.95, 3.1):
        linear 3.1 yalign 0.7
        fp_step_bob 
    #play sound "sfx/footstep.ogg"
    pause 4

    play sound "audio/death_door.mp3"
    pause 4.0
    play music "audio/monokuronohibi.mp3" fadein 1.0

    scene swing closed neutral:
        xalign 0.5
        yalign 0.9
        zoom 0.7
        linear 12.0 xalign 0.5 yalign 0.35
    with Fade(2.0, 0.0, 5.0)
    pause 7.0

    menu:
        "Question if she's the lich":
            h "...Is she the lich?"

            g "Yes, she is."
            g "Even yet in Goddess Solaine's perfect world, there exists an imperfection like her."
            #g "Who else besides her would look that wretched."
            #g "Look at that pale skin, hideous face and arrogant demeanor. Tsk."

            #menu:
            #    "Question the voice internally":
            #        h_t "What is she talking about?"
            #        h_t "The lich is the definition of a beauty."

            #    "Question the voice externally":
            #        h "What are you talking about?"
            #        h "I feel that you're lacking a bit in eyesight."

            h_t "What is she talking about?"
            h_t "Even if I'm loyal to the goddess, I have to speak my truth."
            h_t "I fear Her Excellency is perhaps lacking a bit in eyesight."
            h_t "The lich is the definition of a beauty."

            h "Is she truly the one who's going to bring this world to waste?"

            g "Yes, she is."             
            g "Surely, you don't want that filthy thing sinking her fangs into your loved ones, don't you?"

            h_t "Sigh. It's a pity that she's a threat to this world."

            jump vamp_open

        "Marvel at her beauty":
            "The young woman was like a porcelain doll with skin as white as paper and features so delicate they seemed handsculpted by the goddess herself."
            #"The blood across her across reminded Lysette of a rose, "
            "The stillness in her silhouette drew Lysette in."
            "It reminded her of a rose, a piece of heaven."
            "Its beauty so ethereal it suffocated her heart."
            "As even just a simple gaze seemed to sully her otherworldy essence."

            #h "Oh my goddess, she's so beautiful! I wonder who she is (¬////¬)  (づᴗ _ᴗ)づ♡  (⸝⸝⸝>__<⸝⸝⸝)"
            #g "...Are you serious (≖_≖)?"
            #g "FOCUS! How can you be distracted by this creature of darkness?"
            #h "Do you truly not care if your loved ones die because of her???"
            #h_t "Why is she so annoying?"
            #h_t "Sigh."
            #h "You're right."
            jump vamp_open

image swing blink:
    "swing closed_more neutral"
    0.35
    "swing closed neutral"
    0.35
    "swing norm neutral"
    0.35
    "swing norm_eyemove neutral"
    0.6
    "swing norm neutral"
    1.0

image bg death_scene:
    "bg failed_ending1"
    0.35
    "bg failed_ending2"
   
label vamp_open:
    show swing blink
    pause 1.5

    v "Oh, who do we have here?"
    v "Golden hair, green eyes and knightly attire."

    show swing disappointed
    v "Let me guess. Are you that brute's new guinea pig?"

    show swing norm neutral

    menu:
        "Question the lich internally":
            h_t "Guinea pig? Is she talking about ME??"

            show swing disappointed
            v "Well it's obvious why she chose you. You're the spitting image of her."
            show swing closed neutral

            v "That narcissist of course won't let go of any opportunity to flaunt herself."

            h_t "...I don't appreciate her comparison of me to a narcissist."

            #g "Hah. Look who's talking." # REVAMP PLS
            g "Pay attention, Lysette. She's trying to divert your attention."
            g "Don't listen to the words of a monster."
            g "Bring out your sword and slay this creature before it continues to pollute this world any longer."
            #g "Hey Lysette. Are you truly going to stand there looking stupid, listening to the words of a monster?"
            #g "Kill her now before she continues to pollute this world any longer with her presence."

            h_t "Right. For the sake of my family."
            jump draw_sword

        "Question the lich externally":
            h "Who are you calling brute, lich?"

            show swing oh
            v "You, of course."
            show swing squint tch
            v "Intruding into my castle, just like a snake I once knew."

            v "Slithering and sliding about, unable to keep her slimy hands to herself."
            #put an image of lich tilting her head, maybe to give a menacing vibe
            show swing squint smile
            v "Do you know what happens to unwelcome guests, stranger?"

            g "Careful Lysette. She's preparing to attack."
            g "Strike first to gain the upper hand."

            menu(time=1.5 , timeout="hallway_too_slow"):
                "Take out your sword and kill the lich":
                    stop music
                    # zoom in like in the swing scene
                    play sound "audio/sword_drawn.mp3"  # SWORD IS DRAWN 
                    show sword_drawn
                    with easeinbottom  
                    pause 1.0
                    
                    show swing widered neutral:
                        linear 0.2 zoom 1.75
                    pause 0.5
                    scene black
                    play sound "audio/stabbing.mp3"     # STABBING
                    with vpunch
                    pause 2.0

                    # scene bg vamp killed
                    # reuses lich dead scene from swing
                    show vampdeath n up b1:
                        zoom 0.7
                        xalign 0.3
                        yalign 0.45
                    with Dissolve(2.0)
                    pause 0.5
                    show vampdeath n up b2
                    pause 0.5
                    show vampdeath n up b3
                    #"The lich's body is now bloody and gory."
                    pause 2.0
                    window show

                    h "Ugh, I never thought killing would be this repulsive."

                    h "At last, it's finally over."

                    # SCENE where Lich moves eyes to the MC
                    window hide
                    show vampdeath n you b3
                    pause 2.0
                    v "{sc=5}You will regret this."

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
                    show vampdeath n you b3:
                        xalign 0.4
                        yalign 0.4
                        easeout 0.13 zoom 1.10 yoffset 100 rotate 2
                        easein 0.10 zoom 1.05 yoffset 90 rotate -1
                        linear 0.10 zoom 1.12 yoffset 80 rotate 0
                    pause 1.0

                    # start fall with sound + impact
                    play sound "falling.mp3"
                    show vampdeath n you b3 at fall_down
                    with vpunch
                    pause 3
                    
                    window hide
                    stop sound
                    scene bg death_scene with fade
                    pause 2.0
            
                    jump daytwo

                "Hesitate":
                    jump hallway_too_slow

        "Introduce yourself cautiously":
            h "My apologies. I have no clue of the guinea pig you mentioned."
            h "My name is Lysette, may I know your name?"

            show swing disappointed
            v "Hmm. You don't deserve to know it yet."

            h_t "Why is she so haughty..."

            show swing neutral
            h "I see. I will let you know out of a knight's honor that I am here to slay you, the harbinger of doom."

            show swing disappointed
            v "Slay me?"
            v "Harbinger of doom?"

            show swing hah
            v "Hah."
            
            show swing hahah
            with vpunch
            v "{sc}{size=+30}{b}{color=#8a0000}HAHAHAHAHAHAHAHA."

            show swing hah
            v "You mortals have no clue, do you?"
            show swing disappointed
            v "The amount of suffering, the pain-{w=0.2}{cps=20}—{/cps}"

            g "Focus, Lysette! Remember what I told you."
            g "For every second you waste talking to her, the chances of your family dying increases."
            g "Are you going to risk your family's safety just to hear this filthy being talk?"
            g "So draw your sword."

            h "...you're right, Your Excellency. I have to protect my family."

            jump draw_sword

        "Draw your sword to kill the lich":
            #picture of sword pointing
            jump draw_sword

label draw_sword:
    # picture of sword being drawn
    show sword_drawn
    play sound "audio/sword_drawn.mp3"
    with easeinbottom  

    #picture of lich being sad
    show swing sad
    v "Are you going to kill me now?"

    show swing hahah red
    #picture of lich being cynical
    with vpunch
    v "{sc}{size=+30}{b}{color=#8a0000}HAHAHA."

    show swing smile red
    v "Oh how ironic that the golden sun hero can only prove their worth by killing another."
    v "Truly laughable."

    menu:
        "Feel ashamed":
            hide sword_drawn
            with easeoutbottom
            h_t "She's right."
            h_t "What kind of hero am I to reap another's soul for the benefit of mine?"

            g "Oh Lysette, you are saving the entire world." #don't listen to a mad thing's rambling.
            g "You are the hero whilst she is the villain." #You are the savior of this whole whilst she is the villain."
            g "Of course she will try to manipulate you into weakening your resolve." #SO STOP WASTING TIME AND KILL HER!!!"
            show sword_drawn
            play sound "audio/sword_drawn.mp3"
            with easeinbottom
            pause 0.5
            window hide

        "Ignore the lich's rambling":
            h_t "I get it now."
            h_t "She's gone mad. It's useless to continue listening to her."
            window hide
    
    show swing smile red at fp_step_sequence
    pause 0.4
    scene black
    stop music
    play sound "audio/stabbing.mp3"
    with vpunch
    pause 2.0

    show vampdeath n up b1:
        zoom 0.7
        xalign 0.3
        yalign 0.45
    with Dissolve(2.0)
    pause 0.7
    show vampdeath n up b2
    pause 0.7
    show vampdeath n up b3
    #"The lich's body is now bloody and gory."
    pause 2.0

    # SHOW STARING
    window hide
    show vampdeath n you b3
    pause 2.0
    v "{sc=5}You will regret this."

            #blood would fill the screen
    show 1death 1
    play sound "audio/heart_beat.mp3"
            #show effect of falling
    with vpunch
    window show

    h "{sc=5}Kehhh...huh..."
    h "{sc=2}My head's getting dizzy."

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
    show vampdeath n you b3:
        xalign 0.4
        yalign 0.4
        easeout 0.13 zoom 1.10 yoffset 100 rotate 2
        easein 0.10 zoom 1.05 yoffset 90 rotate -1
        linear 0.10 zoom 1.12 yoffset 80 rotate 0
    pause 1.0

    # start fall with sound + impact
    play sound "falling.mp3"
    show vampdeath n you b3 at fall_down
    
    h_t "{sc=3}Sigh..."

    h_t "{sc=3}Forgive me, Goddess Solaine..."

    h_t "{sc=3}This would be a sin, but as I am dying, let this sinner confess..."

    window hide
    show vampdeath n you b3:
        yalign 0.45
        xalign 0.45
    with MoveTransition(4)
    pause 1.0

    h_t "{sc=3}Even in death, she is still beautiful..."

    h_t "{sc=3}My dying heart aches for her..."

    window hide
    stop sound
    scene bg death_scene with fade
    pause 2.0
    jump daytwo



