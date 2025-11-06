# SCRIPT OF THE GAME GOES IN THIS FILE ##################################

# CHARACTERS ############################################################

define h = Character("Hero")
define v = Character("Voice")

# IMAGES ################################################################

image dialogue1 = "images/dialogue1.jpg"
image deadending1 = "images/hang1.png"

#########################################################################
# GAME STATES HERE ######################################################
label start:
    default looping = 0
    stop music fadeout 1.0
    scene black with fade

    play music ""
    "-- GAME START"
    "Game starts with a map of the world."
    
    ## Transition to HERO - Appointment Ceremony
    "Accept the Goddess's appointment of you as the HERO to slay the VAMPIRE."

    ## HERO traverses through the forest and arrives before the castle wall
    label loopingpoint:
        "A voice inside HERO's head is introduced."
        "Voice encourages her to enter the castle and kill the VAMPIRE."

        $ loop1_choices_1 = []
        menu loop1_choice_1:
            set loop1_choices_1
            "Excitedly nods and barges in":
                "Excitedly nods and recklessly barges into the castle doors, causing damage and noise."
                jump death_ending_1 # deathendings.rpy

            "Solemnly gazes and steadily opens the entrance":
                "Solemnly gazes at the castle entrance and carefully goes in without making a single noise."
                jump loop1_enterhallway # enterhallway.rpy

            "Hesitates because it's rude to barge in":
                "Hesitates and scratches head because I have been raised right and it's rude to barge into people's homes, even if it's a vampire."
                jump loop1_choice1_response1

            "Shivers and scared to face the vampire":
                "Shivers and takes a step back."
                "The reality of having to slay a vampire finally settling in..."
                jump loop1_choice1_response1

            "Wait.. this happened before" if looping > 0:
                "Voice questions. No, you just got appointed as the Hero."
                jump loop1_choice_1

        label loop1_choice1_response1:
            "Voice whispers:"
            v "You are the hero chosen to save the world."
            v "If the vampire is not killed, then your village, everyone you care about will die!"
            v "So step forward and kill the vampire!"

            "Hero straightens her back and carefully enters the castle"
            jump loop1_enterhallway

    return
