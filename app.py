# # # from flask import Flask, request, session, render_template_string, redirect, url_for
# # # import mysql.connector
# # # from mysql.connector import Error
# # # import os
# # # from werkzeug.utils import secure_filename
# # # import uuid

# # # app = Flask(__name__)
# # # app.secret_key = 'your_secret_key_here'  # Change in production!

# # # # MySQL Config (using mysql.connector)
# # # app.config['MYSQL_HOST'] = 'localhost'
# # # app.config['MYSQL_USER'] = 'root'
# # # app.config['MYSQL_PASSWORD'] = '1234'  # UPDATE THIS!
# # # app.config['MYSQL_DB'] = 'voting_db'

# # # # Upload config
# # # UPLOAD_FOLDER = 'static/uploads'
# # # ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
# # # app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# # # os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# # # def get_db_connection():
# # #     """Create and return a new MySQL connection"""
# # #     try:
# # #         connection = mysql.connector.connect(
# # #             host=app.config['MYSQL_HOST'],
# # #             user=app.config['MYSQL_USER'],
# # #             password=app.config['MYSQL_PASSWORD'],
# # #             database=app.config['MYSQL_DB']
# # #         )
# # #         return connection
# # #     except Error as e:
# # #         print(f"Error connecting to MySQL: {e}")
# # #         return None

# # # def allowed_file(filename):
# # #     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# # # # HTML Templates (Embedded)
# # # HTML_HOME = '''
# # # <!DOCTYPE html>
# # # <html><head><title>EVM Voting</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container">
# # # <h1>EVM-Style Voting System</h1>
# # # <a href="/create_poll" class="btn admin">Admin: Create Poll</a>

# # # {% if top_leader %}
# # #     <div class="top-leader">
# # #         <h2>Current Top Leader (1st Position)</h2>
# # #         <div class="leader-card">
# # #             {% if top_leader.image %}<img src="/static/uploads/{{ top_leader.image }}" alt="{{ top_leader.name }}" class="leader-img">{% endif %}
# # #             <h3>{{ top_leader.name }}</h3>
# # #             <p>Votes: {{ top_leader.votes }} | From Poll #{{ top_leader.poll_id }}</p>
# # #         </div>
# # #     </div>
# # # {% else %}
# # #     <div class="top-leader">
# # #         <h2>No Top Leader Yet</h2>
# # #         <p>Create a poll and start voting!</p>
# # #     </div>
# # # {% endif %}

# # # <h2>Available Polls:</h2>
# # # <ul>{% if polls %}{% for poll in polls %}<li><a href="/voter_details/{{ poll[0] }}" class="btn">{{ poll[1] }}</a></li>{% endfor %}{% else %}<li>No polls. Create one!</li>{% endif %}</ul>
# # # </div></body></html>
# # # '''

# # # HTML_VOTER_FORM = '''
# # # <!DOCTYPE html>
# # # <html><head><title>Enter Details</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container">
# # # <h1>Voter Verification (Like EVM)</h1>
# # # <p>For "{{ question }}"</p>
# # # <form method="POST">
# # #     <label>Voter ID: <input type="text" name="voter_id" required placeholder="VOTER001"></label><br>
# # #     <label>Name: <input type="text" name="name" required></label><br>
# # #     <label>Age: <input type="number" name="age" min="18" required></label><br>
# # #     <label>Address: <textarea name="address"></textarea></label><br>
# # #     <button type="submit" class="btn green">Verify & Proceed</button>
# # # </form>
# # # </div></body></html>
# # # '''

# # # HTML_POLL = '''
# # # <!DOCTYPE html>
# # # <html><head><title>{{ question }}</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container">
# # # <h1>{{ question }}</h1>
# # # <p>Voter: {{ voter_id }} | Status: {% if voted %}Voted{% else %}Ready{% endif %}</p>
# # # <form method="POST">{% for opt_id, opt_text, image_path in options %}
# # #     <label class="candidate-option">
# # #         {% if image_path %}<img src="/static/uploads/{{ image_path }}" alt="{{ opt_text }}" class="candidate-img">{% endif %}
# # #         <input type="radio" name="option_id" value="{{ opt_id }}" {% if voted == opt_id %}checked disabled{% endif %}>
# # #         <span>{{ opt_text }}</span>
# # #     </label><br>{% endfor %}
# # #     <button type="submit" class="btn green" {% if voted %}disabled{% endif %}>Cast Vote</button>
# # # </form>
# # # <h2>Live Results:</h2><ul>{% for opt_id, opt_text, image_path, count in results %}<li>{% if image_path %}<img src="/static/uploads/{{ image_path }}" alt="{{ opt_text }}" class="result-img">{% endif %}{{ opt_text }}: {{ count }} {% if voted == opt_id %}Your Vote{% endif %}</li>{% endfor %}</ul>
# # # <a href="/" class="btn">Home</a>
# # # </div></body></html>
# # # '''

# # # HTML_RESULTS = '''
# # # <!DOCTYPE html>
# # # <html><head><title>Results</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container">
# # # <h1>Results: {{ question }}</h1>
# # # <p>Voter: {{ voter_id }}</p>
# # # <ol>{% for opt_id, opt_text, image_path, count in ranked_results %}
# # #     <li class="{% if user_voted_id == opt_id %}highlight{% endif %}">
# # #         {% if image_path %}<img src="/static/uploads/{{ image_path }}" alt="{{ opt_text }}" class="result-img">{% endif %}
# # #         {{ opt_text }}: {{ count }} votes {% if user_voted_id == opt_id %}(Your Vote - Pos {{ loop.index }}){% endif %}
# # #     </li>{% endfor %}</ol>
# # # <a href="/" class="btn">Home</a>
# # # </div></body></html>
# # # '''

# # # HTML_VOTE_ERROR = '''
# # # <!DOCTYPE html>
# # # <html><head><title>Error</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container error">
# # # <h1>Already Voted!</h1>
# # # <p>{{ voter_id }}, you voted on "{{ question }}".</p>
# # # <a href="/" class="btn">Home</a>
# # # </div></body></html>
# # # '''

# # # HTML_CREATE = '''
# # # <!DOCTYPE html>
# # # <html><head><title>Create Poll</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container">
# # # <h1>Create Poll</h1>
# # # <form method="POST" enctype="multipart/form-data">
# # #     <label>Question: <input type="text" name="question" required placeholder="Best Leader?"></label><br><br>
# # #     <h3>Candidates:</h3>
# # #     <div id="candidates">
# # #         <div class="candidate-row">
# # #             <input type="text" name="candidate_name[]" placeholder="Name 1" required>
# # #             <input type="file" name="candidate_image[]" accept="image/*" required>
# # #             <button type="button" onclick="removeRow(this)">Remove</button>
# # #         </div>
# # #     </div>
# # #     <button type="button" onclick="addCandidate()">+ Add Candidate</button><br><br>
# # #     <button type="submit" class="btn green">Preview EVM</button>
# # # </form>
# # # <script>
# # # let rowCount = 1;
# # # function addCandidate() {
# # #     const div = document.createElement('div');
# # #     div.className = 'candidate-row';
# # #     div.innerHTML = `<input type="text" name="candidate_name[]" placeholder="Name ${++rowCount}" required>
# # #                      <input type="file" name="candidate_image[]" accept="image/*" required>
# # #                      <button type="button" onclick="removeRow(this)">Remove</button>`;
# # #     document.getElementById('candidates').appendChild(div);
# # # }
# # # function removeRow(btn) { btn.parentElement.remove(); }
# # # </script>
# # # <a href="/" class="btn">Home</a>
# # # </div></body></html>
# # # '''

# # # HTML_PREVIEW = '''
# # # <!DOCTYPE html>
# # # <html><head><title>Preview</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container">
# # # <h1>EVM Preview: {{ temp_data.question }}</h1>
# # # <p>Like real EVM: Symbol/Image upar, name niche.</p>
# # # <form method="POST" action="/confirm_poll/{{ temp_id }}">
# # #     <div class="evm-preview">
# # #         {% for cand in temp_data.candidates %}
# # #             <label class="candidate-option">
# # #                 <img src="/static/uploads/{{ cand.image }}" alt="{{ cand.name }}" class="candidate-img">
# # #                 <span>{{ cand.name }}</span>
# # #             </label>
# # #         {% endfor %}
# # #     </div>
# # #     <button type="submit" class="btn green">Confirm & Create</button>
# # # </form>
# # # <a href="/create_poll" class="btn">Edit</a>
# # # </div></body></html>
# # # '''

# # # # Routes
# # # @app.route('/')
# # # def home():
# # #     conn = get_db_connection()
# # #     if not conn:
# # #         return "Database connection failed!", 500
# # #     cur = conn.cursor()
    
# # #     # Fetch all polls
# # #     cur.execute('SELECT id, question FROM polls ORDER BY created_at DESC')
# # #     polls = cur.fetchall()
    
# # #     # Fetch top leader from latest poll
# # #     top_leader = None
# # #     if polls:
# # #         latest_poll_id = polls[0][0]
# # #         cur.execute('''
# # #             SELECT o.id, o.option_text, o.image_path, COUNT(v.id) as vote_count
# # #             FROM options o LEFT JOIN votes v ON o.id = v.option_id
# # #             WHERE o.poll_id = %s GROUP BY o.id ORDER BY vote_count DESC LIMIT 1
# # #         ''', (latest_poll_id,))
# # #         top_leader_result = cur.fetchone()
# # #         if top_leader_result:
# # #             top_leader = {
# # #                 'name': top_leader_result[1],
# # #                 'image': top_leader_result[2],
# # #                 'votes': top_leader_result[3],
# # #                 'poll_id': latest_poll_id
# # #             }
    
# # #     cur.close()
# # #     conn.close()
# # #     return render_template_string(HTML_HOME, polls=polls, top_leader=top_leader)

# # # @app.route('/voter_details/<int:poll_id>', methods=['GET', 'POST'])
# # # def voter_details(poll_id):
# # #     conn = get_db_connection()
# # #     if not conn:
# # #         return "Database error!", 500
# # #     cur = conn.cursor()
    
# # #     if request.method == 'POST':
# # #         voter_id = request.form['voter_id']
# # #         name = request.form['name']
# # #         age = request.form['age']
# # #         address = request.form['address']
        
# # #         cur.execute('SELECT id FROM voters WHERE voter_id=%s', (voter_id,))
# # #         if not cur.fetchone():
# # #             cur.execute('INSERT INTO voters (voter_id, name, age, address) VALUES (%s, %s, %s, %s)', 
# # #                         (voter_id, name, age, address))
# # #             conn.commit()
        
# # #         session['voter_id'] = voter_id
# # #         cur.close()
# # #         conn.close()
# # #         return redirect(url_for('poll', poll_id=poll_id))
    
# # #     cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
# # #     question_result = cur.fetchone()
# # #     question = question_result[0] if question_result else "Unknown Poll"
    
# # #     cur.close()
# # #     conn.close()
# # #     return render_template_string(HTML_VOTER_FORM, poll_id=poll_id, question=question)

# # # @app.route('/poll/<int:poll_id>', methods=['GET', 'POST'])
# # # def poll(poll_id):
# # #     conn = get_db_connection()
# # #     if not conn:
# # #         return "Database error!", 500
# # #     cur = conn.cursor()
    
# # #     cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
# # #     question_result = cur.fetchone()
# # #     if not question_result:
# # #         cur.close()
# # #         conn.close()
# # #         return 'Poll not found!', 404
# # #     question = question_result[0]
    
# # #     voter_id = session.get('voter_id')
# # #     if not voter_id:
# # #         cur.close()
# # #         conn.close()
# # #         return redirect(url_for('voter_details', poll_id=poll_id))
    
# # #     if request.method == 'POST':
# # #         option_id = request.form['option_id']
        
# # #         cur.execute('SELECT id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id, voter_id))
# # #         if cur.fetchone():
# # #             cur.close()
# # #             conn.close()
# # #             return render_template_string(HTML_VOTE_ERROR, question=question, voter_id=voter_id)
        
# # #         cur.execute('INSERT INTO votes (poll_id, option_id, voter_id) VALUES (%s, %s, %s)', 
# # #                     (poll_id, option_id, voter_id))
# # #         conn.commit()
# # #         cur.close()
# # #         conn.close()
# # #         return redirect(url_for('results', poll_id=poll_id))
    
# # #     cur.execute('SELECT id, option_text, image_path FROM options WHERE poll_id=%s', (poll_id,))
# # #     options = cur.fetchall()
    
# # #     results = []
# # #     voted_option = None
# # #     for opt_id, opt_text, image_path in options:
# # #         cur.execute('SELECT COUNT(*) FROM votes WHERE option_id=%s', (opt_id,))
# # #         count = cur.fetchone()[0]
# # #         results.append((opt_id, opt_text, image_path, count))
        
# # #         if voter_id:
# # #             cur.execute('SELECT option_id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id, voter_id))
# # #             voted = cur.fetchone()
# # #             if voted and voted[0] == opt_id:
# # #                 voted_option = opt_id
    
# # #     cur.close()
# # #     conn.close()
# # #     return render_template_string(HTML_POLL, poll_id=poll_id, question=question, options=options, 
# # #                                   results=results, voted=voted_option, voter_id=voter_id)

# # # @app.route('/results/<int:poll_id>')
# # # def results(poll_id):
# # #     conn = get_db_connection()
# # #     if not conn:
# # #         return "Database error!", 500
# # #     cur = conn.cursor()
    
# # #     cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
# # #     question_result = cur.fetchone()
# # #     if not question_result:
# # #         cur.close()
# # #         conn.close()
# # #         return "Poll not found!", 404
# # #     question = question_result[0]
    
# # #     cur.execute('''
# # #         SELECT o.id, o.option_text, o.image_path, COUNT(v.id) as vote_count
# # #         FROM options o LEFT JOIN votes v ON o.id = v.option_id
# # #         WHERE o.poll_id = %s GROUP BY o.id ORDER BY vote_count DESC
# # #     ''', (poll_id,))
# # #     ranked_results = cur.fetchall()
    
# # #     voter_id = session.get('voter_id')
# # #     user_voted_id = None
# # #     if voter_id:
# # #         cur.execute('SELECT option_id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id, voter_id))
# # #         voted = cur.fetchone()
# # #         user_voted_id = voted[0] if voted else None
    
# # #     cur.close()
# # #     conn.close()
# # #     return render_template_string(HTML_RESULTS, poll_id=poll_id, question=question, 
# # #                                   ranked_results=ranked_results, user_voted_id=user_voted_id, 
# # #                                   voter_id=voter_id)

# # # @app.route('/create_poll', methods=['GET', 'POST'])
# # # def create_poll():
# # #     if request.method == 'POST':
# # #         question = request.form['question']
# # #         temp_id = str(uuid.uuid4())
# # #         session['temp_poll'] = {
# # #             'temp_id': temp_id,
# # #             'question': question,
# # #             'candidates': []
# # #         }
        
# # #         candidate_names = request.form.getlist('candidate_name[]')
# # #         candidate_files = request.files.getlist('candidate_image[]')
        
# # #         for i, (name, file) in enumerate(zip(candidate_names, candidate_files)):
# # #             if name and file and allowed_file(file.filename) and file.filename != '':
# # #                 filename = secure_filename(file.filename)
# # #                 unique_filename = f"temp_{temp_id}_{i}_{filename}"
# # #                 filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
# # #                 file.save(filepath)
# # #                 session['temp_poll']['candidates'].append({
# # #                     'name': name,
# # #                     'image': unique_filename
# # #                 })
        
# # #         return redirect(url_for('preview_poll', temp_id=temp_id))
    
# # #     return render_template_string(HTML_CREATE)

# # # @app.route('/preview/<temp_id>')
# # # def preview_poll(temp_id):
# # #     if 'temp_poll' not in session or session['temp_poll'].get('temp_id') != temp_id:
# # #         return redirect(url_for('create_poll'))
    
# # #     temp_data = session['temp_poll']
# # #     return render_template_string(HTML_PREVIEW, temp_data=temp_data, temp_id=temp_id)

# # # @app.route('/confirm_poll/<temp_id>', methods=['POST'])
# # # def confirm_poll(temp_id):
# # #     if 'temp_poll' not in session or session['temp_poll'].get('temp_id') != temp_id:
# # #         return redirect(url_for('create_poll'))
    
# # #     temp_data = session['temp_poll']
# # #     question = temp_data['question']
# # #     candidates = temp_data['candidates']
    
# # #     conn = get_db_connection()
# # #     if not conn:
# # #         return "Database error!", 500
# # #     cur = conn.cursor()
    
# # #     cur.execute('INSERT INTO polls (question) VALUES (%s)', (question,))
# # #     poll_id = cur.lastrowid
    
# # #     for cand in candidates:
# # #         old_path = os.path.join(app.config['UPLOAD_FOLDER'], cand['image'])
# # #         if os.path.exists(old_path):
# # #             new_filename = cand['image'].replace(f"temp_{temp_id}_", "", 1).lstrip("0123456789_")
# # #             new_path = os.path.join(app.config['UPLOAD_FOLDER'], new_filename)
# # #             os.rename(old_path, new_path)
# # #             cand['image'] = new_filename
        
# # #         cur.execute('INSERT INTO options (poll_id, option_text, image_path) VALUES (%s, %s, %s)', 
# # #                     (poll_id, cand['name'], cand['image']))
    
# # #     conn.commit()
# # #     cur.close()
# # #     conn.close()
# # #     session.pop('temp_poll', None)
# # #     return redirect(url_for('home'))

# # # if __name__ == '__main__':
# # #     app.run(debug=True)
# # # from flask import Flask, request, session, render_template_string, redirect, url_for
# # # import mysql.connector
# # # from mysql.connector import Error
# # # import os
# # # from werkzeug.utils import secure_filename
# # # import uuid

# # # app = Flask(__name__)
# # # app.secret_key = 'your_secret_key_here'  # Change in production!

# # # # MySQL Config (using mysql.connector)
# # # app.config['MYSQL_HOST'] = 'localhost'
# # # app.config['MYSQL_USER'] = 'root'
# # # app.config['MYSQL_PASSWORD'] = '1234'  # UPDATE THIS!
# # # app.config['MYSQL_DB'] = 'voting_db'

# # # # Upload config
# # # UPLOAD_FOLDER = 'static/uploads'
# # # ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
# # # app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# # # os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# # # def get_db_connection():
# # #     """Create and return a new MySQL connection"""
# # #     try:
# # #         connection = mysql.connector.connect(
# # #             host=app.config['MYSQL_HOST'],
# # #             user=app.config['MYSQL_USER'],
# # #             password=app.config['MYSQL_PASSWORD'],
# # #             database=app.config['MYSQL_DB']
# # #         )
# # #         return connection
# # #     except Error as e:
# # #         print(f"Error connecting to MySQL: {e}")
# # #         return None

# # # def allowed_file(filename):
# # #     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# # # # HTML Templates (Embedded)
# # # HTML_HOME = '''
# # # <!DOCTYPE html>
# # # <html><head><title>EVM Voting</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container">
# # # <h1>EVM-Style Voting System</h1>
# # # <a href="/create_poll" class="btn admin">Admin: Create Poll</a>

# # # {% if top_leader %}
# # #     <div class="top-leader">
# # #         <h2>Current Top Leader (1st Position)</h2>
# # #         <div class="leader-card">
# # #             {% if top_leader.image %}<img src="/static/uploads/{{ top_leader.image }}" alt="{{ top_leader.name }}" class="leader-img">{% endif %}
# # #             <h3>{{ top_leader.name }}</h3>
# # #             <p>Votes: {{ top_leader.votes }} | From Poll #{{ top_leader.poll_id }}</p>
# # #         </div>
# # #     </div>
# # # {% else %}
# # #     <div class="top-leader">
# # #         <h2>No Top Leader Yet</h2>
# # #         <p>Create a poll and start voting!</p>
# # #     </div>
# # # {% endif %}

# # # <h2>Available Polls:</h2>
# # # <ul>{% if polls %}{% for poll in polls %}<li><a href="/voter_details/{{ poll[0] }}" class="btn">{{ poll[1] }}</a></li>{% endfor %}{% else %}<li>No polls. Create one!</li>{% endif %}</ul>
# # # </div></body></html>
# # # '''

# # # HTML_VOTER_FORM = '''
# # # <!DOCTYPE html>
# # # <html><head><title>Enter Details</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container">
# # # <h1>Voter Verification (Like EVM)</h1>
# # # <p>For "{{ question }}"</p>
# # # <form method="POST">
# # #     <label>Voter ID: <input type="text" name="voter_id" required placeholder="VOTER001"></label><br>
# # #     <label>Name: <input type="text" name="name" required></label><br>
# # #     <label>Age: <input type="number" name="age" min="18" required></label><br>
# # #     <label>Address: <textarea name="address"></textarea></label><br>
# # #     <button type="submit" class="btn green">Verify & Proceed</button>
# # # </form>
# # # </div></body></html>
# # # '''

# # # HTML_POLL = '''
# # # <!DOCTYPE html>
# # # <html><head><title>{{ question }}</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container">
# # # <h1>{{ question }}</h1>
# # # <p>Voter: {{ voter_id }} | Status: {% if voted %}Voted{% else %}Ready{% endif %}</p>
# # # <form method="POST">{% for opt_id, opt_text, image_path in options %}
# # #     <label class="candidate-option">
# # #         {% if image_path %}<img src="/static/uploads/{{ image_path }}" alt="{{ opt_text }}" class="candidate-img">{% endif %}
# # #         <input type="radio" name="option_id" value="{{ opt_id }}" {% if voted == opt_id %}checked disabled{% endif %}>
# # #         <span>{{ opt_text }}</span>
# # #     </label><br>{% endfor %}
# # #     <button type="submit" class="btn green" {% if voted %}disabled{% endif %}>Cast Vote</button>
# # # </form>
# # # <h2>Live Results:</h2><ul>{% for opt_id, opt_text, image_path, count in results %}<li>{% if image_path %}<img src="/static/uploads/{{ image_path }}" alt="{{ opt_text }}" class="result-img">{% endif %}{{ opt_text }}: {{ count }} {% if voted == opt_id %}Your Vote{% endif %}</li>{% endfor %}</ul>
# # # <a href="/" class="btn">Home</a>
# # # </div></body></html>
# # # '''

# # # HTML_RESULTS = '''
# # # <!DOCTYPE html>
# # # <html><head><title>Results</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container">
# # # <h1>Results: {{ question }}</h1>
# # # <p>Voter: {{ voter_id }}</p>
# # # <ol>{% for opt_id, opt_text, image_path, count in ranked_results %}
# # #     <li class="{% if user_voted_id == opt_id %}highlight{% endif %}">
# # #         {% if image_path %}<img src="/static/uploads/{{ image_path }}" alt="{{ opt_text }}" class="result-img">{% endif %}
# # #         {{ opt_text }}: {{ count }} votes {% if user_voted_id == opt_id %}(Your Vote - Pos {{ loop.index }}){% endif %}
# # #     </li>{% endfor %}</ol>
# # # <a href="/" class="btn">Home</a>
# # # </div></body></html>
# # # '''

# # # HTML_VOTE_ERROR = '''
# # # <!DOCTYPE html>
# # # <html><head><title>Error</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container error">
# # # <h1>Already Voted!</h1>
# # # <p>{{ voter_id }}, you voted on "{{ question }}".</p>
# # # <a href="/" class="btn">Home</a>
# # # </div></body></html>
# # # '''

# # # HTML_CREATE = '''
# # # <!DOCTYPE html>
# # # <html><head><title>Create Poll</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container">
# # # <h1>Create Poll</h1>
# # # <form method="POST" enctype="multipart/form-data">
# # #     <label>Question: <input type="text" name="question" required placeholder="Best Leader?"></label><br><br>
# # #     <h3>Candidates:</h3>
# # #     <div id="candidates">
# # #         <div class="candidate-row">
# # #             <input type="text" name="candidate_name[]" placeholder="Name 1" required>
# # #             <input type="file" name="candidate_image[]" accept="image/*" required>
# # #             <button type="button" onclick="removeRow(this)">Remove</button>
# # #         </div>
# # #     </div>
# # #     <button type="button" onclick="addCandidate()">+ Add Candidate</button><br><br>
# # #     <button type="submit" class="btn green">Preview EVM</button>
# # # </form>
# # # <script>
# # # let rowCount = 1;
# # # function addCandidate() {
# # #     const div = document.createElement('div');
# # #     div.className = 'candidate-row';
# # #     div.innerHTML = `<input type="text" name="candidate_name[]" placeholder="Name ${++rowCount}" required>
# # #                      <input type="file" name="candidate_image[]" accept="image/*" required>
# # #                      <button type="button" onclick="removeRow(this)">Remove</button>`;
# # #     document.getElementById('candidates').appendChild(div);
# # # }
# # # function removeRow(btn) { btn.parentElement.remove(); }
# # # </script>
# # # <a href="/" class="btn">Home</a>
# # # </div></body></html>
# # # '''

# # # HTML_PREVIEW = '''
# # # <!DOCTYPE html>
# # # <html><head><title>Preview</title><link rel="stylesheet" href="/static/style.css"></head>
# # # <body><div class="container">
# # # <h1>EVM Preview: {{ temp_data.question }}</h1>
# # # <p>Like real EVM: Symbol/Image upar, name niche.</p>
# # # <form method="POST" action="/confirm_poll/{{ temp_id }}">
# # #     <div class="evm-preview">
# # #         {% for cand in temp_data.candidates %}
# # #             <label class="candidate-option">
# # #                 <img src="/static/uploads/{{ cand.image }}" alt="{{ cand.name }}" class="candidate-img">
# # #                 <span>{{ cand.name }}</span>
# # #             </label>
# # #         {% endfor %}
# # #     </div>
# # #     <button type="submit" class="btn green">Confirm & Create</button>
# # # </form>
# # # <a href="/create_poll" class="btn">Edit</a>
# # # </div></body></html>
# # # '''

# # # # Routes
# # # @app.route('/')
# # # def home():
# # #     conn = get_db_connection()
# # #     if not conn:
# # #         return "Database connection failed!", 500
# # #     cur = conn.cursor()
    
# # #     # Fetch all polls
# # #     cur.execute('SELECT id, question FROM polls ORDER BY created_at DESC')
# # #     polls = cur.fetchall()
    
# # #     # Fetch top leader from latest poll
# # #     top_leader = None
# # #     if polls:
# # #         latest_poll_id = polls[0][0]
# # #         cur.execute('''
# # #             SELECT o.id, o.option_text, o.image_path, COUNT(v.id) as vote_count
# # #             FROM options o LEFT JOIN votes v ON o.id = v.option_id
# # #             WHERE o.poll_id = %s GROUP BY o.id ORDER BY vote_count DESC LIMIT 1
# # #         ''', (latest_poll_id,))
# # #         top_leader_result = cur.fetchone()
# # #         if top_leader_result:
# # #             top_leader = {
# # #                 'name': top_leader_result[1],
# # #                 'image': top_leader_result[2],
# # #                 'votes': top_leader_result[3],
# # #                 'poll_id': latest_poll_id
# # #             }
    
# # #     cur.close()
# # #     conn.close()
# # #     return render_template_string(HTML_HOME, polls=polls, top_leader=top_leader)

# # # @app.route('/voter_details/<int:poll_id>', methods=['GET', 'POST'])
# # # def voter_details(poll_id):
# # #     conn = get_db_connection()
# # #     if not conn:
# # #         return "Database error!", 500
# # #     cur = conn.cursor()
    
# # #     if request.method == 'POST':
# # #         voter_id = request.form['voter_id']
# # #         name = request.form['name']
# # #         age = request.form['age']
# # #         address = request.form['address']
        
# # #         cur.execute('SELECT id FROM voters WHERE voter_id=%s', (voter_id,))
# # #         if not cur.fetchone():
# # #             cur.execute('INSERT INTO voters (voter_id, name, age, address) VALUES (%s, %s, %s, %s)', 
# # #                         (voter_id, name, age, address))
# # #             conn.commit()
        
# # #         session['voter_id'] = voter_id
# # #         cur.close()
# # #         conn.close()
# # #         return redirect(url_for('poll', poll_id=poll_id))
    
# # #     cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
# # #     question_result = cur.fetchone()
# # #     question = question_result[0] if question_result else "Unknown Poll"
    
# # #     cur.close()
# # #     conn.close()
# # #     return render_template_string(HTML_VOTER_FORM, poll_id=poll_id, question=question)

# # # @app.route('/poll/<int:poll_id>', methods=['GET', 'POST'])
# # # def poll(poll_id):
# # #     conn = get_db_connection()
# # #     if not conn:
# # #         return "Database error!", 500
# # #     cur = conn.cursor()
    
# # #     cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
# # #     question_result = cur.fetchone()
# # #     if not question_result:
# # #         cur.close()
# # #         conn.close()
# # #         return 'Poll not found!', 404
# # #     question = question_result[0]
    
# # #     voter_id = session.get('voter_id')
# # #     if not voter_id:
# # #         cur.close()
# # #         conn.close()
# # #         return redirect(url_for('voter_details', poll_id=poll_id))
    
# # #     if request.method == 'POST':
# # #         option_id = request.form['option_id']
        
# # #         cur.execute('SELECT id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id, voter_id))
# # #         if cur.fetchone():
# # #             cur.close()
# # #             conn.close()
# # #             return render_template_string(HTML_VOTE_ERROR, question=question, voter_id=voter_id)
        
# # #         cur.execute('INSERT INTO votes (poll_id, option_id, voter_id) VALUES (%s, %s, %s)', 
# # #                     (poll_id, option_id, voter_id))
# # #         conn.commit()
# # #         cur.close()
# # #         conn.close()
# # #         return redirect(url_for('results', poll_id=poll_id))
    
# # #     cur.execute('SELECT id, option_text, image_path FROM options WHERE poll_id=%s', (poll_id,))
# # #     options = cur.fetchall()
    
# # #     results = []
# # #     voted_option = None
# # #     for opt_id, opt_text, image_path in options:
# # #         cur.execute('SELECT COUNT(*) FROM votes WHERE option_id=%s', (opt_id,))
# # #         count = cur.fetchone()[0]
# # #         results.append((opt_id, opt_text, image_path, count))
        
# # #         if voter_id:
# # #             cur.execute('SELECT option_id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id, voter_id))
# # #             voted = cur.fetchone()
# # #             if voted and voted[0] == opt_id:
# # #                 voted_option = opt_id
    
# # #     cur.close()
# # #     conn.close()
# # #     return render_template_string(HTML_POLL, poll_id=poll_id, question=question, options=options, 
# # #                                   results=results, voted=voted_option, voter_id=voter_id)

# # # @app.route('/results/<int:poll_id>')
# # # def results(poll_id):
# # #     conn = get_db_connection()
# # #     if not conn:
# # #         return "Database error!", 500
# # #     cur = conn.cursor()
    
# # #     cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
# # #     question_result = cur.fetchone()
# # #     if not question_result:
# # #         cur.close()
# # #         conn.close()
# # #         return "Poll not found!", 404
# # #     question = question_result[0]
    
# # #     cur.execute('''
# # #         SELECT o.id, o.option_text, o.image_path, COUNT(v.id) as vote_count
# # #         FROM options o LEFT JOIN votes v ON o.id = v.option_id
# # #         WHERE o.poll_id = %s GROUP BY o.id ORDER BY vote_count DESC
# # #     ''', (poll_id,))
# # #     ranked_results = cur.fetchall()
    
# # #     voter_id = session.get('voter_id')
# # #     user_voted_id = None
# # #     if voter_id:
# # #         cur.execute('SELECT option_id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id, voter_id))
# # #         voted = cur.fetchone()
# # #         user_voted_id = voted[0] if voted else None
    
# # #     cur.close()
# # #     conn.close()
# # #     return render_template_string(HTML_RESULTS, poll_id=poll_id, question=question, 
# # #                                   ranked_results=ranked_results, user_voted_id=user_voted_id, 
# # #                                   voter_id=voter_id)

# # # @app.route('/create_poll', methods=['GET', 'POST'])
# # # def create_poll():
# # #     if request.method == 'POST':
# # #         question = request.form['question']
# # #         temp_id = str(uuid.uuid4())
# # #         session['temp_poll'] = {
# # #             'temp_id': temp_id,
# # #             'question': question,
# # #             'candidates': []
# # #         }
        
# # #         candidate_names = request.form.getlist('candidate_name[]')
# # #         candidate_files = request.files.getlist('candidate_image[]')
        
# # #         for i, (name, file) in enumerate(zip(candidate_names, candidate_files)):
# # #             if name and file and allowed_file(file.filename) and file.filename != '':
# # #                 filename = secure_filename(file.filename)
# # #                 unique_filename = f"temp_{temp_id}_{i}_{filename}"
# # #                 filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
# # #                 file.save(filepath)
# # #                 session['temp_poll']['candidates'].append({
# # #                     'name': name,
# # #                     'image': unique_filename
# # #                 })
        
# # #         return redirect(url_for('preview_poll', temp_id=temp_id))
    
# # #     return render_template_string(HTML_CREATE)

# # # @app.route('/preview/<temp_id>')
# # # def preview_poll(temp_id):
# # #     if 'temp_poll' not in session or session['temp_poll'].get('temp_id') != temp_id:
# # #         return redirect(url_for('create_poll'))
    
# # #     temp_data = session['temp_poll']
# # #     return render_template_string(HTML_PREVIEW, temp_data=temp_data, temp_id=temp_id)

# # # @app.route('/confirm_poll/<temp_id>', methods=['POST'])
# # # def confirm_poll(temp_id):
# # #     if 'temp_poll' not in session or session['temp_poll'].get('temp_id') != temp_id:
# # #         return redirect(url_for('create_poll'))
    
# # #     temp_data = session['temp_poll']
# # #     question = temp_data['question']
# # #     candidates = temp_data['candidates']
    
# # #     conn = get_db_connection()
# # #     if not conn:
# # #         return "Database error!", 500
# # #     cur = conn.cursor()
    
# # #     cur.execute('INSERT INTO polls (question) VALUES (%s)', (question,))
# # #     poll_id = cur.lastrowid
    
# # #     for cand in candidates:
# # #         old_path = os.path.join(app.config['UPLOAD_FOLDER'], cand['image'])
# # #         if os.path.exists(old_path):
# # #             new_filename = cand['image'].replace(f"temp_{temp_id}_", "", 1).lstrip("0123456789_")
# # #             new_path = os.path.join(app.config['UPLOAD_FOLDER'], new_filename)
# # #             os.rename(old_path, new_path)
# # #             cand['image'] = new_filename
        
# # #         cur.execute('INSERT INTO options (poll_id, option_text, image_path) VALUES (%s, %s, %s)', 
# # #                     (poll_id, cand['name'], cand['image']))
    
# # #     conn.commit()
# # #     cur.close()
# # #     conn.close()
# # #     session.pop('temp_poll', None)
# # #     return redirect(url_for('home'))

# # # if __name__ == '__main__':
# # #     app.run(debug=True)

# # # --------------------------------------------------------------
# # #  EVM-STYLE VOTING SYSTEM + MATPLOTLIB + NUMPY + CHARTS
# # #  Fully working, bug-free, ready to run
# # # --------------------------------------------------------------
# # # app.py
# # from flask import (
# #     Flask, request, session, render_template_string,
# #     redirect, url_for, send_from_directory
# # )
# # import mysql.connector
# # from mysql.connector import Error
# # import os
# # from werkzeug.utils import secure_filename
# # import uuid
# # import matplotlib.pyplot as plt
# # import numpy as np
# # from datetime import datetime

# # app = Flask(__name__)
# # app.secret_key = 'evm_voting_2025_secret_key_change_in_prod'

# # # Folders
# # UPLOAD_FOLDER = 'static/uploads'
# # CHART_FOLDER = 'static/charts'
# # ALLOWED_EXT = {'png', 'jpg', 'jpeg'}

# # app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# # app.config['CHART_FOLDER'] = CHART_FOLDER

# # os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# # os.makedirs(CHART_FOLDER, exist_ok=True)

# # # MySQL
# # def get_db():
# #     try:
# #         return mysql.connector.connect(
# #             host='localhost',
# #             user='root',
# #             password='1234',
# #             database='voting_db'
# #         )
# #     except Error as e:
# #         print('DB Error:', e)
# #         return None

# # def allowed_file(fname):
# #     return '.' in fname and fname.rsplit('.', 1)[1].lower() in ALLOWED_EXT

# # # --------------------------------------------------------------
# # # CHART GENERATOR (Matplotlib + NumPy)
# # # --------------------------------------------------------------
# # def make_charts(poll_id, labels, votes):
# #     if not votes or sum(votes) == 0:
# #         return None, None

# #     # Clean old charts
# #     for f in os.listdir(CHART_FOLDER):
# #         if f.startswith(f'poll_{poll_id}_'):
# #             os.remove(os.path.join(CHART_FOLDER, f))

# #     n = len(labels)
# #     colors = plt.cm.viridis(np.linspace(0.3, 0.9, n))

# #     # === BAR CHART ===
# #     plt.figure(figsize=(11, 6))
# #     bars = plt.bar(labels, votes, color=colors, edgecolor='black', linewidth=1.2, alpha=0.9)
# #     plt.title('Candidate Vote Count', fontsize=18, fontweight='bold', pad=20)
# #     plt.ylabel('Votes', fontsize=14)
# #     plt.xlabel('Candidates', fontsize=14)
# #     plt.xticks(rotation=45, ha='right', fontsize=11)
# #     plt.grid(axis='y', alpha=0.3, linestyle='--')

# #     for bar in bars:
# #         h = bar.get_height()
# #         plt.text(bar.get_x() + bar.get_width()/2, h + max(votes)*0.01,
# #                  f'{int(h)}', ha='center', va='bottom', fontweight='bold', fontsize=11)

# #     plt.tight_layout()
# #     bar_path = os.path.join(CHART_FOLDER, f'poll_{poll_id}_bar.png')
# #     plt.savefig(bar_path, dpi=150, bbox_inches='tight', facecolor='#f8f9fa')
# #     plt.close()

# #     # === PIE CHART ===
# #     plt.figure(figsize=(9, 9))
# #     wedges, texts, autotexts = plt.pie(
# #         votes, labels=labels, autopct=lambda pct: f'{pct:.1f}%\n({int(pct/100*sum(votes))})',
# #         startangle=90, colors=colors, textprops={'fontsize': 11, 'fontweight': 'bold'},
# #         wedgeprops={'edgecolor': 'white', 'linewidth': 2}
# #     )
# #     plt.title('Vote Distribution %', fontsize=18, fontweight='bold', pad=20)
# #     centre_circle = plt.Circle((0,0), 0.70, fc='white')
# #     fig = plt.gcf()
# #     fig.gca().add_artist(centre_circle)
# #     plt.tight_layout()
# #     pie_path = os.path.join(CHART_FOLDER, f'poll_{poll_id}_pie.png')
# #     plt.savefig(pie_path, dpi=150, bbox_inches='tight', facecolor='#f8f9fa')
# #     plt.close()

# #     return f'charts/poll_{poll_id}_bar.png', f'charts/poll_{poll_id}_pie.png'

# # @app.route('/charts/<path:filename>')
# # def serve_chart(filename):
# #     return send_from_directory(CHART_FOLDER, filename)

# # # --------------------------------------------------------------
# # # BASE HTML WITH DARK MODE
# # # --------------------------------------------------------------
# # HTML_BASE = '''
# # <!DOCTYPE html>
# # <html lang="en" data-theme="light">
# # <head>
# #     <meta charset="UTF-8">
# #     <meta name="viewport" content="width=device-width, initial-scale=1.0">
# #     <title>EVM Voting System</title>
# #     <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
# #     <link rel="stylesheet" href="/static/style.css">
# #     <style>
# #         :root {
# #             --primary: #4361ee; --success: #06d6a0; --danger: #ef476f; --warning: #ffd166;
# #             --dark: #121212; --light: #f8f9fa; --gray: #6c757d; --border: #dee2e6;
# #         }
# #         [data-theme="dark"] {
# #             --primary: #5d7bff; --success: #0ab77a; --danger: #ff6b9d; --warning: #ffcc00;
# #             --dark: #f8f9fa; --light: #121212; --gray: #adb5bd; --border: #343a40;
# #         }
# #         body {font-family: 'Inter', sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; margin: 0;}
# #         .container {max-width: 1000px; margin: 2rem auto; padding: 2rem; background: rgba(255,255,255,0.95); border-radius: 20px; box-shadow: 0 20px 40px rgba(0,0,0,0.1); backdrop-filter: blur(10px);}
# #         [data-theme="dark"] .container {background: rgba(18,18,18,0.95); color: #e9ecef;}
# #         h1 {text-align: center; color: var(--primary); margin-bottom: 1rem; font-weight: 700;}
# #         .btn {display: inline-flex; align-items: center; gap: 8px; padding: 12px 20px; border: none; border-radius: 12px; font-weight: 600; cursor: pointer; transition: all 0.3s; text-decoration: none;}
# #         .btn-primary {background: var(--primary); color: white;}
# #         .btn-success {background: var(--success); color: white;}
# #         .btn-danger {background: var(--danger); color: white;}
# #         .btn:hover {transform: translateY(-2px); box-shadow: 0 8px 20px rgba(0,0,0,0.2);}
# #         .card {background: white; border-radius: 16px; padding: 1.5rem; margin: 1rem 0; box-shadow: 0 4px 15px rgba(0,0,0,0.05);}
# #         [data-theme="dark"] .card {background: #1e1e1e; box-shadow: 0 4px 15px rgba(0,0,0,0.3);}
# #         .leader-card {text-align: center; padding: 1.5rem; border: 3px solid var(--primary); border-radius: 16px;}
# #         .candidate-option {display: flex; align-items: center; gap: 12px; padding: 12px; border: 2px solid var(--border); border-radius: 12px; margin: 8px 0; transition: 0.3s; cursor: pointer;}
# #         .candidate-option:hover {border-color: var(--primary); background: #f0f4ff;}
# #         [data-theme="dark"] .candidate-option:hover {background: #2a2a2a;}
# #         .chart-img {border-radius: 16px; box-shadow: 0 8px 25px rgba(0,0,0,0.15); margin: 1.5rem 0; max-width: 100%;}
# #         .highlight {background: #fff3cd !important; border-left: 5px solid var(--warning) !important;}
# #         .theme-toggle {position: fixed; top: 20px; right: 20px; background: var(--primary); color: white; border: none; width: 50px; height: 50px; border-radius: 50%; font-size: 20px; cursor: pointer; box-shadow: 0 4px 15px rgba(0,0,0,0.2); z-index: 1000;}
# #         .evm-preview {display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 16px; padding: 1rem;}
# #         .evm-preview label {text-align: center; padding: 1rem; background: white; border-radius: 16px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);}
# #         [data-theme="dark"] .evm-preview label {background: #1e1e1e;}
# #     </style>
# # </head>
# # <body>
# # <button class="theme-toggle" onclick="toggleTheme()">Moon/Sun</button>
# # <div class="container">{{ content|safe }}</div>
# # <script>
# # function toggleTheme() {
# #     const html = document.documentElement;
# #     const isDark = html.getAttribute('data-theme') === 'dark';
# #     html.setAttribute('data-theme', isDark ? 'light' : 'dark');
# #     localStorage.setItem('theme', isDark ? 'light' : 'dark');
# # }
# # document.addEventListener('DOMContentLoaded', () => {
# #     const saved = localStorage.getItem('theme') || 'light';
# #     document.documentElement.setAttribute('data-theme', saved);
# # });
# # </script>
# # </body></html>
# # '''

# # # --------------------------------------------------------------
# # # PAGE TEMPLATES
# # # --------------------------------------------------------------
# # HTML_HOME = '''
# # <h1>EVM Voting System</h1>
# # <a href="/create_poll" class="btn btn-danger">Create Poll</a>

# # {% if top_leader %}
# # <div class="card leader-card">
# #     <h2>Current Leader</h2>
# #     {% if top_leader.image %}<img src="/static/uploads/{{top_leader.image}}" style="width:80px;height:80px;object-fit:cover;border-radius:50%;">{% endif %}
# #     <h3>{{top_leader.name}}</h3>
# #     <p><strong>{{top_leader.votes}} votes</strong> • Poll #{{top_leader.poll_id}}</p>
# # </div>
# # {% else %}
# # <div class="card"><h2>No Leader Yet</h2><p>Create a poll and start voting!</p></div>
# # {% endif %}

# # <h2>Active Polls</h2>
# # <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1rem;">
# # {% for p in polls %}
# # <div class="card" style="text-align:center;padding:1.5rem;">
# #     <h3>{{p[1]}}</h3>
# #     <a href="/voter_details/{{p[0]}}" class="btn btn-primary">Vote Now</a>
# # </div>
# # {% else %}
# # <p>No polls available. <a href="/create_poll">Create one!</a></p>
# # {% endfor %}
# # </div>
# # '''

# # HTML_VOTER_FORM = '''
# # <h1>Voter Verification</h1>
# # <p><strong>Poll:</strong> {{question}}</p>
# # <form method="POST" class="card">
# #     <label><strong>Voter ID</strong><br><input name="voter_id" required placeholder="VOTER001" style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;"></label>
# #     <label><strong>Name</strong><br><input name="name" required style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;"></label>
# #     <label><strong>Age</strong><br><input name="age" type="number" min="18" required style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;"></label>
# #     <label><strong>Address</strong><br><textarea name="address" style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;"></textarea></label>
# #     <button class="btn btn-success" style="width:100%;margin-top:1rem;">Verify & Proceed</button>
# # </form>
# # '''

# # HTML_POLL = '''
# # <h1>{{question}}</h1>
# # <p><strong>Voter:</strong> {{voter_id}} • <span style="color:{% if voted %}#06d6a0{% else %}#ffd166{% endif %}">{% if voted %}Voted{% else %}Ready to Vote{% endif %}</span></p>

# # <form method="POST" class="card">
# #     {% for oid, txt, img in options %}
# #     <label class="candidate-option" style="cursor:pointer;">
# #         {% if img %}<img src="/static/uploads/{{img}}" style="width:60px;height:60px;object-fit:cover;border-radius:50%;">{% endif %}
# #         <input type="radio" name="option_id" value="{{oid}}" {% if voted==oid %}checked disabled{% endif %}>
# #         <span style="font-weight:600;">{{txt}}</span>
# #     </label>
# #     {% endfor %}
# #     <button class="btn btn-success" style="width:100%;margin-top:1rem;" {% if voted %}disabled{% endif %}>Cast Vote</button>
# # </form>

# # <h2>Live Results</h2>
# # <div class="card">
# #     <ul style="list-style:none;padding:0;">
# #     {% for oid,txt,img,cnt in results %}
# #     <li style="padding:8px 0;display:flex;align-items:center;gap:12px;">
# #         {% if img %}<img src="/static/uploads/{{img}}" style="width:40px;height:40px;border-radius:50%;">{% endif %}
# #         <strong>{{txt}}:</strong> {{cnt}} vote{{'s' if cnt!=1 else ''}} {% if voted==oid %}<span style="color:#06d6a0;">(Your Vote)</span>{% endif %}
# #     </li>
# #     {% endfor %}
# #     </ul>
# # </div>

# # <div style="display:flex;gap:1rem;justify-content:center;margin-top:1.5rem;">
# #     <a href="/" class="btn btn-primary">Home</a>
# #     <a href="/results/{{poll_id}}" class="btn btn-success">View Charts</a>
# # </div>
# # '''

# # HTML_RESULTS = '''
# # <h1>Results: {{question}}</h1>
# # <p><strong>Voter:</strong> {{voter_id or 'Guest'}}</p>

# # {% if bar_chart and pie_chart %}
# # <div style="display:grid;grid-template-columns:1fr 1fr;gap:1rem;">
# #     <div class="card"><h2>Bar Chart</h2><img src="/{{bar_chart}}" class="chart-img"></div>
# #     <div class="card"><h2>Pie Chart</h2><img src="/{{pie_chart}}" class="chart-img"></div>
# # </div>
# # {% else %}
# # <div class="card"><p>No votes yet. Charts will appear after the first vote.</p></div>
# # {% endif %}

# # <h2>Final Ranking</h2>
# # <div class="card">
# #     <ol style="padding-left:1.5rem;">
# #     {% for oid,txt,img,cnt in ranked %}
# #     <li class="{% if user_voted==oid %}highlight{% endif %}" style="margin:12px 0;padding:12px;border-radius:12px;background:#f8f9fa;">
# #         <div style="display:flex;align-items:center;gap:12px;">
# #             {% if img %}<img src="/static/uploads/{{img}}" style="width:50px;height:50px;border-radius:50%;">{% endif %}
# #             <div style="flex:1;">
# #                 <strong>{{txt}}</strong><br>
# #                 <span style="color:#4361ee;">{{cnt}} vote{{'s' if cnt!=1 else ''}}</span>
# #                 {% if user_voted==oid %} • <span style="color:#06d6a0;font-weight:bold;">Your Vote (Rank {{loop.index}})</span>{% endif %}
# #             </div>
# #         </div>
# #     </li>
# #     {% endfor %}
# #     </ol>
# # </div>

# # <div style="text-align:center;margin-top:2rem;">
# #     <a href="/" class="btn btn-primary">Home</a>
# #     <a href="/poll/{{poll_id}}" class="btn btn-success">Back to Poll</a>
# # </div>
# # '''

# # HTML_CREATE = '''
# # <h1>Create New Poll</h1>
# # <form method="POST" enctype="multipart/form-data" class="card">
# #     <label><strong>Question</strong><br><input name="question" required placeholder="Who is the best leader?" style="width:100%;padding:12px;margin:8px 0;border:1px solid #ccc;border-radius:12px;"></label>
# #     <h3 style="margin-top:1.5rem;">Candidates</h3>
# #     <div id="candidates">
# #         <div class="candidate-row" style="display:flex;gap:12px;align-items:center;margin:12px 0;padding:12px;background:#f8f9fa;border-radius:12px;">
# #             <input name="candidate_name[]" placeholder="Name" required style="flex:1;padding:10px;border:1px solid #ccc;border-radius:8px;">
# #             <input type="file" name="candidate_image[]" accept="image/*" style="flex:1;">
# #             <button type="button" onclick="this.parentNode.remove()" class="btn btn-danger" style="padding:8px 12px;">Remove</button>
# #         </div>
# #     </div>
# #     <button type="button" onclick="addCandidate()" class="btn btn-primary" style="margin:1rem 0;">+ Add Candidate</button>
# #     <button class="btn btn-success" style="width:100%;padding:14px;margin-top:1rem;font-size:16px;">Preview EVM</button>
# # </form>
# # <script>
# # let count = 1;
# # function addCandidate() {
# #     count++;
# #     const div = document.createElement('div');
# #     div.className = 'candidate-row';
# #     div.style = 'display:flex;gap:12px;align-items:center;margin:12px 0;padding:12px;background:#f8f9fa;border-radius:12px;';
# #     div.innerHTML = `
# #         <input name="candidate_name[]" placeholder="Name ${count}" required style="flex:1;padding:10px;border:1px solid #ccc;border-radius:8px;">
# #         <input type="file" name="candidate_image[]" accept="image/*" style="flex:1;">
# #         <button type="button" onclick="this.parentNode.remove()" class="btn btn-danger" style="padding:8px 12px;">Remove</button>
# #     `;
# #     document.getElementById('candidates').appendChild(div);
# # }
# # </script>
# # <a href="/" class="btn btn-primary" style="display:block;text-align:center;margin-top:1rem;">Back to Home</a>
# # '''

# # HTML_PREVIEW = '''
# # <h1>EVM Preview</h1>
# # <p><strong>{{temp_data.question}}</strong></p>
# # <p style="text-align:center;color:#666;">Image on top • Name below (Real EVM Style)</p>
# # <form method="POST" action="/confirm_poll/{{temp_id}}" class="card">
# #     <div class="evm-preview">
# #         {% for c in temp_data.candidates %}
# #         <label style="cursor:default;">
# #             <img src="/static/uploads/{{c.image}}" style="width:80px;height:80px;object-fit:cover;border-radius:50%;">
# #             <div style="margin-top:8px;font-weight:600;">{{c.name}}</div>
# #         </label>
# #         {% endfor %}
# #     </div>
# #     <button class="btn btn-success" style="width:100%;margin-top:1.5rem;padding:14px;font-size:16px;">Confirm & Create Poll</button>
# # </form>
# # <a href="/create_poll" class="btn btn-primary" style="display:block;text-align:center;margin-top:1rem;">Edit</a>
# # '''

# # # --------------------------------------------------------------
# # # ROUTES
# # # --------------------------------------------------------------
# # @app.route('/')
# # def home():
# #     db = get_db()
# #     if not db: return render_template_string(HTML_BASE.replace('{{ content|safe }}', '<h1>DB Error</h1>'))
# #     cur = db.cursor()
# #     cur.execute('SELECT id, question FROM polls ORDER BY created_at DESC')
# #     polls = cur.fetchall()

# #     top_leader = None
# #     if polls:
# #         lid = polls[0][0]
# #         cur.execute('SELECT o.option_text, o.image_path, COUNT(v.id) FROM options o LEFT JOIN votes v ON o.id=v.option_id WHERE o.poll_id=%s GROUP BY o.id ORDER BY COUNT(v.id) DESC LIMIT 1', (lid,))
# #         row = cur.fetchone()
# #         if row and row[2]: top_leader = {'name':row[0], 'image':row[1], 'votes':row[2], 'poll_id':lid}
# #     cur.close(); db.close()
# #     return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_HOME), polls=polls, top_leader=top_leader)

# # @app.route('/voter_details/<int:poll_id>', methods=['GET','POST'])
# # def voter_details(poll_id):
# #     db = get_db(); cur = db.cursor()
# #     if request.method == 'POST':
# #         vid = request.form['voter_id']
# #         cur.execute('SELECT id FROM voters WHERE voter_id=%s', (vid,))
# #         if not cur.fetchone():
# #             cur.execute('INSERT INTO voters(voter_id,name,age,address) VALUES(%s,%s,%s,%s)',
# #                         (vid, request.form['name'], request.form['age'], request.form['address']))
# #             db.commit()
# #         session['voter_id'] = vid
# #         cur.close(); db.close()
# #         return redirect(url_for('poll', poll_id=poll_id))

# #     cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
# #     row = cur.fetchone()
# #     question = row[0] if row else "Unknown"
# #     cur.close(); db.close()
# #     return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_VOTER_FORM), question=question, poll_id=poll_id)

# # @app.route('/poll/<int:poll_id>', methods=['GET','POST'])
# # def poll(poll_id):
# #     db = get_db(); cur = db.cursor()
# #     cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
# #     row = cur.fetchone()
# #     if not row: cur.close(); db.close(); return render_template_string(HTML_BASE.replace('{{ content|safe }}', '<h1>Poll Not Found</h1>'))
# #     question = row[0]

# #     voter = session.get('voter_id')
# #     if not voter: cur.close(); db.close(); return redirect(url_for('voter_details', poll_id=poll_id))

# #     if request.method == 'POST':
# #         oid = request.form['option_id']
# #         cur.execute('SELECT id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id, voter))
# #         if cur.fetchone():
# #             cur.close(); db.close()
# #             return render_template_string(HTML_BASE.replace('{{ content|safe }}', '<h1>Already Voted!</h1><p>You already voted.</p><a href="/" class="btn btn-primary">Home</a>'))
# #         cur.execute('INSERT INTO votes(poll_id,option_id,voter_id) VALUES(%s,%s,%s)', (poll_id, oid, voter))
# #         db.commit()
# #         cur.close(); db.close()
# #         return redirect(url_for('results', poll_id=poll_id))

# #     cur.execute('SELECT id, option_text, image_path FROM options WHERE poll_id=%s', (poll_id,))
# #     opts = cur.fetchall()
# #     results = []; voted = None
# #     for oid,txt,img in opts:
# #         cur.execute('SELECT COUNT(*) FROM votes WHERE option_id=%s', (oid,))
# #         cnt = cur.fetchone()[0]
# #         results.append((oid,txt,img,cnt))
# #         if voter:
# #             cur.execute('SELECT option_id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id,voter))
# #             v = cur.fetchone()
# #             if v and v[0]==oid: voted=oid
# #     cur.close(); db.close()
# #     return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_POLL),
# #                                   question=question, options=opts, results=results, voted=voted, voter_id=voter, poll_id=poll_id)

# # @app.route('/results/<int:poll_id>')
# # def results(poll_id):
# #     db = get_db(); cur = db.cursor()
# #     cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
# #     row = cur.fetchone()
# #     if not row: cur.close(); db.close(); return render_template_string(HTML_BASE.replace('{{ content|safe }}', '<h1>Not Found</h1>'))
# #     question = row[0]

# #     cur.execute('SELECT o.id, o.option_text, o.image_path, COUNT(v.id) FROM options o LEFT JOIN votes v ON o.id=v.option_id WHERE o.poll_id=%s GROUP BY o.id ORDER BY COUNT(v.id) DESC', (poll_id,))
# #     ranked = cur.fetchall()

# #     labels = [r[1] for r in ranked]
# #     votes = [r[3] for r in ranked]
# #     bar, pie = make_charts(poll_id, labels, votes)

# #     voter = session.get('voter_id')
# #     user_voted = None
# #     if voter:
# #         cur.execute('SELECT option_id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id, voter))
# #         v = cur.fetchone()
# #         user_voted = v[0] if v else None
# #     cur.close(); db.close()
# #     return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_RESULTS),
# #                                   question=question, ranked=ranked, user_voted=user_voted, voter_id=voter, poll_id=poll_id,
# #                                   bar_chart=bar, pie_chart=pie)

# # @app.route('/create_poll', methods=['GET','POST'])
# # def create_poll():
# #     if request.method == 'POST':
# #         q = request.form['question']
# #         tid = str(uuid.uuid4())
# #         session['temp_poll'] = {'temp_id': tid, 'question': q, 'candidates': []}
# #         names = request.form.getlist('candidate_name[]')
# #         files = request.files.getlist('candidate_image[]')
# #         for i, (n, f) in enumerate(zip(names, files)):
# #             if n and f and allowed_file(f.filename):
# #                 fn = secure_filename(f.filename)
# #                 uniq = f'temp_{tid}_{i}_{fn}'
# #                 f.save(os.path.join(app.config['UPLOAD_FOLDER'], uniq))
# #                 session['temp_poll']['candidates'].append({'name': n, 'image': uniq})
# #         return redirect(url_for('preview_poll', temp_id=tid))
# #     return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_CREATE))

# # @app.route('/preview/<temp_id>')
# # def preview_poll(temp_id):
# #     if 'temp_poll' not in session or session['temp_poll']['temp_id'] != temp_id:
# #         return redirect(url_for('create_poll'))
# #     return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_PREVIEW), temp_data=session['temp_poll'], temp_id=temp_id)

# # @app.route('/confirm_poll/<temp_id>', methods=['POST'])
# # def confirm_poll(temp_id):
# #     if 'temp_poll' not in session or session['temp_poll']['temp_id'] != temp_id:
# #         return redirect(url_for('create_poll'))
# #     data = session['temp_poll']
# #     db = get_db(); cur = db.cursor()
# #     cur.execute('INSERT INTO polls(question) VALUES(%s)', (data['question'],))
# #     poll_id = cur.lastrowid
# #     for c in data['candidates']:
# #         old = os.path.join(app.config['UPLOAD_FOLDER'], c['image'])
# #         if os.path.exists(old):
# #             new_name = c['image'].split('_', 3)[-1]
# #             os.rename(old, os.path.join(app.config['UPLOAD_FOLDER'], new_name))
# #             c['image'] = new_name
# #         cur.execute('INSERT INTO options(poll_id,option_text,image_path) VALUES(%s,%s,%s)', (poll_id, c['name'], c['image']))
# #     db.commit(); cur.close(); db.close()
# #     session.pop('temp_poll', None)
# #     return redirect(url_for('home'))

# # # --------------------------------------------------------------
# # # Run
# # # --------------------------------------------------------------
# # if __name__ == '__main__':
# #     app.run(debug=True, port=5000)

# # app.py
# from flask import (
#     Flask, request, session, render_template_string,
#     redirect, url_for, send_from_directory
# )
# import mysql.connector
# from mysql.connector import Error
# import os
# from werkzeug.utils import secure_filename
# import uuid
# import matplotlib.pyplot as plt
# import numpy as np

# app = Flask(__name__)
# app.secret_key = 'evm_voting_2025_secret_key_change_in_prod'

# # Folders
# UPLOAD_FOLDER = 'static/uploads'
# CHART_FOLDER = 'static/charts'
# ALLOWED_EXT = {'png', 'jpg', 'jpeg'}

# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# app.config['CHART_FOLDER'] = CHART_FOLDER

# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# os.makedirs(CHART_FOLDER, exist_ok=True)

# # MySQL
# def get_db():
#     try:
#         return mysql.connector.connect(
#             host='localhost',
#             user='root',
#             password='1234',
#             database='voting_db'
#         )
#     except Error as e:
#         print('DB Error:', e)
#         return None

# def allowed_file(fname):
#     return '.' in fname and fname.rsplit('.', 1)[1].lower() in ALLOWED_EXT

# # --------------------------------------------------------------
# # CHART GENERATOR
# # --------------------------------------------------------------
# def make_charts(poll_id, labels, votes):
#     if not votes or sum(votes) == 0:
#         return None, None

#     # Clean old charts
#     for f in os.listdir(CHART_FOLDER):
#         if f.startswith(f'poll_{poll_id}_'):
#             os.remove(os.path.join(CHART_FOLDER, f))

#     n = len(labels)
#     colors = plt.cm.viridis(np.linspace(0.3, 0.9, n))

#     # BAR CHART
#     plt.figure(figsize=(11, 6))
#     bars = plt.bar(labels, votes, color=colors, edgecolor='black', linewidth=1.2, alpha=0.9)
#     plt.title('Candidate Vote Count', fontsize=18, fontweight='bold', pad=20)
#     plt.ylabel('Votes', fontsize=14)
#     plt.xlabel('Candidates', fontsize=14)
#     plt.xticks(rotation=45, ha='right', fontsize=11)
#     plt.grid(axis='y', alpha=0.3, linestyle='--')
#     for bar in bars:
#         h = bar.get_height()
#         plt.text(bar.get_x() + bar.get_width()/2, h + max(votes)*0.01,
#                  f'{int(h)}', ha='center', va='bottom', fontweight='bold', fontsize=11)
#     plt.tight_layout()
#     bar_path = os.path.join(CHART_FOLDER, f'poll_{poll_id}_bar.png')
#     plt.savefig(bar_path, dpi=150, bbox_inches='tight', facecolor='#f8f9fa')
#     plt.close()

#     # PIE CHART
#     plt.figure(figsize=(9, 9))
#     wedges, texts, autotexts = plt.pie(
#         votes, labels=labels, autopct=lambda pct: f'{pct:.1f}%\n({int(pct/100*sum(votes))})',
#         startangle=90, colors=colors, textprops={'fontsize': 11, 'fontweight': 'bold'},
#         wedgeprops={'edgecolor': 'white', 'linewidth': 2}
#     )
#     plt.title('Vote Distribution %', fontsize=18, fontweight='bold', pad=20)
#     centre_circle = plt.Circle((0,0), 0.70, fc='white')
#     fig = plt.gcf()
#     fig.gca().add_artist(centre_circle)
#     plt.tight_layout()
#     pie_path = os.path.join(CHART_FOLDER, f'poll_{poll_id}_pie.png')
#     plt.savefig(pie_path, dpi=150, bbox_inches='tight', facecolor='#f8f9fa')
#     plt.close()

#     return f'charts/poll_{poll_id}_bar.png', f'charts/poll_{poll_id}_pie.png'

# @app.route('/charts/<path:filename>')
# def serve_chart(filename):
#     return send_from_directory(CHART_FOLDER, filename)

# # --------------------------------------------------------------
# # BASE HTML WITH DARK MODE
# # --------------------------------------------------------------
# HTML_BASE = '''
# <!DOCTYPE html>
# <html lang="en" data-theme="light">
# <head>
#     <meta charset="UTF-8">
#     <meta name="viewport" content="width=device-width, initial-scale=1.0">
#     <title>EVM Voting System</title>
#     <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
#     <style>
#         :root {
#             --primary: #4361ee; --success: #06d6a0; --danger: #ef476f; --warning: #ffd166;
#             --dark: #121212; --light: #f8f9fa; --gray: #6c757d; --border: #dee2e6;
#         }
#         [data-theme="dark"] {
#             --primary: #5d7bff; --success: #0ab77a; --danger: #ff6b9d; --warning: #ffcc00;
#             --dark: #f8f9fa; --light: #121212; --gray: #adb5bd; --border: #343a40;
#         }
#         body {font-family: 'Inter', sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; margin: 0;}
#         .container {max-width: 1000px; margin: 2rem auto; padding: 2rem; background: rgba(255,255,255,0.95); border-radius: 20px; box-shadow: 0 20px 40px rgba(0,0,0,0.1); backdrop-filter: blur(10px);}
#         [data-theme="dark"] .container {background: rgba(18,18,18,0.95); color: #e9ecef;}
#         h1 {text-align: center; color: var(--primary); margin-bottom: 1rem; font-weight: 700;}
#         .btn {display: inline-flex; align-items: center; gap: 8px; padding: 12px 20px; border: none; border-radius: 12px; font-weight: 600; cursor: pointer; transition: all 0.3s; text-decoration: none;}
#         .btn-primary {background: var(--primary); color: white;}
#         .btn-success {background: var(--success); color: white;}
#         .btn-danger {background: var(--danger); color: white;}
#         .btn:hover {transform: translateY(-2px); box-shadow: 0 8px 20px rgba(0,0,0,0.2);}
#         .card {background: white; border-radius: 16px; padding: 1.5rem; margin: 1rem 0; box-shadow: 0 4px 15px rgba(0,0,0,0.05);}
#         [data-theme="dark"] .card {background: #1e1e1e; box-shadow: 0 4px 15px rgba(0,0,0,0.3);}
#         .leader-card {text-align: center; padding: 1.5rem; border: 3px solid var(--primary); border-radius: 16px;}
#         .candidate-option {display: flex; align-items: center; gap: 12px; padding: 12px; border: 2px solid var(--border); border-radius: 12px; margin: 8px 0; transition: 0.3s; cursor: pointer;}
#         .candidate-option:hover {border-color: var(--primary); background: #f0f4ff;}
#         [data-theme="dark"] .candidate-option:hover {background: #2a2a2a;}
#         .chart-img {border-radius: 16px; box-shadow: 0 8px 25px rgba(0,0,0,0.15); margin: 1.5rem 0; max-width: 100%;}
#         .highlight {background: #fff3cd !important; border-left: 5px solid var(--warning) !important;}
#         .theme-toggle {position: fixed; top: 20px; right: 20px; background: var(--primary); color: white; border: none; width: 50px; height: 50px; border-radius: 50%; font-size: 20px; cursor: pointer; box-shadow: 0 4px 15px rgba(0,0,0,0.2); z-index: 1000;}
#         .evm-preview {display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 16px; padding: 1rem;}
#         .evm-preview label {text-align: center; padding: 1rem; background: white; border-radius: 16px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);}
#         [data-theme="dark"] .evm-preview label {background: #1e1e1e;}
#     </style>
# </head>
# <body>
# <button class="theme-toggle" onclick="toggleTheme()">Moon/Sun</button>
# <div class="container">{{ content|safe }}</div>
# <script>
# function toggleTheme() {
#     const html = document.documentElement;
#     const isDark = html.getAttribute('data-theme') === 'dark';
#     html.setAttribute('data-theme', isDark ? 'light' : 'dark');
#     localStorage.setItem('theme', isDark ? 'light' : 'dark');
# }
# document.addEventListener('DOMContentLoaded', () => {
#     const saved = localStorage.getItem('theme') || 'light';
#     document.documentElement.setAttribute('data-theme', saved);
# });
# </script>
# </body></html>
# '''

# # --------------------------------------------------------------
# # PAGE TEMPLATES
# # --------------------------------------------------------------
# HTML_HOME = '''
# <h1>EVM Voting System</h1>
# <a href="/create_poll" class="btn btn-danger">Create Poll</a>

# {% if top_leader %}
# <div class="card leader-card">
#     <h2>Current Leader</h2>
#     {% if top_leader.image %}<img src="/static/uploads/{{top_leader.image}}" style="width:80px;height:80px;object-fit:cover;border-radius:50%;">{% endif %}
#     <h3>{{top_leader.name}}</h3>
#     <p><strong>{{top_leader.votes}} votes</strong> • Poll #{{top_leader.poll_id}}</p>
# </div>
# {% else %}
# <div class="card"><h2>No Leader Yet</h2><p>Create a poll and start voting!</p></div>
# {% endif %}

# <h2>Active Polls</h2>
# <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1rem;">
# {% for p in polls %}
# <div class="card" style="text-align:center;padding:1.5rem;">
#     <h3>{{p[1]}}</h3>
#     <a href="/voter_details/{{p[0]}}" class="btn btn-primary">Vote Now</a>
# </div>
# {% else %}
# <p>No polls available. <a href="/create_poll">Create one!</a></p>
# {% endfor %}
# </div>
# '''

# HTML_VOTER_FORM = '''
# <h1>Voter Verification</h1>
# <p><strong>Poll:</strong> {{question}}</p>
# <form method="POST" class="card">
#     <label><strong>Voter ID</strong><br><input name="voter_id" required placeholder="VOTER001" style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;"></label>
#     <label><strong>Name</strong><br><input name="name" required style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;"></label>
#     <label><strong>Age</strong><br><input name="age" type="number" min="18" required style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;"></label>
#     <label><strong>Address</strong><br><textarea name="address" style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;"></textarea></label>
#     <button class="btn btn-success" style="width:100%;margin-top:1rem;">Verify & Proceed</button>
# </form>
# '''

# HTML_POLL = '''
# <h1>{{question}}</h1>
# <p><strong>Voter:</strong> {{voter_id}} • <span style="color:{% if voted %}#06d6a0{% else %}#ffd166{% endif %}">{% if voted %}Voted{% else %}Ready to Vote{% endif %}</span></p>

# <form method="POST" class="card">
#     {% for oid, txt, img in options %}
#     <label class="candidate-option" style="cursor:pointer;">
#         {% if img %}<img src="/static/uploads/{{img}}" style="width:60px;height:60px;object-fit:cover;border-radius:50%;">{% endif %}
#         <input type="radio" name="option_id" value="{{oid}}" {% if voted==oid %}checked disabled{% endif %}>
#         <span style="font-weight:600;">{{txt}}</span>
#     </label>
#     {% endfor %}
#     <button class="btn btn-success" style="width:100%;margin-top:1rem;" {% if voted %}disabled{% endif %}>Cast Vote</button>
# </form>

# <h2>Live Results</h2>
# <div class="card">
#     <ul style="list-style:none;padding:0;">
#     {% for oid,txt,img,cnt in results %}
#     <li style="padding:8px 0;display:flex;align-items:center;gap:12px;">
#         {% if img %}<img src="/static/uploads/{{img}}" style="width:40px;height:40px;border-radius:50%;">{% endif %}
#         <strong>{{txt}}:</strong> {{cnt}} vote{{'s' if cnt!=1 else ''}} {% if voted==oid %}<span style="color:#06d6a0;">(Your Vote)</span>{% endif %}
#     </li>
#     {% endfor %}
#     </ul>
# </div>

# <div style="display:flex;gap:1rem;justify-content:center;margin-top:1.5rem;">
#     <a href="/" class="btn btn-primary">Home</a>
#     <a href="/results/{{poll_id}}" class="btn btn-success">View Charts</a>
# </div>
# '''

# HTML_RESULTS = '''
# <h1>Results: {{question}}</h1>
# <p><strong>Voter:</strong> {{voter_id or 'Guest'}}</p>

# {% if bar_chart and pie_chart %}
# <div style="display:grid;grid-template-columns:1fr 1fr;gap:1rem;">
#     <div class="card"><h2>Bar Chart</h2><img src="/{{bar_chart}}" class="chart-img"></div>
#     <div class="card"><h2>Pie Chart</h2><img src="/{{pie_chart}}" class="chart-img"></div>
# </div>
# {% else %}
# <div class="card"><p>No votes yet. Charts will appear after the first vote.</p></div>
# {% endif %}

# <h2>Final Ranking</h2>
# <div class="card">
#     <ol style="padding-left:1.5rem;">
#     {% for oid,txt,img,cnt in ranked %}
#     <li class="{% if user_voted==oid %}highlight{% endif %}" style="margin:12px 0;padding:12px;border-radius:12px;background:#f8f9fa;">
#         <div style="display:flex;align-items:center;gap:12px;">
#             {% if img %}<img src="/static/uploads/{{img}}" style="width:50px;height:50px;border-radius:50%;">{% endif %}
#             <div style="flex:1;">
#                 <strong>{{txt}}</strong><br>
#                 <span style="color:#4361ee;">{{cnt}} vote{{'s' if cnt!=1 else ''}}</span>
#                 {% if user_voted==oid %} • <span style="color:#06d6a0;font-weight:bold;">Your Vote (Rank {{loop.index}})</span>{% endif %}
#             </div>
#         </div>
#     </li>
#     {% endfor %}
#     </ol>
# </div>

# <div style="text-align:center;margin-top:2rem;">
#     <a href="/" class="btn btn-primary">Home</a>
#     <a href="/poll/{{poll_id}}" class="btn btn-success">Back to Poll</a>
# </div>
# '''

# HTML_CREATE = '''
# <h1>Create New Poll</h1>
# <form method="POST" enctype="multipart/form-data" class="card">
#     <label><strong>Question</strong><br><input name="question" required placeholder="Who is the best leader?" style="width:100%;padding:12px;margin:8px 0;border:1px solid #ccc;border-radius:12px;"></label>
#     <h3 style="margin-top:1.5rem;">Candidates</h3>
#     <div id="candidates">
#         <div class="candidate-row" style="display:flex;gap:12px;align-items:center;margin:12px 0;padding:12px;background:#f8f9fa;border-radius:12px;">
#             <input name="candidate_name[]" placeholder="Name" required style="flex:1;padding:10px;border:1px solid #ccc;border-radius:8px;">
#             <input type="file" name="candidate_image[]" accept="image/*" style="flex:1;">
#             <button type="button" onclick="this.parentNode.remove()" class="btn btn-danger" style="padding:8px 12px;">Remove</button>
#         </div>
#     </div>
#     <button type="button" onclick="addCandidate()" class="btn btn-primary" style="margin:1rem 0;">+ Add Candidate</button>
#     <button class="btn btn-success" style="width:100%;padding:14px;margin-top:1rem;font-size:16px;">Preview EVM</button>
# </form>
# <script>
# let count = 1;
# function addCandidate() {
#     count++;
#     const div = document.createElement('div');
#     div.className = 'candidate-row';
#     div.style = 'display:flex;gap:12px;align-items:center;margin:12px 0;padding:12px;background:#f8f9fa;border-radius:12px;';
#     div.innerHTML = `
#         <input name="candidate_name[]" placeholder="Name ${count}" required style="flex:1;padding:10px;border:1px solid #ccc;border-radius:8px;">
#         <input type="file" name="candidate_image[]" accept="image/*" style="flex:1;">
#         <button type="button" onclick="this.parentNode.remove()" class="btn btn-danger" style="padding:8px 12px;">Remove</button>
#     `;
#     document.getElementById('candidates').appendChild(div);
# }
# </script>
# <a href="/" class="btn btn-primary" style="display:block;text-align:center;margin-top:1rem;">Back to Home</a>
# '''

# HTML_PREVIEW = '''
# <h1>EVM Preview</h1>
# <p><strong>{{temp_data.question}}</strong></p>
# <p style="text-align:center;color:#666;">Image on top • Name below (Real EVM Style)</p>
# <form method="POST" action="/confirm_poll/{{temp_id}}" class="card">
#     <div class="evm-preview">
#         {% for c in temp_data.candidates %}
#         <label style="cursor:default;">
#             <img src="/static/uploads/{{c.image}}" style="width:80px;height:80px;object-fit:cover;border-radius:50%;">
#             <div style="margin-top:8px;font-weight:600;">{{c.name}}</div>
#         </label>
#         {% endfor %}
#     </div>
#     <button class="btn btn-success" style="width:100%;margin-top:1.5rem;padding:14px;font-size:16px;">Confirm & Create Poll</button>
# </form>
# <a href="/create_poll" class="btn btn-primary" style="display:block;text-align:center;margin-top:1rem;">Edit</a>
# '''

# # --------------------------------------------------------------
# # ROUTES
# # --------------------------------------------------------------
# @app.route('/')
# def home():
#     db = get_db()
#     if not db: return render_template_string(HTML_BASE.replace('{{ content|safe }}', '<h1>DB Error</h1>'))
#     cur = db.cursor()
#     cur.execute('SELECT id, question FROM polls ORDER BY created_at DESC')
#     polls = cur.fetchall()

#     top_leader = None
#     if polls:
#         lid = polls[0][0]
#         cur.execute('SELECT o.option_text, o.image_path, COUNT(v.id) FROM options o LEFT JOIN votes v ON o.id=v.option_id WHERE o.poll_id=%s GROUP BY o.id ORDER BY COUNT(v.id) DESC LIMIT 1', (lid,))
#         row = cur.fetchone()
#         if row and row[2]: top_leader = {'name':row[0], 'image':row[1], 'votes':row[2], 'poll_id':lid}
#     cur.close(); db.close()
#     return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_HOME), polls=polls, top_leader=top_leader)

# @app.route('/voter_details/<int:poll_id>', methods=['GET','POST'])
# def voter_details(poll_id):
#     db = get_db(); cur = db.cursor()
#     if request.method == 'POST':
#         vid = request.form['voter_id']
#         cur.execute('SELECT id FROM voters WHERE voter_id=%s', (vid,))
#         if not cur.fetchone():
#             cur.execute('INSERT INTO voters(voter_id,name,age,address) VALUES(%s,%s,%s,%s)',
#                         (vid, request.form['name'], request.form['age'], request.form['address']))
#             db.commit()
#         session['voter_id'] = vid
#         cur.close(); db.close()
#         return redirect(url_for('poll', poll_id=poll_id))

#     cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
#     row = cur.fetchone()
#     question = row[0] if row else "Unknown"
#     cur.close(); db.close()
#     return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_VOTER_FORM), question=question, poll_id=poll_id)

# @app.route('/poll/<int:poll_id>', methods=['GET','POST'])
# def poll(poll_id):
#     db = get_db(); cur = db.cursor()
#     cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
#     row = cur.fetchone()
#     if not row: cur.close(); db.close(); return render_template_string(HTML_BASE.replace('{{ content|safe }}', '<h1>Poll Not Found</h1>'))
#     question = row[0]

#     voter = session.get('voter_id')
#     if not voter: cur.close(); db.close(); return redirect(url_for('voter_details', poll_id=poll_id))

#     if request.method == 'POST':
#         oid = request.form['option_id']
#         cur.execute('SELECT id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id, voter))
#         if cur.fetchone():
#             cur.close(); db.close()
#             return render_template_string(HTML_BASE.replace('{{ content|safe }}', '<h1>Already Voted!</h1><p>You already voted.</p><a href="/" class="btn btn-primary">Home</a>'))
#         cur.execute('INSERT INTO votes(poll_id,option_id,voter_id) VALUES(%s,%s,%s)', (poll_id, oid, voter))
#         db.commit()
#         cur.close(); db.close()
#         return redirect(url_for('results', poll_id=poll_id))

#     cur.execute('SELECT id, option_text, image_path FROM options WHERE poll_id=%s', (poll_id,))
#     opts = cur.fetchall()
#     results = []; voted = None
#     for oid,txt,img in opts:
#         cur.execute('SELECT COUNT(*) FROM votes WHERE option_id=%s', (oid,))
#         cnt = cur.fetchone()[0]
#         results.append((oid,txt,img,cnt))
#         if voter:
#             cur.execute('SELECT option_id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id,voter))
#             v = cur.fetchone()
#             if v and v[0]==oid: voted=oid
#     cur.close(); db.close()
#     return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_POLL),
#                                   question=question, options=opts, results=results, voted=voted, voter_id=voter, poll_id=poll_id)

# @app.route('/results/<int:poll_id>')
# def results(poll_id):
#     db = get_db(); cur = db.cursor()
#     cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
#     row = cur.fetchone()
#     if not row: cur.close(); db.close(); return render_template_string(HTML_BASE.replace('{{ content|safe }}', '<h1>Not Found</h1>'))
#     question = row[0]

#     cur.execute('SELECT o.id, o.option_text, o.image_path, COUNT(v.id) FROM options o LEFT JOIN votes v ON o.id=v.option_id WHERE o.poll_id=%s GROUP BY o.id ORDER BY COUNT(v.id) DESC', (poll_id,))
#     ranked = cur.fetchall()

#     labels = [r[1] for r in ranked]
#     votes = [r[3] for r in ranked]
#     bar, pie = make_charts(poll_id, labels, votes)

#     voter = session.get('voter_id')
#     user_voted = None
#     if voter:
#         cur.execute('SELECT option_id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id, voter))
#         v = cur.fetchone()
#         user_voted = v[0] if v else None
#     cur.close(); db.close()
#     return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_RESULTS),
#                                   question=question, ranked=ranked, user_voted=user_voted, voter_id=voter, poll_id=poll_id,
#                                   bar_chart=bar, pie_chart=pie)

# @app.route('/create_poll', methods=['GET','POST'])
# def create_poll():
#     if request.method == 'POST':
#         # Clean old temp files
#         upload_dir = app.config['UPLOAD_FOLDER']
#         for f in os.listdir(upload_dir):
#             if f.startswith('temp_'):
#                 try: os.remove(os.path.join(upload_dir, f))
#                 except: pass

#         q = request.form['question']
#         tid = str(uuid.uuid4())
#         session['temp_poll'] = {'temp_id': tid, 'question': q, 'candidates': []}
#         names = request.form.getlist('candidate_name[]')
#         files = request.files.getlist('candidate_image[]')
#         for i, (n, f) in enumerate(zip(names, files)):
#             if n and f and allowed_file(f.filename):
#                 fn = secure_filename(f.filename)
#                 uniq = f'temp_{tid}_{i}_{fn}'
#                 f.save(os.path.join(app.config['UPLOAD_FOLDER'], uniq))
#                 session['temp_poll']['candidates'].append({'name': n, 'image': uniq})
#         return redirect(url_for('preview_poll', temp_id=tid))
#     return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_CREATE))

# @app.route('/preview/<temp_id>')
# def preview_poll(temp_id):
#     if 'temp_poll' not in session or session['temp_poll']['temp_id'] != temp_id:
#         return redirect(url_for('create_poll'))
#     return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_PREVIEW), temp_data=session['temp_poll'], temp_id=temp_id)

# @app.route('/confirm_poll/<temp_id>', methods=['POST'])
# def confirm_poll(temp_id):
#     if 'temp_poll' not in session or session['temp_poll']['temp_id'] != temp_id:
#         return redirect(url_for('create_poll'))

#     data = session['temp_poll']
#     db = get_db()
#     if not db: return "DB Error", 500
#     cur = db.cursor()

#     try:
#         cur.execute('INSERT INTO polls(question) VALUES(%s)', (data['question'],))
#         poll_id = cur.lastrowid

#         for c in data['candidates']:
#             old_path = os.path.join(app.config['UPLOAD_FOLDER'], c['image'])
#             if os.path.exists(old_path):
#                 _, ext = os.path.splitext(c['image'])
#                 final_name = f"{poll_id}_{uuid.uuid4().hex}{ext.lower()}"
#                 new_path = os.path.join(app.config['UPLOAD_FOLDER'], final_name)
#                 os.replace(old_path, new_path)
#                 c['image'] = final_name
#             else:
#                 c['image'] = None

#             cur.execute('INSERT INTO options(poll_id,option_text,image_path) VALUES(%s,%s,%s)',
#                         (poll_id, c['name'], c['image']))

#         db.commit()
#     except Exception as e:
#         db.rollback()
#         print("Error:", e)
#         return "Failed to create poll.", 500
#     finally:
#         cur.close()
#         db.close()

#     session.pop('temp_poll', None)
#     return redirect(url_for('home'))

# # --------------------------------------------------------------
# # Run
# # --------------------------------------------------------------
# if __name__ == '__main__':
#     app.run(debug=True, port=5000)

# app.py
from flask import (
    Flask, request, session, render_template_string,
    redirect, url_for, send_from_directory, flash, get_flashed_messages
)
import mysql.connector
from mysql.connector import Error
import os
from werkzeug.utils import secure_filename
import uuid
import matplotlib.pyplot as plt
import numpy as np

app = Flask(__name__)
app.secret_key = 'evm_voting_2025_secret_key_change_in_prod'

# ------------------- CONFIG -------------------
UPLOAD_FOLDER = 'static/uploads'
CHART_FOLDER = 'static/charts'
ALLOWED_EXT = {'png', 'jpg', 'jpeg'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['CHART_FOLDER'] = CHART_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(CHART_FOLDER, exist_ok=True)

# ------------------- ADMIN CREDENTIALS (DEMO) -------------------
ADMIN_USER = 'admin'
ADMIN_PASS = 'evm2025@admin'  # CHANGE IN PRODUCTION!
# ------------------- DB -------------------
def get_db():
    try:
        return mysql.connector.connect(
            host='localhost',
            user='root',
            password='1234',
            database='voting_db'
        )
    except Error as e:
        print('DB Error:', e)
        return None

def allowed_file(fname):
    return '.' in fname and fname.rsplit('.', 1)[1].lower() in ALLOWED_EXT

# --------------------------------------------------------------
# CHART GENERATOR
# --------------------------------------------------------------
def make_charts(poll_id, labels, votes):
    if not votes or sum(votes) == 0:
        return None, None

    for f in os.listdir(CHART_FOLDER):
        if f.startswith(f'poll_{poll_id}_'):
            os.remove(os.path.join(CHART_FOLDER, f))

    n = len(labels)
    colors = plt.cm.viridis(np.linspace(0.3, 0.9, n))

    # BAR CHART
    plt.figure(figsize=(11, 6))
    bars = plt.bar(labels, votes, color=colors, edgecolor='black', linewidth=1.2, alpha=0.9)
    plt.title('Candidate Vote Count', fontsize=18, fontweight='bold', pad=20)
    plt.ylabel('Votes', fontsize=14)
    plt.xlabel('Candidates', fontsize=14)
    plt.xticks(rotation=45, ha='right', fontsize=11)
    plt.grid(axis='y', alpha=0.3, linestyle='--')
    for bar in bars:
        h = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, h + max(votes)*0.01,
                 f'{int(h)}', ha='center', va='bottom', fontweight='bold', fontsize=11)
    plt.tight_layout()
    bar_path = os.path.join(CHART_FOLDER, f'poll_{poll_id}_bar.png')
    plt.savefig(bar_path, dpi=150, bbox_inches='tight', facecolor='#f8f9fa')
    plt.close()

    # PIE CHART
    plt.figure(figsize=(9, 9))
    plt.pie(
        votes, labels=labels, autopct=lambda pct: f'{pct:.1f}%\n({int(pct/100*sum(votes))})',
        startangle=90, colors=colors, textprops={'fontsize': 11, 'fontweight': 'bold'},
        wedgeprops={'edgecolor': 'white', 'linewidth': 2}
    )
    plt.title('Vote Distribution %', fontsize=18, fontweight='bold', pad=20)
    centre_circle = plt.Circle((0,0), 0.70, fc='white')
    fig = plt.gcf()
    fig.gca().add_artist(centre_circle)
    plt.tight_layout()
    pie_path = os.path.join(CHART_FOLDER, f'poll_{poll_id}_pie.png')
    plt.savefig(pie_path, dpi=150, bbox_inches='tight', facecolor='#f8f9fa')
    plt.close()

    return f'charts/poll_{poll_id}_bar.png', f'charts/poll_{poll_id}_pie.png'

@app.route('/charts/<path:filename>')
def serve_chart(filename):
    return send_from_directory(CHART_FOLDER, filename)

# --------------------------------------------------------------
# BASE HTML WITH FLASH
# --------------------------------------------------------------
HTML_BASE = '''
<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>EVM Voting System</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {--primary:#4361ee;--success:#06d6a0;--danger:#ef476f;--warning:#ffd00;--dark:#121212;--light:#f8f9fa;--gray:#6c757d;--border:#dee2e6;}
        [data-theme="dark"] {--primary:#5d7bff;--success:#0ab77a;--danger:#ff6b9d;--warning:#ffcc00;--dark:#f8f9fa;--light:#121212;--gray:#adb5bd;--border:#343a40;}
        body {font-family:'Inter',sans-serif;background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);min-height:100vh;margin:0;}
        .container {max-width:1000px;margin:2rem auto;padding:2rem;background:rgba(255,255,255,0.95);border-radius:20px;box-shadow:0 20px 40px rgba(0,0,0,0.1);backdrop-filter:blur(10px);}
        [data-theme="dark"] .container {background:rgba(18,18,18,0.95);color:#e9ecef;}
        h1 {text-align:center;color:var(--primary);margin-bottom:1rem;font-weight:700;}
        .btn {display:inline-flex;align-items:center;gap:8px;padding:12px 20px;border:none;border-radius:12px;font-weight:600;cursor:pointer;transition:all .3s;text-decoration:none;}
        .btn-primary {background:var(--primary);color:white;}
        .btn-success {background:var(--success);color:white;}
        .btn-danger {background:var(--danger);color:white;}
        .btn:hover {transform:translateY(-2px);box-shadow:0 8px 20px rgba(0,0,0,0.2);}
        .card {background:white;border-radius:16px;padding:1.5rem;margin:1rem 0;box-shadow:0 4px 15px rgba(0,0,0,0.05);}
        [data-theme="dark"] .card {background:#1e1e1e;box-shadow:0 4px 15px rgba(0,0,0,0.3);}
        .leader-card {text-align:center;padding:1.5rem;border:3px solid var(--primary);border-radius:16px;}
        .candidate-option {display:flex;align-items:center;gap:12px;padding:12px;border:2px solid var(--border);border-radius:12px;margin:8px 0;transition:.3s;cursor:pointer;}
        .candidate-option:hover {border-color:var(--primary);background:#f0f4ff;}
        [data-theme="dark"] .candidate-option:hover {background:#2a2a2a;}
        .chart-img {border-radius:16px;box-shadow:0 8px 25px rgba(0,0,0,0.15);margin:1.5rem 0;max-width:100%;}
        .highlight {background:#fff3cd!important;border-left:5px solid var(--warning)!important;}
        .theme-toggle {position:fixed;top:20px;right:20px;background:var(--primary);color:white;border:none;width:50px;height:50px;border-radius:50%;font-size:20px;cursor:pointer;box-shadow:0 4px 15px rgba(0,0,0,0.2);z-index:1000;}
        .evm-preview {display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:16px;padding:1rem;}
        .evm-preview label {text-align:center;padding:1rem;background:white;border-radius:16px;box-shadow:0 4px 15px rgba(0,0,0,0.1);}
        [data-theme="dark"] .evm-preview label {background:#1e1e1e;}
        .flash {padding:12px;margin:8px 0;border-radius:8px;font-weight:500;}
        .flash.success {background:#d4edda;color:#155724;}
        .flash.error {background:#f8d7da;color:#721c24;}
    </style>
</head>
<body>
<button class="theme-toggle" onclick="toggleTheme()">Moon/Sun</button>
<div class="container">
    {% with messages = get_flashed_messages(with_categories=true) %}
      {% if messages %}
        {% for category, msg in messages %}
          <div class="flash {{ category }}">{{ msg }}</div>
        {% endfor %}
      {% endif %}
    {% endwith %}
    {{ content|safe }}
</div>
<script>
function toggleTheme(){
    const h=document.documentElement;
    const isDark = h.getAttribute('data-theme') === 'dark';
    h.setAttribute('data-theme', isDark ? 'light' : 'dark');
    localStorage.setItem('theme', isDark ? 'light' : 'dark');
}
document.addEventListener('DOMContentLoaded',()=>{
    const saved=localStorage.getItem('theme')||'light';
    document.documentElement.setAttribute('data-theme', saved);
});
</script>
</body></html>
'''

# --------------------------------------------------------------
# PAGE TEMPLATES
# --------------------------------------------------------------
HTML_HOME = '''
<h1>EVM Voting System</h1>
<a href="/create_poll" class="btn btn-danger">Create Poll (Admin Only)</a>

{% if top_leader %}
<div class="card leader-card">
    <h2>Current Leader</h2>
    {% if top_leader.image %}<img src="/static/uploads/{{top_leader.image}}" style="width:80px;height:80px;object-fit:cover;border-radius:50%;">{% endif %}
    <h3>{{top_leader.name}}</h3>
    <p><strong>{{top_leader.votes}} votes</strong> • Poll #{{top_leader.poll_id}}</p>
</div>
{% else %}
<div class="card"><h2>No Leader Yet</h2><p>Create a poll and start voting!</p></div>
{% endif %}

<h2>Active Polls</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1rem;">
{% for p in polls %}
<div class="card" style="text-align:center;padding:1.5rem;">
    <h3>{{p[1]}}</h3>
    <a href="/voter_details/{{p[0]}}" class="btn btn-primary">Vote Now</a>
</div>
{% else %}
<p>No polls available. <a href="/create_poll">Create one (Admin)</a></p>
{% endfor %}
</div>
'''

# ------------------- LOGIN + CREATE POLL FORM -------------------
HTML_LOGIN_AND_CREATE = '''
<h1>Admin Login Required</h1>
<form method="POST" class="card">
    <label><strong>Username</strong><br>
        <input name="username" required placeholder="admin" style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;">
    </label>
    <label><strong>Password</strong><br>
        <input name="password" type="password" required style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;">
    </label>
    <button class="btn btn-success" style="width:100%;margin-top:1rem;">Login & Create Poll</button>
</form>
<a href="/" class="btn btn-primary" style="display:block;text-align:center;margin-top:1rem;">Back to Home</a>
'''

HTML_CREATE_FORM = '''
<h1>Create New Poll</h1>
<form method="POST" enctype="multipart/form-data" class="card">
    <input type="hidden" name="auth_token" value="{{ auth_token }}">
    <label><strong>Question</strong><br><input name="question" required placeholder="Who is the best leader?" style="width:100%;padding:12px;margin:8px 0;border:1px solid #ccc;border-radius:12px;"></label>
    <h3 style="margin-top:1.5rem;">Candidates</h3>
    <div id="candidates">
        <div class="candidate-row" style="display:flex;gap:12px;align-items:center;margin:12px 0;padding:12px;background:#f8f9fa;border-radius:12px;">
            <input name="candidate_name[]" placeholder="Name" required style="flex:1;padding:10px;border:1px solid #ccc;border-radius:8px;">
            <input type="file" name="candidate_image[]" accept="image/*" style="flex:1;">
            <button type="button" onclick="this.parentNode.remove()" class="btn btn-danger" style="padding:8px 12px;">Remove</button>
        </div>
    </div>
    <button type="button" onclick="addCandidate()" class="btn btn-primary" style="margin:1rem 0;">+ Add Candidate</button>
    <button class="btn btn-success" style="width:100%;padding:14px;margin-top:1rem;font-size:16px;">Preview EVM</button>
</form>
<script>
let count = 1;
function addCandidate() {
    count++;
    const div = document.createElement('div');
    div.className = 'candidate-row';
    div.style = 'display:flex;gap:12px;align-items:center;margin:12px 0;padding:12px;background:#f8f9fa;border-radius:12px;';
    div.innerHTML = `
        <input name="candidate_name[]" placeholder="Name ${count}" required style="flex:1;padding:10px;border:1px solid #ccc;border-radius:8px;">
        <input type="file" name="candidate_image[]" accept="image/*" style="flex:1;">
        <button type="button" onclick="this.parentNode.remove()" class="btn btn-danger" style="padding:8px 12px;">Remove</button>
    `;
    document.getElementById('candidates').appendChild(div);
}
</script>
<a href="/" class="btn btn-primary" style="display:block;text-align:center;margin-top:1rem;">Back to Home</a>
'''

HTML_PREVIEW = '''
<h1>EVM Preview</h1>
<p><strong>{{temp_data.question}}</strong></p>
<p style="text-align:center;color:#666;">Image on top • Name below (Real EVM Style)</p>
<form method="POST" action="/confirm_poll/{{temp_id}}" class="card">
    <input type="hidden" name="auth_token" value="{{ auth_token }}">
    <div class="evm-preview">
        {% for c in temp_data.candidates %}
        <label style="cursor:default;">
            <img src="/static/uploads/{{c.image}}" style="width:80px;height:80px;object-fit:cover;border-radius:50%;">
            <div style="margin-top:8px;font-weight:600;">{{c.name}}</div>
        </label>
        {% endfor %}
    </div>
    <button class="btn btn-success" style="width:100%;margin-top:1.5rem;padding:14px;font-size:16px;">Confirm & Create Poll</button>
</form>
<a href="/create_poll" class="btn btn-primary" style="display:block;text-align:center;margin-top:1rem;">Edit</a>
'''

# Other templates (unchanged)
HTML_VOTER_FORM = '''
<h1>Voter Verification</h1>
<p><strong>Poll:</strong> {{question}}</p>
<form method="POST" class="card">
    <label><strong>Voter ID</strong><br><input name="voter_id" required placeholder="VOTER001" style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;"></label>
    <label><strong>Name</strong><br><input name="name" required style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;"></label>
    <label><strong>Age</strong><br><input name="age" type="number" min="18" required style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;"></label>
    <label><strong>Address</strong><br><textarea name="address" style="width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;"></textarea></label>
    <button class="btn btn-success" style="width:100%;margin-top:1rem;">Verify & Proceed</button>
</form>
'''

HTML_POLL = '''
<h1>{{question}}</h1>
<p><strong>Voter:</strong> {{voter_id}} • <span style="color:{% if voted %}#06d6a0{% else %}#ffd166{% endif %}">{% if voted %}Voted{% else %}Ready to Vote{% endif %}</span></p>

<form method="POST" class="card">
    {% for oid, txt, img in options %}
    <label class="candidate-option" style="cursor:pointer;">
        {% if img %}<img src="/static/uploads/{{img}}" style="width:60px;height:60px;object-fit:cover;border-radius:50%;">{% endif %}
        <input type="radio" name="option_id" value="{{oid}}" {% if voted==oid %}checked disabled{% endif %}>
        <span style="font-weight:600;">{{txt}}</span>
    </label>
    {% endfor %}
    <button class="btn btn-success" style="width:100%;margin-top:1rem;" {% if voted %}disabled{% endif %}>Cast Vote</button>
</form>

<h2>Live Results</h2>
<div class="card">
    <ul style="list-style:none;padding:0;">
    {% for oid,txt,img,cnt in results %}
    <li style="padding:8px 0;display:flex;align-items:center;gap:12px;">
        {% if img %}<img src="/static/uploads/{{img}}" style="width:40px;height:40px;border-radius:50%;">{% endif %}
        <strong>{{txt}}:</strong> {{cnt}} vote{{'s' if cnt!=1 else ''}} {% if voted==oid %}<span style="color:#06d6a0;">(Your Vote)</span>{% endif %}
    </li>
    {% endfor %}
    </ul>
</div>

<div style="display:flex;gap:1rem;justify-content:center;margin-top:1.5rem;">
    <a href="/" class="btn btn-primary">Home</a>
    <a href="/results/{{poll_id}}" class="btn btn-success">View Charts</a>
</div>
'''

HTML_RESULTS = '''
<h1>Results: {{question}}</h1>
<p><strong>Voter:</strong> {{voter_id or 'Guest'}}</p>

{% if bar_chart and pie_chart %}
<div style="display:grid;grid-template-columns:1fr 1fr;gap:1rem;">
    <div class="card"><h2>Bar Chart</h2><img src="/{{bar_chart}}" class="chart-img"></div>
    <div class="card"><h2>Pie Chart</h2><img src="/{{pie_chart}}" class="chart-img"></div>
</div>
{% else %}
<div class="card"><p>No votes yet. Charts will appear after the first vote.</p></div>
{% endif %}

<h2>Final Ranking</h2>
<div class="card">
    <ol style="padding-left:1.5rem;">
    {% for oid,txt,img,cnt in ranked %}
    <li class="{% if user_voted==oid %}highlight{% endif %}" style="margin:12px 0;padding:12px;border-radius:12px;background:#f8f9fa;">
        <div style="display:flex;align-items:center;gap:12px;">
            {% if img %}<img src="/static/uploads/{{img}}" style="width:50px;height:50px;border-radius:50%;">{% endif %}
            <div style="flex:1;">
                <strong>{{txt}}</strong><br>
                <span style="color:#4361ee;">{{cnt}} vote{{'s' if cnt!=1 else ''}}</span>
                {% if user_voted==oid %} • <span style="color:#06d6a0;font-weight:bold;">Your Vote (Rank {{loop.index}})</span>{% endif %}
            </div>
        </div>
    </li>
    {% endfor %}
    </ol>
</div>

<div style="text-align:center;margin-top:2rem;">
    <a href="/" class="btn btn-primary">Home</a>
    <a href="/poll/{{poll_id}}" class="btn btn-success">Back to Poll</a>
</div>
'''

# --------------------------------------------------------------
# ROUTES
# --------------------------------------------------------------

@app.route('/')
def home():
    db = get_db()
    if not db: return render_template_string(HTML_BASE.replace('{{ content|safe }}', '<h1>DB Error</h1>'))
    cur = db.cursor()
    cur.execute('SELECT id, question FROM polls ORDER BY created_at DESC')
    polls = cur.fetchall()

    top_leader = None
    if polls:
        lid = polls[0][0]
        cur.execute('SELECT o.option_text, o.image_path, COUNT(v.id) FROM options o LEFT JOIN votes v ON o.id=v.option_id WHERE o.poll_id=%s GROUP BY o.id ORDER BY COUNT(v.id) DESC LIMIT 1', (lid,))
        row = cur.fetchone()
        if row and row[2]: top_leader = {'name':row[0], 'image':row[1], 'votes':row[2], 'poll_id':lid}
    cur.close(); db.close()
    return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_HOME), polls=polls, top_leader=top_leader)

# ------------------- CREATE POLL (LOGIN EVERY TIME) -------------------
@app.route('/create_poll', methods=['GET', 'POST'])
def create_poll():
    # Step 1: Show login form
    if request.method == 'GET':
        return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_LOGIN_AND_CREATE))

    # Step 2: Verify login
    user = request.form.get('username')
    pwd = request.form.get('password')
    if user != ADMIN_USER or pwd != ADMIN_PASS:
        flash('Invalid credentials. Try again.', 'error')
        return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_LOGIN_AND_CREATE))

    # Step 3: Login passed → show create form with auth token
    if 'auth_token' not in request.form:
        auth_token = str(uuid.uuid4())
        return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_CREATE_FORM), auth_token=auth_token)

    # Step 4: Process form (with auth token)
    auth_token = request.form.get('auth_token')
    if not auth_token or len(auth_token) < 10:
        flash('Session expired. Login again.', 'error')
        return redirect(url_for('create_poll'))

    # Clean old temp files
    upload_dir = app.config['UPLOAD_FOLDER']
    for f in os.listdir(upload_dir):
        if f.startswith('temp_'):
            try: os.remove(os.path.join(upload_dir, f))
            except: pass

    q = request.form['question']
    tid = str(uuid.uuid4())
    session['temp_poll'] = {'temp_id': tid, 'question': q, 'candidates': []}
    names = request.form.getlist('candidate_name[]')
    files = request.files.getlist('candidate_image[]')
    for i, (n, f) in enumerate(zip(names, files)):
        if n and f and allowed_file(f.filename):
            fn = secure_filename(f.filename)
            uniq = f'temp_{tid}_{i}_{fn}'
            f.save(os.path.join(app.config['UPLOAD_FOLDER'], uniq))
            session['temp_poll']['candidates'].append({'name': n, 'image': uniq})
    return redirect(url_for('preview_poll', temp_id=tid, auth_token=auth_token))

@app.route('/preview/<temp_id>')
def preview_poll(temp_id):
    auth_token = request.args.get('auth_token')
    if not auth_token or len(auth_token) < 10:
        flash('Login required.', 'error')
        return redirect(url_for('create_poll'))

    if 'temp_poll' not in session or session['temp_poll']['temp_id'] != temp_id:
        return redirect(url_for('create_poll'))

    return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_PREVIEW),
                                  temp_data=session['temp_poll'], temp_id=temp_id, auth_token=auth_token)

@app.route('/confirm_poll/<temp_id>', methods=['POST'])
def confirm_poll(temp_id):
    auth_token = request.form.get('auth_token')
    if not auth_token or len(auth_token) < 10:
        flash('Login required.', 'error')
        return redirect(url_for('create_poll'))

    if 'temp_poll' not in session or session['temp_poll']['temp_id'] != temp_id:
        return redirect(url_for('create_poll'))

    data = session['temp_poll']
    db = get_db()
    if not db: return "DB Error", 500
    cur = db.cursor()

    try:
        cur.execute('INSERT INTO polls(question) VALUES(%s)', (data['question'],))
        poll_id = cur.lastrowid

        for c in data['candidates']:
            old_path = os.path.join(app.config['UPLOAD_FOLDER'], c['image'])
            if os.path.exists(old_path):
                _, ext = os.path.splitext(c['image'])
                final_name = f"{poll_id}_{uuid.uuid4().hex}{ext.lower()}"
                new_path = os.path.join(app.config['UPLOAD_FOLDER'], final_name)
                os.replace(old_path, new_path)
                c['image'] = final_name
            else:
                c['image'] = None

            cur.execute('INSERT INTO options(poll_id,option_text,image_path) VALUES(%s,%s,%s)',
                        (poll_id, c['name'], c['image']))

        db.commit()
        flash('Poll created successfully!', 'success')
    except Exception as e:
        db.rollback()
        print("Error:", e)
        flash('Failed to create poll.', 'error')
    finally:
        cur.close()
        db.close()

    session.pop('temp_poll', None)
    return redirect(url_for('home'))

# ------------------- VOTER FLOW (unchanged) -------------------
@app.route('/voter_details/<int:poll_id>', methods=['GET','POST'])
def voter_details(poll_id):
    db = get_db(); cur = db.cursor()
    if request.method == 'POST':
        vid = request.form['voter_id']
        cur.execute('SELECT id FROM voters WHERE voter_id=%s', (vid,))
        if not cur.fetchone():
            cur.execute('INSERT INTO voters(voter_id,name,age,address) VALUES(%s,%s,%s,%s)',
                        (vid, request.form['name'], request.form['age'], request.form['address']))
            db.commit()
        session['voter_id'] = vid
        cur.close(); db.close()
        return redirect(url_for('poll', poll_id=poll_id))

    cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
    row = cur.fetchone()
    question = row[0] if row else "Unknown"
    cur.close(); db.close()
    return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_VOTER_FORM), question=question, poll_id=poll_id)

@app.route('/poll/<int:poll_id>', methods=['GET','POST'])
def poll(poll_id):
    db = get_db(); cur = db.cursor()
    cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
    row = cur.fetchone()
    if not row: cur.close(); db.close(); return render_template_string(HTML_BASE.replace('{{ content|safe }}', '<h1>Poll Not Found</h1>'))
    question = row[0]

    voter = session.get('voter_id')
    if not voter: cur.close(); db.close(); return redirect(url_for('voter_details', poll_id=poll_id))

    if request.method == 'POST':
        oid = request.form['option_id']
        cur.execute('SELECT id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id, voter))
        if cur.fetchone():
            cur.close(); db.close()
            return render_template_string(HTML_BASE.replace('{{ content|safe }}', '<h1>Already Voted!</h1><p>You already voted.</p><a href="/" class="btn btn-primary">Home</a>'))
        cur.execute('INSERT INTO votes(poll_id,option_id,voter_id) VALUES(%s,%s,%s)', (poll_id, oid, voter))
        db.commit()
        cur.close(); db.close()
        return redirect(url_for('results', poll_id=poll_id))

    cur.execute('SELECT id, option_text, image_path FROM options WHERE poll_id=%s', (poll_id,))
    opts = cur.fetchall()
    results = []; voted = None
    for oid,txt,img in opts:
        cur.execute('SELECT COUNT(*) FROM votes WHERE option_id=%s', (oid,))
        cnt = cur.fetchone()[0]
        results.append((oid,txt,img,cnt))
        if voter:
            cur.execute('SELECT option_id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id,voter))
            v = cur.fetchone()
            if v and v[0]==oid: voted=oid
    cur.close(); db.close()
    return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_POLL),
                                  question=question, options=opts, results=results, voted=voted, voter_id=voter, poll_id=poll_id)

@app.route('/results/<int:poll_id>')
def results(poll_id):
    db = get_db(); cur = db.cursor()
    cur.execute('SELECT question FROM polls WHERE id=%s', (poll_id,))
    row = cur.fetchone()
    if not row: cur.close(); db.close(); return render_template_string(HTML_BASE.replace('{{ content|safe }}', '<h1>Not Found</h1>'))
    question = row[0]

    cur.execute('SELECT o.id, o.option_text, o.image_path, COUNT(v.id) FROM options o LEFT JOIN votes v ON o.id=v.option_id WHERE o.poll_id=%s GROUP BY o.id ORDER BY COUNT(v.id) DESC', (poll_id,))
    ranked = cur.fetchall()

    labels = [r[1] for r in ranked]
    votes = [r[3] for r in ranked]
    bar, pie = make_charts(poll_id, labels, votes)

    voter = session.get('voter_id')
    user_voted = None
    if voter:
        cur.execute('SELECT option_id FROM votes WHERE poll_id=%s AND voter_id=%s', (poll_id, voter))
        v = cur.fetchone()
        user_voted = v[0] if v else None
    cur.close(); db.close()
    return render_template_string(HTML_BASE.replace('{{ content|safe }}', HTML_RESULTS),
                                  question=question, ranked=ranked, user_voted=user_voted, voter_id=voter, poll_id=poll_id,
                                  bar_chart=bar, pie_chart=pie)

# --------------------------------------------------------------
# Run
# --------------------------------------------------------------
if __name__ == '__main__':
    app.run(debug=True, port=5000)