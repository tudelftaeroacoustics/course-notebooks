# Browser test before the February runs

Checked so far: every notebook runs top to bottom in desktop Python with the same package
versions the browser uses (numpy 2.4, no pymoo). Not yet checked: the real browser run.

Test locally (5 minutes), or open the published site:
1. `pip install -r requirements.txt`
2. `jupyter lite build --contents content --output-dir dist`
3. `python -m http.server 8000 --directory dist`
4. Open http://localhost:8000/lab/index.html?path=uam/prop_sizing.ipynb and run all cells.

Checklist, in Chrome, Firefox and Safari:
- [ ] uam/prop_sizing: setup cell installs tuduam; 2D plots and the 3D plotly blade appear; brute-force cell finishes (about 30 s on desktop, expect slower in the browser)
- [ ] uam/structural_analysis: plotly wingbox plots appear; images in the text load
- [ ] uam/rotorcraft: sliders move the plot
- [ ] nrs/practical_examples: the three simulators show inside the notebook; the wind turbine far-field cell runs and plots
- [ ] Embedded in an Open edX unit (iframe) the notebook opens and runs
