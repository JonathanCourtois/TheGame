# The Game

## Overview
The Game is a character-based adventure game where players can generate unique characters with varying statistics based on rarity classes. Players can manage their characters' inventory and equipment as they embark on their journey in a roguelike experience.

## Features
- **Random Character Generation**: Characters are created with unique stats like strength, speed, and life.
- **Rarity Classes**: Characters belong to rarity classes (S, A, B, C, D) that influence their stats.
- **Inventory Management**: Manage items across multiple inventory slots.
- **Equipment System**: Equip characters with gear across various slots.
- **Roguelike Gameplay**: Characters are deleted upon death, encouraging replayability with new characters.
- **Rich console UI** (roadmap Phase 3.5): character sheets as adaptive panels, merchant store and inventories as tables, rarity-colored names, life bars — all rendered with [Rich](https://rich.readthedocs.io/).

## Project Structure
```
TheGame-V0.1/
├── src/
|   ├── Object/
|   |   └── ...
|   ├── utils/
|   |   └── ...
|   └── ...
├── play.py              # Script to start the game: `uv run play.py [--debug]`
├── pyproject.toml       # Project metadata + dependencies (managed with uv)
├── uv.lock              # Locked dependency versions
├── README.md            # Project documentation
└── ...
```

## Getting Started

### Prerequisites
- **Python 3.8+**: Ensure you have Python installed. You can download it from [python.org](https://www.python.org/downloads/).
- **UV Environment**: Install UV using one of the following methods:
   - Recommended: Follow the [UV Installation Guide](https://docs.astral.sh/uv/getting-started/installation).
- **Git Bash**: Install Git Bash from [Git Downloads](https://git-scm.com/downloads) for ease of use.

### Installation
1. Download the latest release from [The Game Releases](https://github.com/JonathanCourtois/TheGame/releases).
2. Unzip the downloaded file into a folder of your choice.
3. Open a Git Bash terminal in the folder where you unzipped the file (right-click and select "Git Bash Here").
4. Initialize the UV environment:
    ```bash
    uv sync
    ```
5. Run the game:
    ```bash
    uv run play.py
    ```
   Add `--debug` to enable the debug commands (spawn monster/merchant, add gold/xp, ...) in the game loop.

### Running the tests
```bash
uv run pytest
```

## Gameplay
- Start the game to generate a random character with unique stats.
- Manage your character's inventory and equipment.
- Explore the game world and face various challenges, from harmless to deadly.
- Characters are deleted upon death, but you can restart with a new character.
- Enjoy the roguelike experience with endless replayability.

## Work in Progress
This game is at a work in progress state.

Working on :

- fight to debug

- Balancing

- add equipement items basics
- - Weapon
- - body armor
- - Neck
- - Belt
- - Rings

futur works :
- Rework save system
- merchant Money Limit

- Monster save and level up when player defeat

- achivement title

- WipeOut

## Contributing
Contributions are welcome! If you have suggestions or improvements, feel free to:
- Submit a pull request.
- Open an issue.

## License
This project is licensed under the [MIT License](LICENSE).

## Contact
For any questions or feedback, please open an issue on the [GitHub repository](https://github.com/astral-sh/TheGame).
