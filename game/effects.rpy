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
  
    

