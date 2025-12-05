label forest_adv:

    "With renewed determination, Lysette marched into the forest."
    #h "I understand, but it's quite eerie here"
    window hide
    # Step 1
    show bg forest at fp_step_zoom(1.0, 1.05, 0.3), fp_step_bob
    play sound "audio/footsteps_in_forest.wav"
    #pause 0.3

    show bg forest at fp_step_zoom(1.1, 1.35, 1.1)

    show bg forest at fp_step_zoom(1.4, 1.65, 2.1), fp_step_bob 

    show bg forest at fp_step_zoom(1.0, 1.35, 2.5), fp_step_bob 

    pause 1.5

    window show

    h_t "It's eeriely silent here"

    h_t "Quite odd how I hear nothing except my footsteps in such a large forest"

    #show text "HELP ME!" at word_hit((0.5, 0.5)) as impact1 zorder 100
    show text "{font=fonts/Splash-Regular.ttf}{size=100}{color=#ff0000}HELP ME!{/color}{/size}{/font}" at word_hit((0.5, 0.5)) as impact1 zorder 100


    window hide
  
    pause 1.0 

    window show

    h "What was that?!"

    show screen overload_sequence

    with vpunch

    window hide

    menu:
        
        "Stop walking and grab your head":
            stop sound
            h "Ugh what is this cacophony of agony?"

            h "I hear their pain and suffering."

            menu:
                "Turn around to help":
                    "Lysette turned around, concerned."

                    scene black

                    "But what greeted her was just an endless expanse of darkness."

                    "Gone was the forest and its silence."

                    "All she could hear was the screeching of pain and suffering."

                    "Circling around her, threatening to overtake her mind."

                    "The noise grinded her nerves, and Lysette could feel her mind splitting under the deafening pressure."

                    play sound "audio/falling.mp3"

                    "Clutching her head, she stumbled to a nearby tree, smashing her head in the process." 
                    with vpunch

                    show 1death 1

                    #show bloody overlay

                    "Wishing for just a second's reprieve, Lysette continued banging her head until her vision clouded with blood and she could no longer see clearly."

                    play sound "audio/falling.mp3"
                    pause 0.2

                    play sound "audio/falling.mp3"

                    pause 0.2
                    play sound "audio/falling.mp3"

                    pause 0.2
                    play sound "audio/falling.mp3"

                    pause 0.2
                    play sound "audio/falling.mp3"

                    pause 0.2

                    show 1death 2
                    play sound "audio/falling.mp3"

                    pause 0.2
                    play sound "audio/falling.mp3"

                    pause 0.2
                    play sound "audio/falling.mp3"

                    pause 0.2
                    play sound "audio/falling.mp3"

                    pause 0.2

                    show 1death 3
                    play sound "audio/falling.mp3"

                    pause 0.2
                    play sound "audio/falling.mp3"

                    pause 0.2

                    play sound "audio/falling.mp3"

                    pause 0.2
                    show 1death 4

                    play sound "audio/falling.mp3"

                    pause 0.2

                    play sound "audio/falling.mp3"

                    pause 0.2

                    play sound "audio/falling.mp3"

                    pause 0.2
                    show 1death 5

                  

                    window show

                    "But the noises never stopped."

                    "Rather they intensified and continued haunting Lysette's mind until she could no longer endure it."

                    play sound "audio/sword_drawn.mp3" volume 0.5

                    "With shaky but determined hands, Lysette pulled out her sword."

                    h "I'm so sorry chief, I have failed you."

                    h "But my mind has been driven mad by their voices."

                    h "They have infected every inch of my brain and have eroded my will power and pride."

                    h "I can tolerate this torture no more."

                    "Gripping the sword tightly, she brought it to her neck and slashed."

                    #play sound "audio/slashing.mp3"

                    #pause 1.0

                    play sound "stabbing.mp3"

                    "Blood gushed out like a waterfall and Lysette fell to the ground, taking her last breath, free from the noises."

                    window hide

                    pause 1.0

                    window hide

                    hide screen overload_sequence

                    scene bg death_scene

                    pause 2.0

                    return
                  
                "Keep walking":
                    "Despite her desire to help, Lysette determinedly marched forward as the lich was priority."
                    h "I mourn for your souls and wish to offer a prayer."
                    h "Oh dear benevolent Goddess Solaine, please offer salvation to these poor lost souls and guide them to their resting place."
                    h "Let them suffer no more."
                    h "Alas, I am unable to do more to help."
                    g "Don't be down child."
                    g "You are benevolent and the goddess has heard your prayer."
                    g "Worry not about their suffering."
                    jump forest_ending
                    #hide screen overload_sequence

        "Keep walking":
            window show
            "Despite her desire to help, Lysette determinedly marched forward as the lich was priority."
            h "I mourn for your souls and wish to offer a prayer."
            h "Oh dear benevolent Goddess Solaine, please offer salvation to these poor lost souls and guide them to their resting place."
            h "Let them suffer no more."
            h "Alas, I am unable to do more to help."
            g "Don't be down child."
            g "You are benevolent and the goddess has heard your prayer."
            g "Worry not about their suffering."
            jump forest_ending
                    #hide screen overload_sequence
           

label forest_ending:
    hide screen overload_sequence
    #show bg forest at fp_step_zoom(1.0, 1.25, 2.1)
    play sound "audio/footsteps_in_forest.wav"
    show bg forest at fp_step_zoom(1.65, 1.85, 3.4)
    pause 2.5
    
    #show bg forest at fp_step_zoom(1.4, 1.55, 3.4)

    #show bg forest at fp_step_zoom(1.6, 1.75, 2.7)
    #show bg forest at fp_step_zoom(1.8, 1.95, 3.0)
    #h "I can see the end of this forest now."
    jump loopingpoint







