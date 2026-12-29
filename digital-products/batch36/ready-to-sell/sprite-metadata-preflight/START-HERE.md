# Sprite Metadata Preflight | quick start

Open a local/private XLSX copy or convert your private copy to Google Sheets. Read Start Here, try synthetic numeric examples and check held markers.

- **Grid index:** use declared atlas extents, equal cell size, margins and gaps. Zero-indexed row-major frame 5 in a 3x3 fictional grid is row 1, column 2; independently compare counts and pixel origins, not just index capacity.
- **Trimmed anchor:** input source size, a crop inside it, and independent anchor coordinates in both source and crop-local frames. A local anchor outside the crop can still be valid if its reconstructed source point is within original pixel bounds. Don't clamp or guess missing coordinates.

Only review synthetic geometry and coordinate evidence; this package does not edit image files, solve atlas packing, promise any engine's conventions, or reproduce actual sprites. Consult batch QA for tested compatibility and use private copies of your own permitted records.
