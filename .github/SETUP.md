# The Midnight Workshop

The profile lives in the root README. Its images use local SVG paths, embedded CSS animation and a reduced-motion mode. The three project illustrations open their repositories. The drawer puzzle uses nested GitHub disclosures and works without an account.

## Drawing the notebook

With Python 3.12 or newer, run `python -B scripts/workshop.py` to redraw the eight illustrations. Run `python -B scripts/test_workshop.py` to exercise the actual destination links, image files and bot logic offline.

The two PNG downloads are static snapshots. After changing the wallpaper art, render the desktop and pocket SVGs in a browser with reduced motion enabled at 3840 × 2160 and 1200 × 2600 respectively. Keep the SVG aspect ratio.

## Sending the moth

The three links prepare public issues. Only open issues matching the exact title and request text in `scripts/flight.py` qualify. GitHub Actions reads pending requests in order and updates the scene, caption and flight count. The sky fills with up to 75 extra stars. Only the stop, total and latest issue number are stored in the repository.

The bot closes matching requests after a successful push. If a run fails, rerun **Midnight Workshop** on main. A daily run also checks for undelivered requests and redraws the contribution snake in the output branch. Keep issues and Actions enabled. The delivery job requests repository contents and issue write permissions, and needs to be able to push to main.
