import myPygameWorkflow
from config import *
from scene_game import SceneGame
from scene_start import SceneStart

# Whole game variable
whole_game = myPygameWorkflow.game.Game((WIN_WID, WIN_HEI))

sceneStart = SceneStart(whole_game)

whole_game.start(sceneStart)

# Get selected difficulty and start game with that speed
difficulty = sceneStart.selected_difficulty if sceneStart.selected_difficulty else 'Medium'

# Create game scene and set difficulty
sceneGame = SceneGame(whole_game)
sceneGame.difficulty = difficulty

whole_game.start(sceneGame)
