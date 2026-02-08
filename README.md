# 🎮 Math Battle Game

A competitive two-player math game where players solve problems to earn armor and defeat their opponent!

## 📋 Features

- ⏰ Timed math challenges (15 seconds per turn)
- 🛡️ Armor system that absorbs damage
- ⚔️ Attack your opponent using armor
- 💚 Heal yourself with armor
- 📈 Difficulty scales as rounds progress
- 🎨 Beautiful terminal UI with health bars

## 🚀 How to Run
```bash
python main.py
```

## 🎯 Game Rules

- Solve math problems within 15 seconds
- ✅ Correct answer: +1 Armor
- ❌ Wrong/timeout: -2 Damage (armor absorbs first)
- ⚔️ Type 'attack' → Spend 3 armor, deal 5 damage
- 💚 Type 'heal' → Spend 2 armor, restore 3 health
- 🏳️ Type 'give up' → Surrender
- 🏆 First to 0 health loses!

## 📁 Project Structure
```
math_battle/
├── main.py      # Entry point
├── game.py      # Game loop logic
├── player.py    # Player class
├── combat.py    # Combat mechanics
├── problem.py   # Math problem generation
├── ui.py        # User interface
└── config.py    # Game configuration
```

## 🛠️ Technologies Used

- Python 3.x
- Standard library only (no dependencies!)

## 🎓 Concepts Demonstrated

- Object-Oriented Programming
- Modular Design
- Game Loop Architecture
- Time Management
- Error Handling
- User Input Validation

## 📝 License

MIT License - Feel free to use and modify!

## 👨‍💻 Author

Your Name

## 🤝 Contributing

Pull requests are welcome! Feel free to improve the game.
```

## **Step 5: Create .gitignore**

Create a file called `.gitignore`:
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db
