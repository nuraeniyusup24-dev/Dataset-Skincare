from flask import Flask, render_template, request, jsonify
import pandas as pd
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

df_global = None

def load_default():
    global df_global
    if os.path.exists('skincare_indonesia.csv'):
        df_global = pd.read_csv('skincare_indonesia.csv')

load_default()

@app.route('/')
def index():
    return render_template('index.html')

# ================== UPLOAD ==================
@app.route('/upload', methods=['POST'])
def upload():
    global df_global
    file = request.files.get('file')

    if not file or not file.filename.endswith('.csv'):
        return jsonify({'error': 'File harus CSV'}), 400

    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    df_global = pd.read_csv(path)

    return jsonify({
        'message': 'Upload berhasil',
        'rows': len(df_global),
        'columns': list(df_global.columns)
    })

# ================== DATA ==================
@app.route('/data')
def data():
    global df_global
    if df_global is None:
        return jsonify({'data': [], 'total': 0, 'page': 1, 'pages': 1, 'columns': []})

    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))
    search = request.args.get('search', '').lower()

    df = df_global.copy()

    if search:
        df = df[df.apply(lambda r: r.astype(str).str.lower().str.contains(search).any(), axis=1)]

    total = len(df)
    start = (page - 1) * per_page
    end = start + per_page

    return jsonify({
        'data': df.iloc[start:end].fillna('').to_dict(orient='records'),
        'total': total,
        'page': page,
        'pages': (total // per_page) + 1,
        'columns': list(df.columns)
    })

# ================== STATS ==================
@app.route('/stats')
def stats():
    global df_global
    if df_global is None:
        return jsonify({})

    df = df_global.copy()

    stats = {
        'total_products': len(df),
        'total_columns': len(df.columns),
        'columns': list(df.columns),
        'brands': [],
        'categories': [],
        'avg_rating': 0
    }

    # Brand
    brand_col = next((c for c in df.columns if 'nama' in c.lower()), None)
    if brand_col:
        stats['brands'] = df[brand_col].dropna().unique().tolist()

    # Category
    cat_col = next((c for c in df.columns if 'category' in c.lower()), None)
    if cat_col:
        stats['categories'] = df[cat_col].dropna().unique().tolist()

    # Rating
    rating_col = next((c for c in df.columns if 'rating' in c.lower()), None)
    if rating_col:
        ratings = pd.to_numeric(df[rating_col], errors='coerce').dropna()
        if len(ratings):
            stats['avg_rating'] = float(ratings.mean())

    return jsonify(stats)

# ================== RECOMMEND ==================
@app.route('/recommend', methods=['POST'])
def recommend():
    global df_global
    if df_global is None:
        return jsonify({'recommendations': [], 'total_found': 0})

    body = request.json

    df = df_global.copy()

    rating_col = next((c for c in df.columns if 'rating' in c.lower()), None)

    if rating_col:
        df[rating_col] = pd.to_numeric(df[rating_col], errors='coerce')
        df = df.sort_values(rating_col, ascending=False)

    return jsonify({
        'recommendations': df.head(6).fillna('').to_dict(orient='records'),
        'total_found': len(df)
    })

# ================== RUN ==================
if __name__ == '__main__':
    app.run(debug=True)