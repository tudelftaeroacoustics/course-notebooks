# Course notebooks (draft)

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

## Notes for maintainers

- Links inside notebook outputs (for example `IFrame(src=...)`) must be full URLs. JupyterLab rewrites relative links in outputs, which breaks them.
- A learner who has opened a notebook keeps their own copy in their browser. Updates to a notebook here reach them only if they have not saved one yet. To ship a correction mid-run, add the notebook under a new name (for example `practical_examples_v2.ipynb`) and update the course link.
- Packages imported inside other packages are not loaded automatically in the browser: install them in the notebook's setup cell with `%pip install`.
