# SCRIPT OF THE GAME GOES IN THIS FILE ##################################

# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
# CHARACTERS ############################################################

define l = Character("Litch")
define h = Character("Hero")
define v = Character("Voice")
define c = Character("Chief")


# IMAGES ################################################################

image dialogue1 = "images/dialogue1.jpg"
image deadending1 = "images/hang1.png"

# GAME STATES HERE ######################################################
label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene black #this should be a map of the world

    # These display lines of dialogue.

    "Once upon a time, there existed a village found in utopia. It was a land blessed by the sun where the people were happy and prosperous."

    "But there is a tradition in this village that once every century, a hero must be chosen to go conquer a great evil for the safety of the village's prosperity."

    scene yellow with fade #this should be replaced with the image of the hero kneeling down to receive the appointment of hero by the village chief

    c "MC, you have been chosen by the Goddess as the hero who will save this world from descruction. Here's the holy sword that can purify even the most evil of beings."

    c "Do you swear on your life to accept this duty and eradicate the evil that threatens our village?"

    h "Yes chief, I swear on my life and the goddess's honor that I will complete this task. I won't let you down."
    
    c "Good. May the goddess be with you."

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
