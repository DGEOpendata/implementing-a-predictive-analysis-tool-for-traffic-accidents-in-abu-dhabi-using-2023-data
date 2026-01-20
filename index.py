python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
file_path = 'Traffic_Accident-v3.0(values)_Abu_Dhabi_2023.xlsx'
data = pd.read_excel(file_path)

# Data preprocessing
# Drop missing values
cleaned_data = data.dropna()

# Exploratory Data Analysis
plt.figure(figsize=(12, 6))
sns.countplot(x='Type of Accident', data=cleaned_data)
plt.title('Distribution of Accident Types')
plt.xticks(rotation=45)
plt.show()

# Prepare data for modeling
X = cleaned_data[['Report Date', 'Weather', 'Surface Condition']]
Y = cleaned_data['Type of Accident']

# Encode categorical variables
X_encoded = pd.get_dummies(X, drop_first=True)

# Split the dataset into training and testing sets
X_train, X_test, Y_train, Y_test = train_test_split(X_encoded, Y, test_size=0.3, random_state=42)

# Train a Random Forest Classifier
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, Y_train)

# Evaluate the model
accuracy = model.score(X_test, Y_test)
print(f'Model Accuracy: {accuracy * 100:.2f}%')

# Feature importance visualization
importances = model.feature_importances_
indices = np.argsort(importances)
features = X_encoded.columns

plt.figure(figsize=(12, 6))
plt.title('Feature Importances')
plt.barh(range(len(indices)), importances[indices], align='center')
plt.yticks(range(len(indices)), [features[i] for i in indices])
plt.xlabel('Relative Importance')
plt.show()
