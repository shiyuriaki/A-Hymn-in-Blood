label forest_adv:

    "With renewed determination, Lysette marched into the forest."
    window hide
    play sound "audio/footsteps_in_forest.wav"
    show bg forest_entrance at fp_step_zoom(1.0, 2.05, 3.3), fp_step_bob
    pause 1.3
    #h "I understand, but it's quite eerie here"
    # Step 1
    show bg forest at fp_step_zoom(1.0, 1.05, 0.3), fp_step_bob
    #pause 0.3
    show bg forest at fp_step_zoom(1.1, 1.35, 1.1)
    show bg forest at fp_step_zoom(1.4, 1.65, 2.1), fp_step_bob 
    show bg forest at fp_step_zoom(1.0, 1.35, 2.5), fp_step_bob 
    pause 1.5
    window show

    h_t "It's eerily silent here."
    h_t "Quite odd how I hear nothing except my footsteps in such a large forest."

    #show text "HELP ME!" at word_hit((0.5, 0.5)) as impact1 zorder 100
    show text "{font=fonts/Splash-Regular.ttf}{size=100}{color=#ff0000}HELP ME!{/color}{/size}{/font}" at word_hit((0.5, 0.5)) as impact1 zorder 100


    window hide
    pause 1.0 
    window show

    h "{sc=2}What was that?!"

    show screen overload_sequence
    with vpunch
    window hide

    menu:
        
        "Stop walking and grab your head":
            stop sound
            h "{sc=2}Ugh what is this cacophony of agony?"
            h "{sc=2}I hear their pain and suffering."

            menu:
                "Turn around to help":
                    "Lysette turned around, concerned."

                    scene black
                    play sound "audio/ear_ringing.mp3"
                    pause 1.3
                    window show
                    "But what greeted her was just an endless expanse of darkness."
                    jump madness_ending
                  
                "Keep walking":
                    "Despite her desire to help, Lysette determinedly marched forward as the lich was priority."
                    h "I mourn for your souls and wish to offer a prayer."
                    h "Oh dear benevolent Goddess Solaine, please offer salvation to these poor lost souls and guide them to their resting place."
                    h "Let them suffer no more."
                    h "Alas, I am unable to do more to help."
                    
                    g "Don't be down child."
                    g "You are benevolent and the goddess has heard your prayer."
                    g "Worry not about their suffering."
                    
                    h "Thank the goddess."
                    window hide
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
            window hide
            jump forest_ending
                    #hide screen overload_sequence
           
label forest_ending:
    hide screen overload_sequence with dissolve
    #show bg forest at fp_step_zoom(1.0, 1.25, 2.1)
    play sound "audio/footsteps_in_forest.wav"
    show bg forest at fp_step_zoom(1.5, 1.95, 5.0)
    pause 5.0
    
    #show bg forest at fp_step_zoom(1.4, 1.55, 3.4)

    #show bg forest at fp_step_zoom(1.6, 1.75, 2.7)
    #show bg forest at fp_step_zoom(1.8, 1.95, 3.0)
    #h "I can see the end of this forest now."
    jump loopingpoint







