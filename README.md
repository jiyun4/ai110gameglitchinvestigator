# 🎮 Game Glitch Investigator: The Impossible Guesser

## 🚨 The Situation

You asked an AI to build a simple "Number Guessing Game" using Streamlit.
It wrote the code, ran away, and now the game is unplayable. 

- You can't win.
- The hints lie to you.
- The secret number seems to have commitment issues.

## 🛠️ Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the broken app: `python -m streamlit run app.py`

## 🕵️‍♂️ Your Mission

1. **Play the game.** Open the "Developer Debug Info" tab in the app to see the secret number. Try to win.
2. **Find the State Bug.** Why does the secret number change every time you click "Submit"? Ask ChatGPT: *"How do I keep a variable from resetting in Streamlit when I click a button?"*
3. **Fix the Logic.** The hints ("Higher/Lower") are wrong. Fix them.
4. **Refactor & Test.** - Move the logic into `logic_utils.py`.
   - Run `pytest` in your terminal.
   - Keep fixing until all tests pass!

## 📝 Document Your Experience

- [x] **Describe the game's purpose.**
  The game is a number-guessing game called "Glitchy Guesser," built with Streamlit. The app picks a secret number within a range that depends on the chosen difficulty (Easy, Normal, or Hard), and the player tries to guess it within a limited number of attempts. After each guess the game gives a hint ("Go HIGHER" or "Go LOWER") and updates a running score. The goal is to guess the secret in as few attempts as possible to earn the highest score.

- [x] **Detail which bugs you found.**
  The main bugs were in the scoring logic in `update_score`, flagged by the `# FIXME: Logic breaks here` comments in `app.py`. First, a winning score used `100 - 10 * (attempt_number + 1)`, an off-by-one error that under-rewarded the player so a first-attempt win scored only 80 instead of the full 100. Second, a "Too High" guess ran through an even/odd branch that *added* 5 points on even-numbered attempts, meaning a wrong guess could actually raise your score and behave differently from a "Too Low" guess. I also found that the original tests in `test_game_logic.py` were broken, comparing the full `(outcome, message)` tuple returned by `check_guess` against a plain string.

- [x] **Explain what fixes you applied.**
  I corrected the win formula to `100 - 10 * (attempt_number - 1)` so an earlier win is always worth more and a first-try win earns the full 100 points. I removed the even/odd branch from the "Too High" case so that any wrong guess consistently subtracts 5 points, keeping it symmetric with "Too Low." I fixed the existing tests to unpack the `(outcome, message)` tuple before asserting, and added a new `tests/test_score_glitches.py` that pins the expected scoring behavior so these glitches can't silently return. After the fixes, the full `pytest` suite passes (6 tests).

## 📸 Demo Walkthrough

Describe your fixed game in numbered steps so a reader can follow along without watching a video:

1. User puts 54 and submit guess.
2. The comment shows to go higher
3. User puts 78 -> go higher
4. User puts 86 -> go lower
5. User puts 82 -> go lower
6. User puts 80 -> go lower
7. User puts 79 -> shows correct
8. Game ends after the user gets the number correct

**Screenshot** *(optional)*: <!-- Insert a screenshot of your fixed, winning game here -->

## 🧪 Test Results

```
# Paste your pytest output here, e.g.:
# pytest tests/
# ========================= X passed in 0.XXs =========================
```

## 🚀 Stretch Features

- [ ] [If you choose to complete Challenge 4, describe the Enhanced UI changes here — a screenshot is optional]
