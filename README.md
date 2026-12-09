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
