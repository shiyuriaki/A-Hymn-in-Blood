## DEATH ENDING 1
label death_ending_1:
    "Enters a large hallway with a trail of blood leading to another large door"
    "Hero pushes open door and the vampire suddenly drops from the ceiling."
    play music "audio/reitougohan_organ.mp3" fadein 1.0
    scene deadending1:
        zoom 0.9
    with fade

    "Hero is shocked and takes a step back, stepping on another item and breaking it."
    "Voice whispers to deal the final blow since the vampire is unconscious. Now's the perfect chance!"

    menu(time=3.0, timeout="too_slow"):
        "Hero takes out her sword and lunges forward to kill the princess":
            scene black
            with vpunch
            pause 2.0
            scene deadending1 with Dissolve(2.0)
            "The vampire's body is now bloody and gory."
            "The hero is repulsed but glad that it's finally over"

            "Hero feels a sharp pain in her chest and suddenly coughs up blood, falling to the floor."

            h "Huh, what's happening?"

            scene black with fade
            "YOU DIED"
            jump loopingpoint

        "Wait, why's the vampire in this state?":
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