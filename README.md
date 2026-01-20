# Predictive Analysis Tool for Traffic Accidents in Abu Dhabi

## Overview
This project aims to develop a predictive analysis tool using the 2023 Traffic Accident Reports dataset from Abu Dhabi. The tool will preprocess the data, perform exploratory data analysis, and employ machine learning models to predict high-risk areas and times for accidents.

## Prerequisites
- Python 3.7+
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

## Installation
1. Clone the repository:
   bash
   git clone https://github.com/your-repo/traffic-accident-predictor.git
   
2. Navigate to the project directory:
   bash
   cd traffic-accident-predictor
   
3. Install the required packages:
   bash
   pip install -r requirements.txt
   

## Usage
1. Download the dataset `Traffic_Accident-v3.0(values)_Abu_Dhabi_2023.xlsx` and place it in the project directory.
2. Run the script to perform predictive analysis:
   bash
   python analyze_accidents.py
   
3. The script will output the model's accuracy and a feature importance plot.

## Data Preprocessing
The script includes data cleaning steps such as removing missing values and encoding categorical variables using one-hot encoding.

## Model Training
The script uses a Random Forest Classifier to predict the type of accident based on environmental factors.

## Visualization
The script provides visualizations for the distribution of accident types and feature importance.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue to discuss potential changes.

## License
This project is licensed under the MIT License.
