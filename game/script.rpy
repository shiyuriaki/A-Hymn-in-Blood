# SCRIPT OF THE GAME GOES IN THIS FILE ##################################

# CHARACTERS ############################################################

define l = Character("Litch")
define h = Character("Leona")
define v = Character("Voice")
define c = Character("Chief")
define g = Character("Mysterious Voice")


# IMAGES ################################################################

image dialogue1 = "images/dialogue1.jpg"
image deadending1 = "images/hang1.png"
image bg world map = im.Scale("images/bg/map.jpg", config.screen_width, config.screen_height)
image bg ceremony = "images/bg/hero_kneeling.jpg"
image bg forest = im.Scale("images/bg/path.png", config.screen_width, config.screen_height)
image bg door = "images/bg/door.png"
image bg blood = im.Scale("images/bg/blood_splatter.webp", config.screen_width, config.screen_height)
#image bg frame = "gui/overlay/textbox.png"

init python:
    narrator_1st = Character(None, what_italic = True)   #first person POV
    narrator_3rd = Character(None)  #third person POV

#########################################################################
# GAME STATES HERE ######################################################
label start:
    default looping = 0
    stop music fadeout 1.0
    scene black with fade

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg world map with fade #this should be a map of the world #scene bg map

    # These display lines of dialogue.

    window hide

    $ narrator = narrator_3rd

    window show

    "Once upon a time, there existed a village found in utopia, living under the sun's warm embrace"
    
    "Solhaven was its name, a land blessed by the sun where the people were happy and prosperous, knowing neither sickness nor death"

    "Yet the rest of the world unfortunately wasn't so lucky as it was often plagued by misfortune and hardship, residing in infinite darkness"

    "Surrounded by the Forest of Ghosts, only the Village of Solhaven was spared due to the Sun Goddess's blessing"

    "Hence, every century, a hero must be chosen at the goddess's behest to go conquer the beast of Lunaris Castle - the root of this world's misery - in order to protect their paradise"



    scene bg ceremony with fade #this should be replaced with the image of the hero kneeling down to receive the appointment of hero by the village chief  #scene bg kneeling

    c "Leona, here's the holy sword that can purify even the most evil of beings"

    c "Do you swear on your life to accept this duty to eradicate the evil that threatens our village?"

    h "Yes chief, I swear by my life that I won't let you down."
    
    c "Good. May the goddess be with you."

    h "Thank you"

    label forest:
        scene bg forest with fade 

        h "Damn, I actually have no clue how to reach the castle"

        g "I can help with that ^ v ^"

        h "Whoa there, who the hell are you, talking in my head like that"

        g "Relax~ I was sent by the Goddess to help you on your little quest"

        menu:
            #set loop_choice
            "Trust the voice":

                h "Really? That would be really helpful hehe since I have actually never been outside the village before teehee"

                g "No problem~ Just follow my lead and you will have no issues. I can't guarantee otherwise tho...^v^"

                h "Okay then what should I do?"

                g "Just keep going forward and remember, don't stop"
                jump forest_adv
            
            "Question the voice":

                h "Huh? How can I know that you're not lying?"

                g "I'm an all knowing being" 
                
                g "I know about your past, your fears and your shameful little secrets"
                
                g "You don't have the qualifications to question me"

                menu voice_choices:
                    "Believe the voice":
                        h "Fine fuck it. I will choose to believe in you and in the goddess's blessing"

                        g "Good choice ^v^. Now just keep going forward and remember, don't stop"
                        jump forest_adv

                    "Distrust the the voice":
                        h "What the fuck? Not only did you randomly appear in my without permission, you start questioning ME, the hero chosen by the goddess"
                        
                        h "Whatever fuck this, I'm going my way"

                        g "Oh really? Well this is goodbye then ^v^"

                        scene bg blood

                        "YOU DIE..."

                        "GAME OVER"

                        return

    label loopingpoint:
        stop sound
        hide screen overload_sequence
        scene bg door with fade
        h "Finally, I'm at the castle"

        h "This was lowkey a pretty long journey here"

        g "Then, go in and quickly slay the beast. You will be free after that ^v^"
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
