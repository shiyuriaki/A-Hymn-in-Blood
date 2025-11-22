# SCRIPT OF THE GAME GOES IN THIS FILE ##################################

# CHARACTERS ############################################################

define l = Character("Litch")
define h = Character("Hero")
define v = Character("Voice")
define c = Character("Chief")


# IMAGES ################################################################

image dialogue1 = "images/dialogue1.jpg"
image deadending1 = "images/hang1.png"

#########################################################################
# GAME STATES HERE ######################################################
label start:
    default looping = 0
    stop music fadeout 1.0
    scene black with fade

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
