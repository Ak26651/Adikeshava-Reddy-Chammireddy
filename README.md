# Civil Engineering Toolkit

A beginner-friendly collection of simple calculators for common civil engineering and construction-estimation tasks. The first version includes concrete volume, brick quantity, and steel weight estimators.

> **Learning project:** Results are preliminary estimates only. They are not a substitute for structural design, engineering review, local codes, site measurements, or supplier specifications.

## Features

- **Concrete volume:** Estimate wet concrete volume and approximate material quantities using a user-entered mix ratio.
- **Brick estimate:** Estimate brick count and mortar volume from wall dimensions and brick dimensions, including a wastage allowance.
- **Steel weight:** Estimate the mass of a straight reinforcing bar from its diameter and length.

## Run it locally

1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the app:

   ```bash
   streamlit run app.py
   ```

6. Open the local address shown in the terminal (Streamlit usually uses `http://localhost:8501`).

## Calculation notes and assumptions

- Concrete material quantities use a dry-volume factor of 1.54 and a user-entered nominal mix ratio. Actual mix design must be specified by a qualified professional.
- Brick estimates use wall area divided by the face area of one brick plus mortar joint. The mortar estimate is a simplified geometric estimate and excludes unusual bond patterns, openings, and site-specific details.
- Steel mass uses the density approximation of 7,850 kg/m³ and a circular cross-section. It does not account for bends, hooks, laps, or rolling tolerances.

## Roadmap

- Add unit tests and validated engineering references.
- Add slab, footing, plaster, and paint estimators.
- Improve input validation and provide downloadable calculation reports.

## Contributing

Suggestions and beginner-friendly improvements are welcome. Please open an issue to discuss a change before submitting a pull request.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
