# Mini-Thesis
## Setup and Usage

### 1. Prerequisites

- Python 3.12.8 (recommended)
- Git
- Jupyter Notebook or VS Code with the Python and Jupyter extensions

### 2. Clone the repository

`git clone https://github.com/JessieJN/Mini-Thesis.git`

`cd Mini-Thesis`

### 3. Download the dataset

Download the dataset from [Kaggle – Top 10 Million Passwords](https://www.kaggle.com/datasets/joebeachcapital/top-10-million-passwords).

Extract and place `10millionPasswords.csv` in the `data/` directory.

### 4. Install dependencies

Run the following command from the project root:

`pip install -r requirements.txt`

### 5. Run the notebooks

Open the notebooks in the `notebooks/` directory and run all cells in the following order:

1. `data_exploration.ipynb`
2. `preprocessing.ipynb`
3. `markov.ipynb`
4. `zxcvbn.ipynb`
5. `pgs.ipynb`

The processed datasets and model results are generated automatically.

### 6. PGS evaluation

The password datasets have already been submitted to the Password Guessability Service (PGS). Resubmission is not required.

The final analysis in `model_comparison.ipynb` will be available once the PGS results have been received.
An empirical comparison of zxcvbn and a Markov chain model for predicting password vulnerability to offline guessing attacks.


--------------------------------------
citation markov:
Github link: https://github.com/binhbeinfosec/SMML-PSM?.com
@article{thai2024study,  
  title={A study on markov-based password strength meters},  
  author={Thai, Binh Le Thanh and Tanaka, Hidema},  
  journal={IEEE Access},  
  volume={12},  
  pages={69066--69075},  
  year={2024},  
  publisher={IEEE}  
}