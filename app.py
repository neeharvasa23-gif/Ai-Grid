from flask import Flask, request, render_template
import pickle
import numpy as np
app = Flask(__name__)
# Load model + all label encoders
with open('model.pkl', 'rb') as f:
    artifacts = pickle.load(f)
model       = artifacts['model']
le_region   = artifacts['le_region']
le_season   = artifacts['le_season']
le_day      = artifacts['le_day']
le_industry = artifacts['le_industry']
@app.route('/')
def home():
    return render_template('index.html',
                           regions=list(le_region.classes_),
                           seasons=list(le_season.classes_),
                           day_types=list(le_day.classes_),
                           industries=list(le_industry.classes_))
@app.route('/predict', methods=['POST'])
def predict():
    try:
        region      = request.form['region']
        season      = request.form['season']
        day_type    = request.form['day_type']
        industry    = request.form['industry']
        temperature = float(request.form['temperature'])
        population  = float(request.form['population'])
        prev_cons   = float(request.form['prev_consumption'])
        # Encode string inputs
        region_enc   = le_region.transform([region])[0]
        season_enc   = le_season.transform([season])[0]
        day_enc      = le_day.transform([day_type])[0]
        industry_enc = le_industry.transform([industry])[0]
        features = np.array([[region_enc, season_enc, day_enc,
                               industry_enc, temperature, population, prev_cons]])
        prediction = model.predict(features)[0]
        total_cons  = round(float(prediction[0]), 2)
        td_loss     = round(float(prediction[1]), 2)
        loss_pct    = round((td_loss / total_cons) * 100, 1) if total_cons else 0
        return render_template('index.html',
                               regions=list(le_region.classes_),
                               seasons=list(le_season.classes_),
                               day_types=list(le_day.classes_),
                               industries=list(le_industry.classes_),
                               total_consumption=total_cons,
                               td_loss=td_loss,
                               loss_pct=loss_pct,
                               success=True)
    except Exception as e:
        return render_template('index.html',
                               regions=list(le_region.classes_),
                               seasons=list(le_season.classes_),
                               day_types=list(le_day.classes_),
                               industries=list(le_industry.classes_),
                               error=str(e))
if __name__ == "__main__":
    app.run(debug=True)