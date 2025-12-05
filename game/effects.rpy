

# Slight forward zoom (camera moves ahead)
transform fp_step_zoom(zoom_from=1.0, zoom_to=1.05, t=0.3):
    xalign 0.5
    yalign 0.5
    zoom zoom_from
    linear t zoom zoom_to

# Small vertical bump per step (like your head bobbing)
transform fp_step_bob:
    yoffset 0
    linear 0.08 yoffset -5
    linear 0.08 yoffset 0

transform word_hit(pos=(0.5, 0.5)):
    xalign pos[0]
    yalign pos[1]
    alpha 0.0
    zoom 0.2

    linear 0.12 alpha 1.0 zoom 1.3  # slam in
    linear 0.15 zoom 1.0            # settle
    pause 0.15
    linear 0.2 alpha 0.0            # fade out

transform overload_word(pos=(0.5, 0.5)):
    xalign pos[0]
    yalign pos[1]
    alpha 0.0
    zoom 0.2

    linear 0.10 alpha 1.0 zoom 1.3
    linear 0.15 zoom 1.0
  
transform stretch_full:
    xysize (config.screen_width, config.screen_height)

transform elongated_bg:
        xalign 0.5
        yalign 0.5
        yzoom 1.0
        #yoffset -90

transform shock_zoom:
    xalign 0.5
    yalign 0.5
    zoom 1.2                 # start slightly zoomed in
    linear 0.20 zoom 1.0     # quickly zoom out to normal
    
# Girl falls from above and lands in front of player
transform girl_fall_in:
    xalign 0.5        # center horizontally
    yalign -0.5       # start well above the top of the screen
    zoom 0.9          # a bit smaller at the start

    linear 0.35 yalign 0.5 zoom 1.05   # fall down to center & overshoot zoom
    linear 0.10 zoom 1.0               # settle to normal size

transform stumble_cam:
    zoom 1.2
    xoffset 0
    yoffset 0

    # quick lurch left + down
    linear 0.12 xoffset -40 yoffset 25
    # sway right + up
    linear 0.14 xoffset 30 yoffset -15
    # sway left again, a bit weaker
    linear 0.16 xoffset -20 yoffset 10
    # settle, but not perfectly stable
    linear 0.20 xoffset 10 yoffset 0

transform fp_step_sequence: 
    zoom 1.0

    # step forward 1
    linear 0.12 zoom 1.15
    # step forward 2
    linear 0.12 zoom 1.25
    # step forward 3
    linear 0.12 zoom 1.35

transform fall_down:
    anchor (0.5, 0.5)
    pos (0.6, 0.7)        # roughly your xalign/yalign
    zoom 1.2
    rotate 0
    xoffset 0
    yoffset 0

    # tiny anticipation – body starts to tip
    easeout 0.10 rotate 10 yoffset -10

    # main fall – rotate and drop down
    parallel:
        easeout 0.35 rotate 75
    parallel:
        easeout 0.35 yoffset 400
    parallel:
        easeout 0.35 xoffset 40
        # small sideways drift as they fall




