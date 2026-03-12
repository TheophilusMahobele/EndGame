define mc = Character("You", color="#c8c8ff")
define tony = Character("Tony Stark", color="#ff3333")
define steve = Character("Captain America", color="#3366ff")
define thor = Character("Thor", color="#ffff66")
define thanos = Character("Thanos", color="#993366")
define narrator = Character(None, kind=nvl)

default trust_level = 50
default quantum_particles = 0
default stones_collected = 0
default team_morale = 50



label start:
    scene black
    with fade
    
    nvl clear
    narrator "The year is 2026. Five years have passed since Thanos used the Infinity Stones to wipe out half of all life."
    narrator "The remaining Avengers are scattered and broken. But a chance discovery could change everything..."
    
    scene avengers_hq
    with fade
    
    mc "Where am I?"
    
    show tony neutral
    tony "You're at the Avengers Compound. And we need your help."
    
    menu:
        "Ask what happened":
            jump explain_situation
        "I'm ready to help":
            jump ready_to_help
        "Who are you?":
            tony "I'm Tony Stark. Iron Man. Look, we don't have much time."

label explain_situation:
    show steve concerned
    steve "Scott Lang just reappeared from the Quantum Realm. He has an idea..."
    
    show tony thinking
    tony "Time travel. We're going to steal the Infinity Stones from the past."
    
    menu:
        "That sounds dangerous!":
            tony "Everything's dangerous these days."
        "How does it work?":
            jump quantum_explanation
        "Count me in!":
            jump ready_to_help

label quantum_explanation:
    narrator "Tony explains the quantum time travel theory..."
    $ quantum_particles += 10
    tony "We need Pym Particles and a lot of them."
    
    jump assemble_team

label ready_to_help:
    steve "Good. We're assembling a team for a time heist."
    $ team_morale += 10
    jump assemble_team

label assemble_team:
    scene war_room
    with fade
    
    narrator "The remaining Avengers gather in the war room."
    
    show thor sad
    thor "I've gotten fat and depressed. But I'm ready to fight again!"
    
    show tony determined
    tony "We need to split into teams. Each team goes to different points in time."
    
    menu choose_team:
        "Which team should I join?"
        
        "New York 2012 Team":
            jump new_york_team
        "Asgard 2013 Team":
            jump asgard_team
        "Morag 2014 Team":
            jump morag_team

label new_york_team:
    narrator "You join Tony, Steve, Scott, and Bruce on the New York mission."
    $ trust_level += 10
    
    scene new_york_battle
    with fade
    
    narrator "You arrive during the Battle of New York in 2012."
    
    menu:
        "Help Tony get the Scepter":
            $ stones_collected += 1
            tony "Good job! Now we need to avoid past versions of ourselves."
            
        "Go after the Time Stone":
            $ stones_collected += 1
            narrator "You find the Ancient One, but she's reluctant to give up the stone."
            
            menu:
                "Convince her with logic":
                    narrator "You explain about Thanos and the snap."
                    $ team_morale += 5
                    "Ancient One" "I see. Take the stone."
                    
                "Try to take it by force":
                    narrator "Bad idea. She easily defeats you."
                    $ team_morale -= 10
                    jump mission_failure
    
    jump stone_collection

label asgard_team:
    narrator "You join Thor and Rocket on the Asgard mission."
    $ trust_level += 5
    
    scene asgard
    with fade
    
    thor "We need to get the Reality Stone from Jane Foster."
    
    menu:
        "Sneak into the palace":
            narrator "You successfully infiltrate the palace."
            $ stones_collected += 1
            
        "Distract the guards":
            narrator "Rocket creates a distraction while you extract the stone."
            $ stones_collected += 1
    
    jump stone_collection

label morag_team:
    narrator "You join Nebula, War Machine, and Gamora's past self on the Morag mission."
    $ trust_level += 15
    
    scene morag
    with fade
    
    narrator "You arrive on Morag to find the Power Stone."
    
    menu:
        "Wait for Peter Quill to leave":
            narrator "You successfully retrieve the stone."
            $ stones_collected += 1
            
        "Confront Quill directly":
            narrator "Quill puts up a fight, but you manage to get the stone."
            $ stones_collected += 1
            $ team_morale -= 5

label stone_collection:
    scene avengers_hq
    with fade
    
    if stones_collected >= 3:
        narrator "The teams return with the stones!"
        $ team_morale += 20
        jump thanos_arrives
    else:
        narrator "Not all teams were successful..."
        $ team_morale -= 15
        jump final_battle

label thanos_arrives:
    scene battlefield
    with fade
    
    narrator "Just as you're about to use the stones, Thanos from 2014 arrives!"
    
    show thanos angry
    thanos "I knew you would try this. Now I will destroy this universe and create a new one."
    
    if team_morale >= 50:
        narrator "Despite the odds, the team stands united!"
        jump final_battle
    else:
        narrator "The team is divided and afraid..."
        jump final_battle

label final_battle:
    scene epic_battle
    with fade
    
    narrator "The battle begins! All your allies fight alongside you."
    
    menu:
        "Put on the Nano Gauntlet":
            if stones_collected >= 5:
                jump victory_snap
            else:
                narrator "You don't have all the stones!"
                jump fight_thanos
                
        "Fight Thanos directly":
            jump fight_thanos
            
        "Call for reinforcements":
            narrator "Suddenly, portals open everywhere!"
            "Stephen Strange" "Is that everyone?"
            "Wong" "You wanted more?"
            $ team_morale += 30
            jump fight_thanos

label fight_thanos:
    if team_morale >= 70:
        narrator "With everyone working together, you overpower Thanos!"
        jump victory_no_snap
    elif team_morale >= 40:
        narrator "The battle is intense and evenly matched..."
        menu:
            "Make the ultimate sacrifice":
                jump sacrifice_ending
            "Fight harder":
                narrator "You push through and finally defeat Thanos!"
                jump victory_no_snap
    else:
        jump dark_ending

label victory_snap:
    scene triumph
    with fade
    
    narrator "You snap your fingers. Thanos and his army turn to dust."
    
    if trust_level >= 70:
        narrator "Your friends rush to help you. You survive, weakened but alive."
        tony "We did it. We actually did it."
        steve "Now, let's bring everyone back."
        
        return
    else:
        narrator "The power of the stones is too much. You make the ultimate sacrifice..."
        tony "You saved everyone. Rest now, hero."
        
        return

label victory_no_snap:
    scene celebration
    with fade
    
    narrator "Together, you defeat Thanos and his army!"
    narrator "Without using the stones, you manage to secure them and reverse the snap."
    narrator "Everyone comes back. The universe is saved!"
    
    return

label sacrifice_ending:
    scene sacrifice
    with fade
    
    narrator "You grab Thanos and hold him tight as your teammates use the stones."
    narrator "The blast consumes you both, but your friends survive."
    steve "You were the best of us."
    
    return

label dark_ending:
    scene despair
    with fade
    
    narrator "The team fractures under the pressure. Thanos gets the stones."
    thanos "I am... inevitable."
    narrator "He snaps his fingers. Everything turns to dust..."
    
    return

label mission_failure:
    scene failure
    with fade
    
    narrator "The mission goes horribly wrong. You're stuck in the past..."
    narrator "History changes. The future is uncertain."
    
    return


   
