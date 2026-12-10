# Course notebooks

JupyterLite site for the TU Delft Professional Education aeroacoustics and Urban Air Mobility courses.
Learners open the notebooks in the browser from the Open edX course; nothing is installed.

- `content/`: the notebooks, data and simulators that learners see.
- `requirements.txt`: build tools.
- `.github/workflows/deploy.yml`: builds the site and publishes it to GitHub Pages on every push to `main`.

Link to one notebook from the course with
`https://tudelftaeroacoustics.github.io/course-notebooks/lab/index.html?path=nrs/practical_examples.ipynb`
(or `notebooks/index.html?path=...` for the simpler single-notebook view).

Sources: Noise Reduction material from ajohary/NRSM_TUdelft and
ajohary/AeroacousticsNoiseReductionStrategiesPracticalExamples; UAM notebooks and data from
saullocastro/tuduam (BSD-3-Clause), adapted to run without `git clone`.
Computational Methods Module 2 notebooks: ported from the course files Code_to_run.txt and Code_to_run2.txt
(same schemes, results checked against the originals to 1e-12; 2.1 has a corrected grid, see below).

## Notes for maintainers

- Links inside notebook outputs (for example `IFrame(src=...)`) must be full URLs. JupyterLab rewrites relative links in outputs, which breaks them.
- A learner who has opened a notebook keeps their own copy in their browser. Updates to a notebook here reach them only if they have not saved one yet. To ship a correction mid-run, add the notebook under a new name (for example `practical_examples_v2.ipynb`) and update the course link.
- Packages imported inside other packages are not loaded automatically in the browser: install them in the notebook's setup cell with `%pip install`.
- `cm/assignment_2_1_wave.ipynb` advances each Fourier mode with its 2x2 update matrix instead of time-stepping. This is exact for the periodic domain and makes small time steps instant. Grid corrected in Dec 2026 (Dani's decision): the original Code_to_run.txt placed nelems+1 nodes at spacing L/(nelems+1) but used h = L/nelems in the matrix, so the wave read about 1/nelems too slow. Now nelems nodes at spacing h. With theta = 0.5, a 99 % accurate wave speed needs about 39 elements (was about 115). A matching corrected Code_to_run.txt is kept with the course files.
