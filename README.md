# Pandas Crash Course

Official companion source code for **Pandas Crash Course: Essential Data Manipulation and Analysis Skills for Machine Learning & AI Beginners** by Shagor Rahman.

## Start here

1. Download the repository using **Code → Download ZIP** and extract it.
2. Use Python 3.11 or 3.12 and create a dedicated environment. See [Chapter 1 installation instructions](chapter-01-introduction/INSTALLATION.md).
3. In a terminal in the extracted folder, run:

```bash
python -m pip install -r requirements.txt
python -m notebook
```

4. Open a chapter folder and its `examples.ipynb`. Run the cells from top to bottom. Alternatively, open a terminal in the chapter folder and run `python examples.py`.

The manuscript was tested using pandas 2.2.3 and NumPy 1.26.4. Matplotlib and openpyxl are installed as additional dependencies.

## Chapters

1. [Welcome to the World of Data Wrangling](chapter-01-introduction/)
2. [Meet the DataFrame – Your Data’s New Home](chapter-02-dataframes-and-series/)
3. [Data Indexing and Selection](chapter-03-indexing-and-selection/)
4. [Data Cleaning and Transformation](chapter-04-cleaning-and-transformation/)
5. [Sorting, Grouping and Aggregation](chapter-05-sorting-grouping-aggregation/)
6. [Working with Files (Input and Output)](chapter-06-working-with-files/)
7. [Combining Data with Merge, Join and Concat](chapter-07-merge-join-concat/)
8. [Visualising Data with pandas](chapter-08-visualising-data/)
9. [Working with Dates and Time Data](chapter-09-dates-and-times/)
10. [Bringing It All Together — A Mini Data Project](chapter-10-mini-data-project/)

## Notes

- Examples are sequential and some reuse earlier variables.
- Input data files are supplied for convenience; you may create them yourself as instructed in the book. The large CSV is an illustrative sample.
- File examples use local paths. Deliberate errors and machine-specific paths are commented out or made portable. Notebook expressions are printed in the script version.
- Outputs and charts may vary with library versions, display settings or random sampling.
- See [ERRATA.md](ERRATA.md) for confirmed corrections.

Copyright © 2026 Shagor Rahman. All rights reserved. Companion examples are provided for learning and practice.

Contact: shagorrahman.author@gmail.com
