# SCRIPT OF THE GAME GOES IN THIS FILE ##################################

# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
# CHARACTERS ############################################################

define e = Character("Eileen")

# IMAGES ################################################################

image dialogue1 = "images/dialogue1.jpg"
image deadending1 = "images/hang1.png"

# GAME STATES HERE ######################################################
label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene black

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    # These display lines of dialogue.

    "GAME START"
    "Game starts with a map of the world."

    "Accept the Goddess' appointment of you as the hero to slay the Vampire."

    menu s1_choice1:
        "excitedly nods & recklessly barge into the castle doors":
            jump deathending
            "death ending"

        "gaze and carefully enter the castle":
            jump dialogue

    label deathending:
        show deadending1 at truecenter
        with fade 

        "You see the vampire hung..."

        $ choice = renpy.call_screen(
            "timed_menu",
            items=[("Kill", "kill"), ("\"Why's the Vampire on the ceiling?\"", "think")],
            timeout=3.0,          # seconds before auto-pick
        )

        if choice == "kill":
            jump killending
        elif choice == "think":
            jump deadending
        else:
            jump deadending            

    label killending:
        "You kill the vampire..."
        "YOU DIE.."
        return

    label deadending:
        "VAMPIRE KILLS YOU"
        "YOU DIE..."
        return

    label dialogue:
        show dialogue1 at truecenter
        with fade
    # This ends the game.

    return
