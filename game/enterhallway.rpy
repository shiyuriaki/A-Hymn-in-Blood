label loop1_enterhallway:
    scene bg hallway at elongated_bg
    with fade
    pause 0.5 

    h "This is truly one long hallway."

    play sound "audio/footsteps_in_forest.wav"
    #pause 4.0
    show bg hallway at fp_step_zoom(1.0, 1.05, 0.3), fp_step_bob
    #pause 0.5
    show bg hallway at fp_step_zoom(1.0, 1.15, 1.1)
    show bg hallway at fp_step_zoom(1.0, 1.35, 3.1):
        linear 3.1 yalign 0.6
        fp_step_bob 
    show bg hallway at fp_step_zoom(1.0, 1.55, 3.5):
        linear 3.1 yalign 0.7
        fp_step_bob 
    
    pause 2.5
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
            g "Who else besides her would look that wretched."
            g "Look at that pale skin, hideous face and arrogant demeanor. Tsk."

            menu:
                "Question the voice internally":
                    h_t "What is she talking about?"
                    h_t "The lich is the definition of a beauty."

                "Question the voice externally":
                    h "What are you talking about?"
                    h "I feel that you're lacking a bit in eyesight."

            h "Is she truly the one who's going to bring this world to waste?"

            g "Yes, she is."             
            g "Surely, you don't want that filthy thing sinking her fangs into your loved ones, don't you?"

            h_t "Sigh. It's a pity that she's a threat to this world."

            jump vamp_open

        "Marvel at her beauty":
            h "Oh my goddess, she's so beautiful! I wonder who she is (¬////¬)  (づᴗ _ᴗ)づ♡  (⸝⸝⸝>__<⸝⸝⸝)"

            g "...Are you serious (≖_≖)?"
            g "FOCUS! How can you be distracted by this creature of darkness?"

            h "Do you truly not care if your loved ones die because of her???"

            h_t "Why is she so annoying?"
            h_t "Sigh."

            h "You're right."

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

    v "Oh who do we have here?"
    v "Golden hair, green eyes and knight attire."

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

            h_t "...I don't appreciete how she's comparing me to a narcissist."

            g "Hah. Look who's talking."
            g "Hey Lysette. Are you truly going to stand there looking stupid, listening to the words of a monster?"
            g "Kill her now before she continues to pollute this world any longer with her presence."

            h_t "Right. For the sake of my family."

            jump draw_sword

        "Question the lich externally":
            h "Who are you calling brute, lich?"

            v "You, of course."
            v "Intruding into my castle, just like a snake I once knew."

            v "Slithering and sliding about, unable to keep her slimy hands to herself."
            #put an image of lich tilting her head, maybe to give a menacing vibe
            v "Do you know what happens to unwelcome guests, stranger?"

            g "Careful Lysette. She's preparing to attack."
            g "Strike first to gain the upper hand."

            jump draw_sword


        "Introduce yourself cautiously":
            h "My apologies. I have no clue of the guinnea pig you mentioned."
            h "My name is Lysette, may I know your name?"

            v "Hmm. You don't deserve to know it yet."

            h_t "Why is she so haughty..."

            h "I see. I will let you know out of a knight's honor that I am here to slay you, the harbinger of doom."

            show swing disappointed
            v "Slay me?"
            v "Harbinger of doom?"

            show swing hah
            v "Hah."
            
            show swing hahah
            with vpunch
            v "{size=+20}HAHAHAHAHAHAHAHA."

            show swing hah
            v "You mortals have no clue, do you?"
            show swing disappointed
            v "The amount of suffering, the pain-{w=0.2}{cps=20}—{/cps}"

            g "Lysette!. For every second you waste talking to her, the chances of your family dying increases!!!"
            g "Are you going to risk your family's safety just to hear this filthy being talk?"

            h "...No, you're right. I have to protect my family."

            jump draw_sword

        "Draw your sword to kill the lich":
            #picture of sword pointing
            jump draw_sword

label draw_sword:
    # picture of sword being drawn
    show sword_drawn
    play sound "audio/sword_drawn.mp3"

    #picture of lich being sad
    show swing sad
    v "Are you going to kill me now?"

    show swing hahah red
    #picture of lich being cynical
    v "{sc}{size=+20}HAHAHA."

    show swing smile red
    v "Oh how ironic that the golden sun hero can only prove their worth by killing another."
    v "Truly laughable."

    menu:
        "Feel ashamed":
            h_t "She's right."
            h_t "What kind of hero am I to reap another's soul for the benefit of mine?"

            g "Oh Lysette, don't listen to a mad thing's rambling."
            g "You are the savior of this whole whilst she is the villain."
            g "SO STOP WASTING TIME AND KILL HER!!!"
            window hide
            #image of sword drawn

        "Ignore the lich's rambling":
            h_t "I get it now."
            h_t "She's gone mad. It's useless to continue listening to her."
            window hide
            #image of sword drawn
    
    show swing smile red at fp_step_sequence
    pause 0.4
    scene black
    stop music
    play sound "audio/stabbing.mp3"
    with vpunch
    pause 2.0

    scene vampdeath neutral:
        zoom 0.7
        xalign 0.3
        yalign 0.45
    with Dissolve(2.0)
            #"The lich's body is now bloody and gory."
    pause 2.0
    window show

    v "You will regret this."

            #blood would fill the screen
    #show 1death 1
    play sound "audio/heart_beat.mp3"
            #show effect of falling
    with vpunch
    window show

    h "Kehhh...huh..."
    h "My head's getting dizzy."

    # show 1death 2
    camera at stumble_cam
    pause 0.7
    show vampdeath neutral:
        rotate 75
        zoom 0.95
        xalign 0.4
        yalign 0.3
    with vpunch
    pause 0.7
            
    h "What's happening to me?"

    window hide
    stop sound
    scene bg death_scene with fade
    pause 2.0
    jump loopingpoint



