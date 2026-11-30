# ABYSSAL — Endless Dive

An original, Krillion-inspired open-answer rarity game built with Streamlit. Designed to work in modern tablet browsers, including iPad Safari.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy
1. Create a GitHub repository.
2. Upload `app.py` and `requirements.txt` to the repository root.
3. Deploy through Streamlit Community Cloud and set the main file to `app.py`.

## Gameplay
- Seven prompts per dive.
- Three air tanks; skipped prompts cost one tank.
- Correct answers score from 10 to 100 points based on the curated tier.
- Each point adds 10 metres of depth.
- Start another dive whenever you want.

## Important limitations
- This is an independent game, not affiliated with Krillion.
- The starter has a local curated answer bank. Correct answers not included in that bank may be rejected.
- Progress is stored in Streamlit session state; it is not a cross-device account or global leaderboard.
- The game does not bypass school network restrictions. Use it only if your school's device/network rules allow it.
- To expand the game, add categories and accepted answers to `RAW_QUESTIONS` in `app.py`.
