""""Inquire about the voice":
                h_t "But what if she's the lich's servant sent to fool me?"


                h "Please excuse my rudeness, Your Excellency."

                h "Even if you know it, allow me to introduce myself."

                h "My name is Lysette Aurindel, the hero chosen by the Village of Solhaven."

                h "May I ask for your name?"

                g "Hmm, sorry about this child but you can only refer to me as Your Excellency for now."

                g "As the Goddess' messenger, I'm afraid I can't disclose the divine name."

                h_t "A great shame"

                h_t "I wonder if she's the goddess' right hand"

                h "I see, Your Excellency."

                h "If if it wouldn't be so rude, may I ask for proof that you are the goddess' messenger?"

                h "The Goddess Solaine is a sacred being in my heart, thus I need to be sure I'm not being deceived."

                g "Hmmm. Provide proof?"

                "Lysette could feel her raising a questioning eyebrow."

                g "Very well. If you don't have faith in the goddess, you're welcome to explore by yourself."

                g "A mere human dares question me?"
                g "I'm afraid you don't have the qualifications yet."

                h "..."

                g "You see, I'm an omniscient entity."
                g "I know all about your past, your fears and your shameful little secrets."
                g "Accept the grace the goddess has offered or you're free to eternally wander around by yourself in the forest, unable to save your village.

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
                        h "In fact, how can I know you aren't the lich's servant?"

                        g "You are quite the rude child, aren't you?"

                        "Lysette could feel the woman chuckling and was about to retort back when suddenly--"

                        #scene black with fade

                        #pause 0.6

                        play sound "audio/jumpscare.mp3"

                        show red_flash:
                            alpha 0.0
                            linear 0.05 alpha 1.0
                            linear 0.15 alpha 0.0
                        with vpunch   # vertical shake

                        pause 0.1

                  
                        

                        show 1death 1 zorder 10

                        "Lysette suddenly felt a sharp burst of pain, spreading from her head all throughout her body."
                        "White hot blazing pain seared through her nervous system, clouding her vision with blood."

                        #play sound "audio/falling.mp3"

                        show 1death 2 zorder 11

                        #pause 0.5
                        play sound "audio/falling.mp3"

                        show 1death 2 zorder 11

                        pause 0.5

                        "Unable to hold on, Lysette collapsed to the ground, her own heartbeat roaring in her ears."

                        window hide
                        #play sound "audio/falling.mp3"

                        #pause 1.0

                        play sound "audio/heart_beat.mp3"

                        show 1death 3 zorder 12
                        pause 0.5
                        show 1death 4 zorder 13
                        pause 0.5
                        show 1death 5 zorder 14
                        pause 0.5

                        "As she laid in her own growing pool of blood surrounded by nothing but the barren land, Lysette could feel death's icy grip on her coming closer and closer until she finally closed her eyes."

                        stop sound

                        window hide
                        scene bg death_scene
                        pause 2.0
                        return"""