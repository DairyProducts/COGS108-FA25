> [!IMPORTANT]  
> At the end of the COGS 108 course, our group elected to make our final project publicly available (see [03-FinalProject.ipynb](https://github.com/DairyProducts/COGS108-FA25/blob/master/03-FinalProject.ipynb)). This is a publicly-viewable fork of our original graded final project repository with no changes made other than this README banner. The Jupyter notebooks, code modules, and other files are identical to those in the graded project. As of writing, the original final project repository is marked private under the COGS108 organization. If [this link](https://github.com/COGS108/Group063_FA25) takes you to a 404, then the original repository has not been made public. The [final project instructions](https://github.com/DairyProducts/COGS108-FA25/blob/154f7fa8d2db067c9c588aa0e9d9e18499468b10/README.md) encourage forking or mirroring project repositories after the end of the course.

# Relationship Between Lifestyle Factors and Sleep Quality: An Analysis of NHIS Data

This is the group repo Group 63 for the COGS 108 Fall 2025 final project.

For our project, we chose to analyze the relationship between lifestyle factors and sleep quality using data from the National Health Interview Survey (NHIS). Our goal is to identify key lifestyle factors that significantly impact sleep quality and to provide insights that could inform public health recommendations.

For a detailed and comprehensive project report, including an introduction, background information, methodology, results, and conclusions, please refer to the [Final Project Notebook](https://github.com/COGS108/Group063_FA25/blob/master/03-FinalProject.ipynb).

## Directory
The repository is organized as follows:
- `00-ProjectProposal.ipynb`: Notebook for our project proposal.
- `01-DataCheckpoint.ipynb`: Graded checkpoint notebook for data processing, cleaning and tidying.
- `02-EDACheckpoint.ipynb`: Graded checkpoint notebook for exploratory data analysis and visualization.
- `03-FinalProject.ipynb`: Graded final project notebook containing the complete report, analysis, and findings.
- `data/`: Directory for storing downloaded and processed datasets used in the analysis.
- `results/`: Directory for storing results, figures, and outputs generated from the analysis.
- `custom/`: Directory for custom Python modules used in the notebooks.

## Quickstart
To run the Jupyter notebooks in this repository yourself, you will need to have Python installed on your computer. You may use either a raw Python environment or a distribution such as Anaconda. We tested this code with Python 3.13.5.

To clone the repository, use the following command in your terminal or command prompt:

```bash
git clone
```
To create a Python virtual environment called `.venv` and install the required packages, run the following commands:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows use .venv\Scripts\activate
pip install -r requirements.txt
```
Or with an Anaconda environment, you can create the environment with:

```bash
conda create --name cogs108-fa25 python=3.13.5
conda activate cogs108-fa25
pip install -r requirements.txt
```
You can then launch Jupyter Notebook with the command:

```bash
jupyter notebook
```

## About COGS 108
This repository is for our COGS 108 final project. Each group in the class has their own private GitHub repository under the COGS108 organization for their final project, which they can choose to make public at the end of the quarter.

More about COGS 108 can be found [here](https://github.com/COGS108/Overview).

## License
This project is licensed under the AGPL v3 License - see the [LICENSE](LICENSE) file for details. Our rationale as to why can be found in the Ethics section in any of our graded notebooks.

## Appendix
Copyright (C) 2025 Derek Li (DairyProducts), John Collins (johnwcollins),
Andrew Yin (a1yin), and Truman You (TrumanYou)

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU Affero General Public License for more details.

You should have received a copy of the GNU Affero General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
