# SCRIPT OF THE GAME GOES IN THIS FILE ##################################

image ctc_blink:
    "gui/ui_ctc.png"
    zoom 0.05 yalign 0.95 xalign 0.86 #Adjust these numbers to fit your own textbox
    linear 0.75 alpha 1.0
    linear 0.75 alpha 0.5
    repeat

# CHARACTERS ############################################################

define v = Character("Lich")
define s = Character("Solaine")
define h = Character(
    "Lysette",
    who_color="#ffffff",
    who_outlines=[(3, "#29201F", 0, 0)],
    ctc="ctc_blink",
    ctc_position="fixed",
)

define h_t = Character(
    "Lysette",
    who_color="#ffffff",
    who_outlines= [(3, "#29201F", 0, 0)],
    what_italic = True,
    what_color = "#b9dbed",
    what_prefix = "(",
    what_suffix = ")",
    ctc="ctc_blink",
    ctc_position="fixed",
)

define c = Character(
    "Chief",
    who_color="#ffffff",
    who_outlines=[(3, "#29201F", 0, 0)],
    ctc="ctc_blink",
    ctc_position="fixed",
)

define g = Character(
    "Mysterious Voice",
    who_color="#ffffff",
    who_outlines=[(3, "#29201F", 0, 0)],
    ctc="ctc_blink",
    ctc_position="fixed",
)

# IMAGES ################################################################

## TEMPORARY
image dialogue1 = "images/dialogue1.jpg"
image cg deadending1 = im.Scale("images/hang1.png", config.screen_width, config.screen_height)
image vamp_hung = im.Scale("images/hung.png", config.screen_width, config.screen_height)
image bg room = im.Scale("images/CGs/hung/hung_bg.png", config.screen_width, config.screen_height)

## BACKGROUNDS
#image bg world map = im.Scale("images/bg/map.png", config.screen_width, config.screen_height)
image bg world map = im.Scale("images/bg/map.png", config.screen_width, config.screen_height)
image bg ceremony = "images/bg/hero_kneeling.jpg"
image bg forest = im.Scale("images/bg/path.png", config.screen_width, config.screen_height)
image bg vamp_killed = im.Scale("images/bg/killed.png", config.screen_width, config.screen_height)
image bg door = "images/bg/door.png"
image bg failed_ending1 = im.Scale("images/bg/dead2.png", config.screen_width, config.screen_height)
image bg failed_ending2 = im.Scale("images/bg/dead3.png", config.screen_width, config.screen_height)
image bg forest_entrance = im.Scale("images/bg/forest_entrance.png", config.screen_width, config.screen_height)

image cg blood_spill = im.Scale("images/blood-dripping.webp", config.screen_width, config.screen_height)
image bg l_coughing = im.Scale("images/bg/coughing.png", config.screen_width, config.screen_height)
image bg l_dying = im.Scale("images/bg/dying.png", config.screen_width, config.screen_height)
image bg hallway = im.Scale("images/bg/hallway.png", config.screen_width, config.screen_height)

# CUTSCENES ################################################################
# Ceremony
image ceremony = im.Scale("images/CGs/ceremony", config.screen_width, config.screen_height)

# lich SWING
image swing = im.Scale("images/CGs/swing", config.screen_width, config.screen_height)

# lich HUNG
# image hung = im.Scale("images/CGs/hung", config.screen_width, config.screen_height)

# lich KILLED SCENE
image vampdeath = im.Scale("images/CGs/death", config.screen_width, config.screen_height)

# OVERLAYS ###############################################################
#image bg frame = "gui/overlay/textbox.png"

# Blood overlays
image 1death = im.Scale("images/1death", config.screen_width, config.screen_height)   

# Flash overlays
image white_flash = Solid("#ffffff")
image red_flash = Solid("#a41a1a")   # optional, for a bloody flash

# Sword drawn overlays
image sword_drawn = im.Scale("images/overlays/sword_drawn.png", config.screen_width, config.screen_height)

# OTHER ###############################################################
init python:
    narrator_1st = Character(None, what_italic = True)   #first person POV
    narrator_3rd = Character(None)  #third person POV

## SPLASH SCREEN IN BEGINNING ###############################################################
image splash = "bubblesharks_studio.png"
label splashscreen:
    scene black
    with Pause(1)
    show splash at center
    play sound "audio/bubble.mp3"
    with dissolve
    with Pause(2)
    scene black with dissolve
    with Pause(2)
    return

#########################################################################
# GAME STATES HERE ######################################################
label start:
    #default looping = 0
    stop music fadeout 1.0
    scene black with fade

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg world map with fade #this should be a map of the world #scene bg map
    pause 1.5

    # These display lines of dialogue.
    $ narrator = narrator_3rd
    play music "audio/unmeinowaltz.mp3" fadein 1.0

    "In a far faraway world, there once existed a land blessed by the Sun Goddess Solaine."
    "Her presence illuminated all of Yunara and breathed life into the world."
    "Under her reign, the people enjoyed endless harvest and long healthy lives."
    "But then one day, the goddess vanished and with her departure, so did her blessing disappear."
    "In a matter of seconds, there was no food, water, nor shelter and the people started falling sick."
    #"With one person came a hundred and the plague spread instantly like wildfire"
    "One person became a hundred and the plague spread instantly like wildfire."
    "The world fell into eternal darkness for a millenia to come."
    #transition image
    scene bg world map:
        xalign 1.0
        yalign 1.0
        linear 4.0 xalign 0.95 yalign 0.95 zoom 2.0 
    "In a small tucked away corner of the world was the Village of Solhaven."
    "They were a group of devoutees worshipping the Goddess Solaine."
    "Even in the time of darkness, they were still blessed with the sun's warm embrace."
    "The villagers lived in absolute utopia, knowing neither sickness nor misery."
    "But Solhaven had a tradition."
    scene bg world map:
        xalign 0.95
        yalign 0.95
        zoom 2.0
        linear 5.0 xalign 0.05 yalign 0.05
    "A hero had to be chosen every century to go slay a creature of evil."
    "A dreadful lich residing at Lunaris Castle, rumored to be the root of this world's misery."
    "It had existed since the beginning of the goddess's disappearance."
    "Continuing to resurrect every century."
    stop music fadeout 1.0

    #"Its presence threatened the safety of Solhaven"
    #"Thus, it's fated to be slain"
    #"Once upon a time, there existed a village found in utopia, living under the sun's warm embrace"
    #"Solhaven was its name, a land blessed by the sun where the people were happy and prosperous, knowing neither sickness nor death"
    #"Yet the rest of the world unfortunately wasn't so lucky as it was often plagued by misfortune and hardship, residing in infinite darkness"
    #"Surrounded by the Forest of Ghosts, only the Village of Solhaven was spared due to the Sun goddess's blessing"
    #"Hence, every century, a hero must be chosen at the goddess's behest to go conquer the beast of Lunaris Castle - the root of this world's misery - in order to protect their paradise"

    scene ceremony 1:
        zoom 0.5 
    with Fade(0.5, 1.0, 2.0) #this should be replaced with the image of the hero kneeling down to receive the appointment of hero by the village chief  #scene bg kneeling
    c "Lysette Aurindel, you have been chosen."
    c "The goddess has appointed you as our village's hero."
    c "At the top of the mountain in Castle Lunaris, there lurks a lich."
    c "Its presence greatly threatens the safety of Solhaven."
    c "Thus, it is destined to be slain as we are the children of the Goddess Solaine."
    c "You must march up to Castle Lunaris and take down the lich, even at the cost of your life!"
    c "Do you  accept this duty?"

    h "Yes, chief."

    c "Take this holy sword Claidheamh Solius as it can purify even the wretched undead."
    c "Make sure to trust no one but yourself."
    c "There is no guessing what exists beyond our vilage."
    h "Thank you, chief. I swear by the knight's honor that I will kill the lich."

    c "Good. May the goddess be with you."

    h "Thank you."

    label forest:
        scene bg forest_entrance with fade 

        "With fire burning in her chest, Lysette quickly packed her bags, grabbed her newly acquired sword and set out, determined to save her village."
        "But the moment she stepped outside, her steps slowly came to a halt as color started to drain from her surroundings."
        "The temperature also drastically dropped and the chill was bone piercing."
        #"The temperature cooled and Lysette felt cold for the first time in her life."
        #"The chill was bone piercing and Lysette quickly found herself freezing."
        "The sky was pitch black with no sun to be seen and there was an endless expanse of forest, its boundaries stretching beyond the horizon."
        "It was a stark difference from the Village of Solhaven, where the sky was blue and the sun always shined."
        "Worry quickly settled into Lysette as this was unlike what she had anticipated."

        h_t "I didn't expect the outside world to be this different... a colorless desolate jungle."
        h_t "Not good. If I don't navigate through this forest quickly, I will soon freeze to death."
        #h_t "Not good. I don't know how to navigate through this forest and certainly don't have the luxury to waste time."
        h "Oh Goddess Solaine. What should I do?"

        play sound "audio/goddess_entrance.mp3"

        g "I can help you with that."

        "A gentle mature woman's voice rang in Lysette's head, reminding her of own mother's voice."

        "It brought a warmth to her that instinctively made Lysette want to rely on her."

        #"A mature woman's voice rang in Lysette's head, her tone laced with amusement."

        h "...Who are you?"

        g "Relax my child. The goddess has heard of your troubles and sent me to help you on your little quest."

        #g "Relax my child. I was sent by the goddess to help you on your little quest."

        "Lysette could almost imagine her smiling down at her."

        h_t "The goddess has heard heard my plea?"

        h_t "Oh I am honored but so ashamed that I have troubled her."

        #h_t "She claims the goddess sent her to me."
        #h_t "I would be honored to receive her favor."
        #h_t "But how can I know if she's telling the truth?"

        menu:
            "Greet the voice":
                "Lysette knelt down with her head bowing, greeting the mysterious voice."

                h "I am honored to be in your presence, Your Excellency."
                h "My name is Lysette Aurindel, the hero chosen by the Village of Solhaven to slay the lych."
                h "You help is greatly apprecieted as I have never explored outside the village before."

                g "Worry not child. As long as you follow my lead, I guarantee you will meet no accidents."

                h "Thank you, Your Excellency."
                h "I need your guidance on crossing this forest."

                g "That is simple."
                g "All you have to do is keep going forward."
                g "But remember, don't stop walking once you have entered the forest."

                h "I understand."

                jump forest_adv
            
            "Inquire about the voice":
                h_t "But what if she's the lich's servant sent to fool me?"


                h "Please excuse my rudeness, Your Excellency."

                h "Even if you know it, allow me to introduce myself."

                h "My name is Lysette Aurindel, the hero chosen by the Village of Solhaven."

                h "May I ask for your name?"

                g "Hmm, sorry about this child but you can only refer to me as Your Excellency for now."

                g "As the Goddess' messenger, I'm afraid I can't disclose the divine name."

                h "A great shame"

                h_t "I already know of the goddess' name"

                h_t "What is so special about a messenger's name that it can't be disclosed?"

                h "I see, Your Excellency."

                h "If it wouldn't be so rude, may I ask for proof that you are the goddess' messenger?"

                h "The Goddess Solaine is a sacred being in my heart, thus I need to be sure I'm not being deceived."

                g "Hmmm. Provide proof?"

                "Lysette could feel her raising a questioning eyebrow."

                g "The goddess is an omniscient being."

                g "It was due to your plea for help that I have been sent here."

                g "If you believe my presence here is unnecessary, then I shall take my leave."

                #g "Very well. If you don't have faith in the goddess, you're welcome to explore by yourself."

                #"""g "A mere human dares question me?"
                #g "I'm afraid you don't have the qualifications yet."

                #h "..."

                #g "You see, I'm an omniscient entity."
                #g "I know all about your past, your fears and your shameful little secrets."
                #g "Accept the grace the goddess has offered or you're free to eternally wander around by yourself in the forest, unable to save your village."""

                menu voice_choices:
                    "Believe the voice":

                        "Lysette quickly knelt down with her head bowed."

                        h "Forgive me for my impudence, Your Excellency."
                        h "I didn't mean to offend you."
                        h "I simply adore the goddess so much."
                        h "But I believe you and in the goddess' grace."
                        h "I hope you accept my dearest apologies and please lend me your wisdom on this journey."

                        g "Apologies accepted. But next time, your insolence won't be forgiven."
                        g "Now, go forward and don't stop once you start walking."

                        jump forest_adv

                    "Distrust the voice":
                        h "..."
                        h "Forgive me for my insolence."
                        h "But do you suggest that I have so little ability that I require your assistance?"
                        h "That the goddess has made a mistake in choosing ME, to be the hero?"
                        h "I'm afraid I can't accept a voice that appeared out of nowhere as the goddess' messenger."
                        #h "In fact, how can I know you aren't the lich's servant?"

                        #g "You are quite the rude child, aren't you?"
                        g "..."
                        g "Very well. If you don't have faith in the goddess' grace, then you are welcome to explore by yourself."
                        "The mysterious voice held a tone of disappointment but Lysette paid no heed."

                        "She was relieved to have removed an unknown source of tumor from her mind when suddenly--"

                        "Back was the bone chilling coldness she felt at the beginning."
                        "But stronger and more vengeful."

                        "Lyzette tried to fight back against the cold by running forward desperately, hoping to fight off the cold."
                        window hide

                        play sound "audio/running.mp3"
                        show bg forest_entrance at fp_step_zoom(1.0, 2.05, 3.3), fp_step_bob
                        pause 1.3
                        
                        

                        #show bg forest_entrance at fp_step_zoom(1.1, 1.35, 1.1)

                        #show bg forest_entrance at fp_step_zoom(1.4, 1.65, 2.1), fp_step_bob 

                        #show bg forest_entrance at fp_step_zoom(1.0, 1.35, 2.5), fp_step_bob 

                        scene black
                        pause 1.3
                        window show
                        "But what greeted her was just an endless expanse of darkness."
                        show screen overload_sequence

                        "Gone was the forest and its silence."
                        

                        #with vpunch

                        "All she could hear was the screeching of pain and suffering."

                        "Circling around her, threatening to overtake her mind."

                        "The noise grinded her nerves, and Lysette could feel her mind splitting under the deafening pressure."

                        play sound "audio/falling.mp3"

                        "Clutching her head, she stumbled to a nearby tree, smashing her head in the process." 
                        with vpunch

                        show 1death 1

                        #show bloody overlay

                        "Wishing for just a second's reprieve, Lysette continued banging her head until her vision clouded with blood and she could no longer see clearly."

                        play sound "audio/falling.mp3"
                        pause 0.2

                        play sound "audio/falling.mp3"

                        pause 0.2
                        play sound "audio/falling.mp3"

                        pause 0.2
                        play sound "audio/falling.mp3"

                        pause 0.2
                        play sound "audio/falling.mp3"

                        pause 0.2

                        show 1death 2
                        play sound "audio/falling.mp3"

                        pause 0.2
                        play sound "audio/falling.mp3"

                        pause 0.2
                        play sound "audio/falling.mp3"

                        pause 0.2
                        play sound "audio/falling.mp3"

                        pause 0.2

                        show 1death 3
                        play sound "audio/falling.mp3"

                        pause 0.2
                        play sound "audio/falling.mp3"

                        pause 0.2

                        play sound "audio/falling.mp3"

                        pause 0.2
                        show 1death 4

                        play sound "audio/falling.mp3"

                        pause 0.2

                        play sound "audio/falling.mp3"

                        pause 0.2

                        play sound "audio/falling.mp3"

                        pause 0.2
                        show 1death 5

                    

                        window show

                        "But the noises never stopped."

                        "Rather they intensified and continued haunting Lysette's mind until she could no longer endure it."

                        play sound "audio/sword_drawn.mp3" volume 0.5

                        "With shaky but determined hands, Lysette pulled out her sword."

                        h "I'm so sorry chief, I have failed you."

                        h "But my mind has been driven mad by their voices."

                        h "They have infected every inch of my brain and have eroded my will power and pride."

                        h "I can tolerate this torture no more."

                        "Gripping the sword tightly, she brought it to her neck and slashed."

                        #play sound "audio/slashing.mp3"

                        #pause 1.0

                        play sound "stabbing.mp3"

                        "Blood gushed out like a waterfall and Lysette fell to the ground, taking her last breath, free from the noises."

                        window hide

                        pause 1.0

                        window hide

                        hide screen overload_sequence

                        scene bg death_scene

                        pause 2.0

                        return

                       


                        

                        #"But this time, it came back stronger and more vengeful."

                        ""

                        #"Lysette could feel the woman chuckling and was about to retort back when suddenly--"

                        #scene black with fade

                        #pause 0.6

                        #play sound "audio/jumpscare.mp3"

                        #show red_flash:
                        #   alpha 0.0
                        #  linear 0.05 alpha 1.0
                        # linear 0.15 alpha 0.0
                        #with vpunch   # vertical shake

                        #pause 0.1

                        #h "{sc}{size=+30}Kheh arghhh..."
                        

                        #show 1death 1 zorder 10

                        #"Lysette suddenly felt a sharp burst of pain, spreading from her head all throughout her body."
                        #"White hot blazing pain seared through her nervous system, clouding her vision with blood."

                        #play sound "audio/falling.mp3"

                        #show 1death 2 zorder 11

                        #pause 0.5
                        #play sound "audio/falling.mp3"

                        #show 1death 2 zorder 11

                        #pause 0.5

                        #"Unable to hold on, Lysette collapsed to the ground, her own heartbeat roaring in her ears."

                        #window hide
                        #play sound "audio/falling.mp3"

                        #pause 1.0

                        #play sound "audio/heart_beat.mp3"

                        #show 1death 3 zorder 12
                        #pause 0.5
                        #show 1death 4 zorder 13
                        #pause 0.5
                        #show 1death 5 zorder 14
                        #pause 0.5

                        #"As she laid in her own growing pool of blood surrounded by nothing but the barren land, Lysette could feel death's icy grip on her coming closer and closer until she finally closed her eyes."

                        #stop sound

                        #window hide
                        #scene bg death_scene
                        #pause 2.0
                        #return

    label loopingpoint:
        stop sound
        hide screen overload_sequence
        scene bg door with fade
        h "At last, I have arrived at the castle."
        h "This journey certainly hasn't been a short one."

        g "You have done well coming this far, my child."

        h "Thank you, Your Excellency."

        g "But don't relax yet, the beast is very close."

        g "You will come face to face with it soon."

        g "Just remember, don't be swayed by its words as the lich is often deceitful and takes advantage of the naivety of kind souls like yourself."

        h "I will keep it in mind."
        
        window hide

        $ loop1_choices_1 = []
        menu loop1_choice_1:
            set loop1_choices_1
            "Excitedly nods and barges in":

                scene black
                window show


                "Lysette impatiently pushed open the castle door and barged in, only to be be greeted with pitch darkness."

                "It didn't have much detterent on Lysette, who had been through the nightmare forest and had become accustomed to the dark."

                #"Unfortunately, it didn't have much of an effect on Lysette, who had been through the nightmare forest and had become accustomed to the dark."

                "Unable to contain her excitement, she recklessly rushed ahead, leaving dust in her trails."
                play sound "audio/running.mp3"
                pause 3.0

                "Only to stumble into a vase and trip over, crashing into it."

                #"By recklessly rushing ahead in compelete darkness, she stumbles and crashes, causing a lot of damage"
                play sound "audio/glass_breaking.wav"
                pause 2.0

                "Lysette quickly gathered herself and got up rubbing her head."

                h "Ouch, what did I bump into? Oohh, that stings"

                h "I think I'm bleeding."

                g "Hurry, the lich is right beyond this wall."

                g "You must quickly reach her before she flees after the noise you made."

                h "Right. I don't have the luxury to waste time on this."

                window hide
                play sound "audio/footsteps_in_forest.wav"
                pause 3.0
                stop sound
                jump death_ending_1 # deathendings.rpy

            "Solemnly gazes ahead and steadily opens the entrance":
                jump loop1_enterhallway # enterhallway.rpy

            "Hesitates because it's rude to barge in":
                window show
                h "It's rude to barge into someone's house."

                h "I feel guilty, even if it belongs to a wretched lich."

                g "Nuh-uh. Stop right there. Remember, that lich is the source of this world's calamity."

                g "If you don't slay it now, your family and loved ones will all die soon."

                g "So stop hesitating and GO IN!"
                window hide

                jump loop1_enterhallway

            "Shivers and takes a deep breath":
                #window hide
                play sound "audio/deep_breathing.mp3"
                pause 3.0
                window show
                h "I can't believe today's the day I slay a lich"

                h "Ohh, I can feel my heart racing"

                g "No need to worry Lysette"

                g "You have been chosen by the goddess, meaning you're special"

                g "This trivial task should be nothing to you"

                g "Although, if you do delay, who knows what will happen to your dearest family and friends"

                h "Right, I don't have time to waste"

                window hide
                
                jump loop1_enterhallway

    return
