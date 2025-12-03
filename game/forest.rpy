label forest_adv:

    "With renewed determination, Lysette marched into the forest."
    #h "I understand, but it's quite eerie here"
    window hide
    # Step 1
    show bg forest at fp_step_zoom(1.0, 1.05, 0.3), fp_step_bob
    play sound "audio/footsteps_in_forest.wav"
    #pause 0.3

    show bg forest at fp_step_zoom(1.0, 1.15, 1.1)

    show bg forest at fp_step_zoom(1.0, 1.25, 2.1), fp_step_bob 

    show bg forest at fp_step_zoom(1.0, 1.35, 2.5), fp_step_bob 
    #play sound "sfx/footstep.ogg"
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
            window show
            h "Ugh what is this noise"

            g "Remember, don't stop walking ^v^"

            h "Right, I have to focus on my mission."

            h "Sorry, I don't have time to help you guys"
            jump forest_ending

        "Stop walking and turn around":
            stop sound
            window show
            h "What is going on?"

            hide screen overload_sequence

            g "I told you to keep walking"

            window hide

            scene bg death_scene

            pause 2.0

            return

        "Keep walking":
            window show
            g "Good. Keep walking"
            jump forest_ending

label forest_ending:
    show bg forest at fp_step_zoom(1.0, 1.25, 2.1), fp_step_bob
    play sound "audio/footsteps_in_forest.wav"
    h "I can finally see the end of this forest now"
    jump loopingpoint







