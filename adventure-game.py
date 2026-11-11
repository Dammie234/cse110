# Author: Damilare Adewunmi

# Purpose: Darkwood Forest is a text-based adventure where every decision changes your journey and can lead you toward treasure, escape, or danger.

# Creativity: Rather than making a simple three-question game just to satisfy the rubric, I made it feel like a small real adventure game while still deliberately demonstrating the Python concepts. I made MATCH / FLASHLIGHT opening, but expand the story into a mysterious forest adventure with multiple endings, more than two choices, traps, inventory, and different paths.


print("=" * 70)
print("       ADVENTURE PROGRAM: THE MYSTERY OF DARKWOOD")
print("=" * 70)
print()
print(
    "You have been walking through Darkwood Forest for hours.\nAn old legend says that a mysterious treasure is hidden\nsomewhere deep inside the forest.\nYour mission is to find the treasure and escape safely."
)
print()

choice1 = input(
    "You find two items on the ground: a MATCH or a FLASHLIGHT.\nWhich one do you pick up? "
)

# FIRST LEVEL
if choice1.lower() == "match":
    print()
    print(
        "You pick up the match and strike it.\nFor a moment, the forest lights up.\nYou suddenly see a huge grizzly bear standing nearby!\nThe match burns out."
    )

    choice2 = input("What will you do? RUN, HIDE, or CLIMB? ")

    # SECOND LEVEL - MATCH
    if choice2.lower() == "run":
        print()
        print(
            "You run as fast as you can through the forest.\nThe bear chases you until you reach an old wooden bridge."
        )

        choice3 = input("Do you CROSS the bridge or WAIT for the bear? ")

        # THIRD LEVEL - MATCH -> RUN
        if choice3.lower() == "cross":
            print()
            print(
                "You carefully cross the bridge.\nOn the other side, you discover an abandoned cabin."
            )

            choice4 = input("Do you ENTER the cabin or SEARCH around it? ")

            # FOURTH LEVEL
            if choice4.lower() == "enter":
                print()
                print(
                    "You enter the cabin and discover an old map.\nThe map leads you directly to a treasure chest."
                )
                print()
                print("TREASURE ENDING!\nYou found the legendary treasure!")

            elif choice4.lower() == "search":
                print()
                print(
                    "You search around the cabin.\nBehind the cabin, you discover a secret tunnel.\nThe tunnel leads safely out of the forest."
                )
                print()
                print(
                    "SECRET TUNNEL ENDING!\nYou escaped Darkwood through a hidden tunnel."
                )

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        elif choice3.lower() == "wait":
            print()
            print(
                "You hide near the bridge and wait.\nEventually, the bear loses interest and walks away.\nYou notice a mysterious blue light in the forest."
            )

            choice4 = input("Do you FOLLOW the blue light or AVOID it? ")

            if choice4.lower() == "follow":
                print()
                print(
                    "You follow the blue light.\nIt leads you to an ancient stone circle.\nA glowing crystal is sitting in the center."
                )
                print()
                print(
                    "MAGICAL CRYSTAL ENDING!\nYou discovered the mysterious crystal of Darkwood."
                )

            elif choice4.lower() == "avoid":
                print()
                print(
                    "You decide to avoid the strange light.\nYou continue walking and find a ranger station.\nThe ranger helps you leave the forest."
                )
                print()
                print("RANGER ENDING!\nYou escaped Darkwood safely.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        else:
            print()
            print("That is not a valid choice.\nThe adventure ends.")

    elif choice2.lower() == "hide":
        print()
        print(
            "You hide behind a large tree.\nThe bear walks past without seeing you.\nYou then hear someone calling for help."
        )

        choice3 = input("Do you HELP, INVESTIGATE, or IGNORE the sound? ")

        # THIRD LEVEL - MATCH -> HIDE
        if choice3.lower() == "help":
            print()
            print(
                "You follow the voice and find a lost explorer.\nThe explorer says he knows the location of the treasure."
            )

            choice4 = input("Do you TRUST the explorer or TAKE his map? ")

            if choice4.lower() == "trust":
                print()
                print(
                    "You trust the explorer.\nTogether, you follow a secret trail to the treasure."
                )

                print()
                print("FRIENDSHIP ENDING!\nYou found the treasure with a new friend.")

            elif choice4.lower() == "take":
                print()
                print(
                    "You take the explorer's map and leave him behind.\nThe map leads you into a dead end."
                )

                print()
                print("LOST ENDING!\nYou became lost in Darkwood.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        elif choice3.lower() == "investigate":
            print()
            print("You investigate the strange sound.\nYou discover an injured wolf.")

            choice4 = input("Do you FOLLOW the wolf or LEAVE it? ")

            if choice4.lower() == "follow":
                print()
                print(
                    "You follow the wolf through the forest.\nIt leads you to a hidden waterfall.\nBehind the waterfall is a safe path out."
                )
                print()
                print("WOLF GUIDE ENDING!\nThe wolf helped you escape Darkwood.")

            elif choice4.lower() == "leave":
                print()
                print(
                    "You leave the wolf and continue alone.\nYou eventually find your way home."
                )
                print()
                print("SUNRISE ENDING!\nYou survived Darkwood Forest.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        elif choice3.lower() == "ignore":
            print()
            print(
                "You ignore the voice and continue walking.\nUnfortunately, you walk deeper into the forest.\nYou eventually realize that you are completely lost."
            )
            print()
            print("LOST ENDING!\nYour adventure ends in Darkwood.")

        else:
            print()
            print("That is not a valid choice.\nThe adventure ends.")

    elif choice2.lower() == "climb":
        print()
        print(
            "You climb a tall tree to escape the bear.\nFrom the top, you see three possible destinations."
        )

        choice3 = input("Do you go to the CAMPFIRE, CASTLE, or RIVER? ")

        # THIRD LEVEL - MATCH -> CLIMB
        if choice3.lower() == "campfire":
            print()
            print(
                "You walk toward the campfire.\nYou discover a group of friendly travelers."
            )

            choice4 = input("Do you JOIN them or CONTINUE alone? ")

            if choice4.lower() == "join":
                print()
                print(
                    "You join the travelers.\nThey know a safe route out of Darkwood."
                )
                print()
                print("TRAVELER ENDING!\nThe travelers help you escape.")

            elif choice4.lower() == "continue":
                print()
                print(
                    "You thank the travelers and continue alone.\nYou eventually reach the main road."
                )

                print()
                print("ROAD ENDING!\nYou successfully escaped Darkwood.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        elif choice3.lower() == "castle":
            print()
            print(
                "You walk toward a mysterious castle.\nThe doors open by themselves.\nInside, you find a golden key."
            )

            choice4 = input("Do you TAKE the key or LEAVE the castle? ")

            if choice4.lower() == "take":
                print()
                print(
                    "You take the golden key.\nA secret door opens beneath the throne.\nYou discover a chest full of treasure."
                )

                print()
                print(
                    "CASTLE TREASURE ENDING!\nYou found the castle's legendary treasure."
                )

            elif choice4.lower() == "leave":
                print()
                print(
                    "You decide the castle is too mysterious.\nYou leave and eventually find your way home."
                )
                print()
                print("CASTLE ESCAPE ENDING!\nYou survived the mysterious castle.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        elif choice3.lower() == "river":
            print()
            print(
                "You walk toward the river.\nYou discover a small canoe tied to a tree."
            )

            choice4 = input("Do you USE the canoe or WALK along the river? ")

            if choice4.lower() == "use":
                print()
                print(
                    "You get into the canoe.\nThe river carries you safely out of the forest."
                )
                print()
                print("CANOE ENDING!\nYou escaped Darkwood by canoe.")

            elif choice4.lower() == "walk":
                print()
                print(
                    "You follow the river on foot.\nEventually, you discover a bridge.\nThe bridge leads to the main road."
                )
                print()
                print("BRIDGE ENDING!\nYou escaped Darkwood by following the river.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        else:
            print()
            print("That is not a valid choice.\nThe adventure ends.")

    else:
        print()
        print("That is not a valid choice.\nThe adventure ends.")


elif choice1.lower() == "flashlight":
    print()
    print(
        "You pick up the flashlight and turn it on.\nA narrow pathway appears in front of you.\nYou also hear something moving in the trees."
    )

    choice2 = input(
        "Do you FOLLOW the path, LOOK in the trees, or TURN OFF the flashlight? "
    )

    # SECOND LEVEL - FLASHLIGHT
    if choice2.lower() == "follow":
        print()
        print(
            "You follow the pathway.\nAfter walking for a while, you find an old sign.\nThe sign points toward three destinations."
        )

        choice3 = input("Do you go to the VILLAGE, RIVER, or MOUNTAIN? ")

        # THIRD LEVEL - FLASHLIGHT -> FOLLOW
        if choice3.lower() == "village":
            print()
            print(
                "You follow the road toward the village.\nThe villagers welcome you and offer to help."
            )

            choice4 = input("Do you STAY with the villagers or RETURN to the forest? ")

            if choice4.lower() == "stay":
                print()
                print(
                    "The villagers give you food and a place to sleep.\nThe next morning, they guide you home."
                )
                print()
                print("VILLAGE ENDING!\nYou found safety among the villagers.")

            elif choice4.lower() == "return":
                print()
                print(
                    "You decide to return to the forest.\nYou follow another trail and discover a hidden exit."
                )
                print()
                print(
                    "HIDDEN EXIT ENDING!\nYou escaped through a forgotten forest trail."
                )

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        elif choice3.lower() == "river":
            print()
            print("You follow the river.\nYou discover a beautiful waterfall.")

            choice4 = input(
                "Do you ENTER the cave behind the waterfall or FOLLOW the river? "
            )

            if choice4.lower() == "enter":
                print()
                print(
                    "You enter the cave.\nInside, you discover an ancient treasure chest."
                )
                print()
                print(
                    "WATERFALL TREASURE ENDING!\nYou discovered a legendary treasure."
                )

            elif choice4.lower() == "follow":
                print()
                print(
                    "You continue following the river.\nEventually, you reach a road leading to civilization."
                )
                print()
                print("RIVER ESCAPE ENDING!\nYou safely escaped Darkwood.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        elif choice3.lower() == "mountain":
            print()
            print("From the top, you can see the entire forest.")

            choice4 = input("Do you CLIMB higher or RETURN to the forest? ")

            if choice4.lower() == "climb":
                print()
                print(
                    "You climb to the highest point.\nYou discover an old signal tower.\nYou use it to signal a rescue team."
                )
                print()
                print("SIGNAL TOWER ENDING!\nA rescue team takes you home.")

            elif choice4.lower() == "return":
                print()
                print(
                    "You return to the forest.\nYou find a path leading directly to the main road."
                )
                print()
                print("MOUNTAIN TRAIL ENDING!\nYou safely escaped Darkwood.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        else:
            print()
            print("That is not a valid choice.\nThe adventure ends.")

    elif choice2.lower() == "look":
        print()
        print(
            "You shine the flashlight into the trees.\nYou discover a mysterious robot hidden in the bushes."
        )

        choice3 = input("Do you TALK to the robot, REPAIR it, or RUN away? ")

        # THIRD LEVEL - FLASHLIGHT -> LOOK
        if choice3.lower() == "talk":
            print()
            print(
                "You talk to the robot.\nIt tells you about a secret path out of the forest."
            )

            choice4 = input("Do you FOLLOW the robot or THANK it and leave? ")

            if choice4.lower() == "follow":
                print()
                print("You follow the robot.\nIt leads you safely out of Darkwood.")
                print()
                print("ROBOT GUIDE ENDING!\nThe robot helped you escape.")

            elif choice4.lower() == "thank":
                print()
                print(
                    "You thank the robot and continue alone.\nYou eventually find a ranger station."
                )
                print()
                print("RANGER STATION ENDING!\nYou found help and escaped.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        elif choice3.lower() == "repair":
            print()
            print(
                "You repair the robot using a loose wire.\nThe robot gives you a golden compass."
            )

            choice4 = input("Do you TRUST the compass or RETURN the compass? ")

            if choice4.lower() == "trust":
                print()
                print(
                    "You follow the compass.\nIt points directly toward the forest exit."
                )
                print()
                print(
                    "GOLDEN COMPASS ENDING!\nYour kindness helped you find your way home."
                )

            elif choice4.lower() == "return":
                print()
                print(
                    "You return the compass to the robot.\nThe robot opens a secret passage for you."
                )
                print()
                print("SECRET ROBOT ENDING!\nThe robot rewards your honesty.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        elif choice3.lower() == "run":
            print()
            print("You run away from the robot.\nYou accidentally run into a dead end.")

            choice4 = input("Do you CLIMB the wall or SEARCH for another exit? ")

            if choice4.lower() == "climb":
                print()
                print(
                    "You climb over the wall.\nYou discover the main road on the other side."
                )
                print()
                print("WALL ESCAPE ENDING!\nYou escaped Darkwood.")

            elif choice4.lower() == "search":
                print()
                print(
                    "You search for another exit.\nYou discover a narrow tunnel leading outside."
                )
                print()
                print("TUNNEL ESCAPE ENDING!\nYou found another way out.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        else:
            print()
            print("That is not a valid choice.\nThe adventure ends.")

    elif choice2.lower() == "turn off":
        print()
        print(
            "You turn off the flashlight.\nEverything becomes completely silent.\nYou hear water flowing nearby."
        )

        choice3 = input(
            "Do you FOLLOW the sound, WAIT in silence, or TURN ON the flashlight? "
        )

        # THIRD LEVEL - FLASHLIGHT -> TURN OFF
        if choice3.lower() == "follow":
            print()
            print(
                "You follow the sound of water.\nYou discover a river flowing through the forest."
            )

            choice4 = input("Do you SWIM across the river or FOLLOW the riverbank? ")

            if choice4.lower() == "swim":
                print()
                print(
                    "You carefully swim across the river.\nYou discover a road on the other side."
                )
                print()
                print("RIVER CROSSING ENDING!\nYou escaped Darkwood.")

            elif choice4.lower() == "follow":
                print()
                print(
                    "You follow the riverbank.\nAfter a long walk, you reach a small village."
                )
                print()
                print("RIVERBANK ENDING!\nThe villagers help you get home.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        elif choice3.lower() == "wait":
            print()
            print(
                "You wait quietly in the darkness.\nAfter several minutes, you hear footsteps."
            )

            choice4 = input("Do you CALL for help or REMAIN silent? ")

            if choice4.lower() == "call":
                print()
                print(
                    "You call for help.\nA forest ranger hears you and comes to your rescue."
                )
                print()
                print("RESCUE ENDING!\nThe ranger safely takes you home.")

            elif choice4.lower() == "remain":
                print()
                print(
                    "You remain silent.\nThe footsteps disappear.\nAt sunrise, you find your way out."
                )
                print()
                print("SUNRISE ESCAPE ENDING!\nYou survived the night.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        elif choice3.lower() == "turn on":
            print()
            print(
                "You turn the flashlight back on.\nA pair of glowing eyes appears in front of you.\nYou realize that it is only a harmless deer."
            )

            choice4 = input("Do you FOLLOW the deer or WAIT for it to leave? ")

            if choice4.lower() == "follow":
                print()
                print(
                    "You follow the deer.\nIt leads you to a hidden path out of the forest."
                )
                print()
                print("DEER GUIDE ENDING!\nThe deer led you to safety.")

            elif choice4.lower() == "wait":
                print()
                print(
                    "You wait for the deer to leave.\nBehind it, you discover a trail leading to a cabin."
                )
                print()
                print("CABIN ENDING!\nYou found shelter and escaped the forest.")

            else:
                print()
                print("That is not a valid choice.\nThe adventure ends.")

        else:
            print()
            print("That is not a valid choice.\nThe adventure ends.")

else:
    print()
    print(
        "That is not a valid choice.\nPlease restart the game and choose MATCH or FLASHLIGHT."
    )
