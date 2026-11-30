# NEON//RELIC — Arena Protocol

A single-player neon survival arcade game built with Python, Streamlit, HTML Canvas, and vanilla JavaScript.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Push `app.py` and `requirements.txt` to the root of a GitHub repository.
2. In Streamlit Community Cloud, create an app from that repository.
3. Set the main file path to `app.py`.
4. Deploy.

## Controls
- WASD / Arrow keys: move
- Mouse: aim toward the nearest drone
- Click / Space: fire
- Shift: dash
- P: pause
- Touch devices: on-screen movement and fire controls

## Notes
The game runs in the browser inside the Streamlit page. Best score is stored in that browser's local storage, so it is local to that device/browser and is not a shared online leaderboard.
