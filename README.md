# 🏠 Smart House Price Estimator

This is a Full Stack Machine Learning project that predicts the price of a house based on its features like bedrooms, area, location, and condition.

It connects a Machine Learning model with a web interface so users can enter house details and get a predicted price instantly.

---

## 🚀 Technologies Used

**Frontend**

* React.js
* Axios
* CSS

**Backend / ML API**

* Python
* Flask

**Machine Learning**

* Scikit-Learn
* Random Forest Regressor
* Pandas
* Joblib

---

## 📁 Project Structure

```
smart-house-price-estimator/

frontend/      → React user interface
ml-model/     → Flask API and ML model
README.md
```

---

## ⚙️ How the Project Works

1. User enters house details in the React web app
2. React sends this data to the Flask API
3. Flask loads the trained ML model
4. Model predicts the house price
5. Predicted price is sent back and displayed on the screen

---

## ▶️ How to Run the Project

### Step 1: Start ML API

Open terminal:

```
cd ml-model
python app.py
```

Runs on:

```
http://127.0.0.1:5000
```

---

### Step 2: Start Frontend

Open new terminal:

```
cd frontend
npm install
npm start
```

Runs on:

```
http://localhost:3000
```

---

## 📊 Model Details

Model Used: Random Forest Regressor

Model predicts house price based on:

* Bedrooms
* Bathrooms
* Living area
* Lot area
* Floors
* Location (zipcode, latitude, longitude)
* Year built
* Condition and grade

Accuracy:

* R² Score: 0.87
* MAE: ~$80,000

---

## 🎯 Key Features

* Predicts house price instantly
* Full Stack ML integration
* Clean and simple UI
* Real-world ML deployment example

---

## 👨‍💻 Author

Prince Raj
<img width="1006" height="913" alt="image" src="https://github.com/user-attachments/assets/0dfbef9a-2859-4553-8a25-0a88782f0fd3" />
