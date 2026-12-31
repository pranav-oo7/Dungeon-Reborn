# Living Depths

Dungeon Reborn (The Living Depths) is a terminal based RPG and ecosystem simulation.

## Description

Dungeon Reborn (The Living Depths) is a Python program which includes dungeon and survival features, turn-based battle and an ecosystem simulation.

Players enter an underground environment containing both animals and materials. Players must control their health and energy and manage their ‘inventory’ to successfully explore the dungeon.

Furthermore, a working ecosystem exists within the dungeon – animals can travel between rooms, look for food and become hungry; they can also hunt other animals. Resources within the dungeon are able to re-generate.

## Features

### Player
Health, energy, attack and defence, experience and level.

### Inventory
Collect and utilise items – however, there is a limit to how much players can carry.

### Dungeon
Move around a series of rooms (containing both materials and animals).

### Combat
Fight animals using both light and heavy attacks, utilise items to heal and restore energy and attempt to escape.

### Animals
Each type of animal has a specific diet and level of hunger, as well as an associated probability of moving.

### Ecosystem
Animals seek and hunt food and travel. They also interact with the available resources.

### Resources
Collect resources and analyse how these re-generate.

### Death
If a player’s health falls to zero then the game finishes.

## Project organisation

```text
Dungeon_Reborn/
│
├── project.py          # Main game and player system
├── inventory.py        # Inventory management
├── room.py             # Room and resource management
├── dungeon.py          # Dungeon navigation
├── creature.py         # Creature classes and behaviours
├── ecosystem.py        # Ecosystem simulation
├── combat.py           # Combat mechanics
│
├── test_project.py     # Player and menu tests
├── test_inventory.py   # Inventory tests
├── test_room.py        # Room tests
├── test_creature.py    # Creature tests
├── test_ecosystem.py   # Ecosystem tests
├── test_combat.py      # Combat tests
├── test_dungeon.py     # Dungeon tests
│
└── README.md
```


## Requirements

1. Python 3
2. pytest (to execute tests).

## Installation and Execution

1. Download/clone the project.
2. Launch a terminal in the project folder.
3. Execute:

```bash
python project.py
```


## Executing tests

If pytest is not installed then install it:

```bash
python -m pip install pytest
```


To execute all of the project’s tests:

```bash
python -m pytest -v
```


At present, there are 30 tests associated with Dungeon Reborn – these relate to the player, inventory, rooms, animals, ecosystem, combat and dungeon.

## Technologies

1. Python
2. Object-orientated programming
3. Python Standard Library
4. unittest and pytest
5. Random (for modelling animal behaviour within the ecosystem).

## Objective

Dungeon Reborn aims to merge an RPG with an ecosystem simulation – survival in the game is not solely reliant on defeating opponents.

As part of their CS50P final project, students developed Dungeon Reborn to practise using Python, designing classes (object-orientated programming), producing modulable code and executing tests.
