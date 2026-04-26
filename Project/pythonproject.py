from flask import Flask, render_template_string, request, redirect, url_for, session
import time
import json

app = Flask(__name__)
app.secret_key = "swadeshi_ultra_enterprise_2026_final"

# ---------------------------------------------------------
# GLOBAL DATA REPOSITORY (SIMULATED DATABASE)
# ---------------------------------------------------------
# Stores the history of all AI-generated risk reports
disaster_reports = []
# Stores registered emergency responders
volunteer_registry = []

# ---------------------------------------------------------
# ADVANCED AI RISK CALCULATION ENGINE
# ---------------------------------------------------------
def run_comprehensive_ai_logic(disaster_type, rain, wind, pop_density):
    """
    Core AI algorithm that weights environmental factors 
    to determine a hazard threat level.
    """
    base_score = 0
    
    # Weighting Rainfall Factors
    if rain > 300: base_score += 4
    elif rain > 150: base_score += 2
    
    # Weighting Wind/Atmospheric Pressure
    if wind > 120: base_score += 4
    elif wind > 80: base_score += 2
    
    # Weighting Human Impact (Population Density)
    if pop_density > 15000: base_score += 3
    elif pop_density > 5000: base_score += 1
    
    # Disaster Specific Modifiers
    if disaster_type == "Cyclone": base_score += 1
    if disaster_type == "Fire": base_score += 2
    
    # Final Classification
    if base_score >= 8: return "CRITICAL THREAT"
    elif base_score >= 5: return "HIGH RISK"
    elif base_score >= 3: return "MODERATE RISK"
    else: return "STABLE / LOW RISK"

# ---------------------------------------------------------
# MASTER STYLESHEET (PROFESSIONAL STRAIGHT UI)
# ---------------------------------------------------------
CSS_STYLING = """
<style>
    :root { 
        --swadeshi-red: #ff4d4d; 
        --swadeshi-dark: #1e1e1e; 
        --swadeshi-gray: #f8f9fa; 
        --swadeshi-border: #e1e4e8;
    }

    body { 
        font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; 
        margin: 0; 
        background-color: var(--swadeshi-gray); 
        color: #2d3436; 
    }

    /* Straight Navigation Bar */
    nav { 
        background: var(--swadeshi-dark); 
        padding: 20px 0; 
        display: flex; 
        justify-content: center; 
        gap: 40px; 
        position: sticky; 
        top: 0; 
        z-index: 1000; 
        box-shadow: 0 4px 10px rgba(0,0,0,0.15); 
    }

    nav a { 
        color: #ffffff; 
        text-decoration: none; 
        font-weight: 700; 
        font-size: 14px; 
        text-transform: uppercase; 
        letter-spacing: 1.2px; 
        transition: color 0.3s ease; 
    }

    nav a:hover { color: var(--swadeshi-red); }

    /* RECTIFIED: Straight Header Design */
    .hero-section { 
        background: var(--swadeshi-red); 
        color: #ffffff; 
        padding: 60px 20px; 
        text-align: center; 
        border-bottom: 8px solid #d63031; /* Solid Straight Edge */
    }

    .hero-section h1 { 
        margin: 0; 
        font-size: 2.8rem; 
        text-transform: uppercase; 
        letter-spacing: 4px; 
    }

    .hero-section p { 
        margin-top: 10px; 
        font-size: 1.1rem; 
        opacity: 0.85; 
        font-weight: 400; 
    }

    /* Main Container Structure */
    .main-container { 
        max-width: 1100px; 
        margin: 40px auto; 
        padding: 0 25px; 
    }

    .info-card { 
        background: #ffffff; 
        padding: 40px; 
        border-radius: 12px; 
        box-shadow: 0 15px 35px rgba(0,0,0,0.05); 
        border: 1px solid var(--swadeshi-border);
    }

    /* Live Map Integration */
    #map_frame { 
        height: 450px; 
        width: 100%; 
        border-radius: 8px; 
        border: 4px solid var(--swadeshi-dark); 
        margin-bottom: 25px; 
    }

    /* Voice Assistant Hub */
    .ai-voice-panel { 
        display: flex; 
        align-items: center; 
        gap: 20px; 
        background: #2d3436; 
        color: #ffffff; 
        padding: 15px 30px; 
        border-radius: 6px; 
        width: fit-content; 
        margin-bottom: 25px; 
    }

    .mic-icon-btn { 
        background: #636e72; 
        color: #fff; 
        border: none; 
        width: 50px; 
        height: 50px; 
        border-radius: 50%; 
        cursor: pointer; 
        transition: 0.4s; 
        display: flex; 
        align-items: center; 
        justify-content: center; 
        font-size: 20px; 
    }

    .mic-icon-btn.recording { 
        background: var(--swadeshi-red) !important; 
        animation: pulse-glow 1.5s infinite; 
    }

    @keyframes pulse-glow { 
        0% { box-shadow: 0 0 0 0 rgba(255, 77, 77, 0.7); } 
        100% { box-shadow: 0 0 0 20px rgba(255, 77, 77, 0); } 
    }

    /* Interactive Form Elements */
    .form-input { 
        width: 100%; 
        padding: 18px; 
        margin-bottom: 25px; 
        border: 2px solid var(--swadeshi-border); 
        border-radius: 8px; 
        font-size: 16px; 
        box-sizing: border-box; 
    }

    .form-input:focus { 
        border-color: var(--swadeshi-red); 
        outline: none; 
    }

    .action-button { 
        background: var(--swadeshi-red); 
        color: #ffffff; 
        border: none; 
        padding: 22px; 
        border-radius: 8px; 
        font-size: 1.2rem; 
        font-weight: 700; 
        width: 100%; 
        cursor: pointer; 
        text-transform: uppercase; 
        transition: 0.3s background; 
    }

    .action-button:hover { background: #d63031; }

    /* Selection Grid for Disasters */
    .selection-grid { 
        display: grid; 
        grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); 
        gap: 25px; 
        margin: 30px 0; 
    }

    .selection-item { 
        background: #ffffff; 
        border: 2px solid var(--swadeshi-border); 
        padding: 35px; 
        border-radius: 12px; 
        text-align: center; 
        cursor: pointer; 
        transition: 0.3s transform, 0.3s border; 
    }

    .selection-item:hover, .selection-item.selected { 
        border-color: var(--swadeshi-red); 
        background: #fffafa; 
        transform: translateY(-5px); 
    }

    .selection-item i { font-size: 50px; display: block; margin-bottom: 10px; }

    /* Data Visualization Table */
    .data-table { 
        width: 100%; 
        border-collapse: collapse; 
        margin-top: 30px; 
        background: #fff; 
        border-radius: 8px; 
        overflow: hidden; 
    }

    .data-table th, .data-table td { 
        padding: 20px; 
        text-align: center; 
        border-bottom: 1px solid var(--swadeshi-border); 
    }

    .data-table th { 
        background: var(--swadeshi-dark); 
        color: #fff; 
        text-transform: uppercase; 
        font-size: 13px; 
    }
    
    .status-active { color: #2ecc71; font-weight: bold; }
</style>
"""

# ---------------------------------------------------------
# ROUTE 1: GPS LIVE TRACKING (HOMEPAGE)
# ---------------------------------------------------------
@app.route("/")
def home_gps():
    return render_template_string(f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Swadeshi AI | GPS & Voice</title>
        {CSS_STYLING}
        <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
    </head>
    <body onload="initializeGeodata()">
        <nav>
            <a href="/">Live Tracking</a>
            <a href="/analysis">Threat Analysis</a>
            <a href="/reports">Dashboard</a>
            <a href="/community">Volunteers</a>
        </nav>
        
        <header class="hero-section">
            <h1>📍 SWADESHI LIVE TRACKING</h1>
            <p>Scanning National Territories and Real-Time Satellite Feedback</p>
        </header>

        <main class="main-container">
            <div class="info-card">
                <div class="ai-voice-panel">
                    <button id="micBtn" class="mic-icon-btn" onclick="toggleVoiceAI()">🎤</button>
                    <span id="voiceStatus">System Voice: <b>STANDBY</b></span>
                </div>

                <div id="map_frame"></div>

                <form id="geolocForm" action="/save_current_location" method="POST">
                    <label style="font-weight:bold; color:#7f8c8d; display:block; margin-bottom:10px;">Detected Geographical Node:</label>
                    <input type="text" id="targetCity" name="city" readonly placeholder="Waiting for satellite lock..." class="form-input" style="color:var(--swadeshi-red); font-weight:900;">
                    <button type="submit" class="action-button">CONFIRM COORDINATES & PROCEED →</button>
                </form>
            </div>
        </main>

        <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
        <script>
            var map = L.map('map_frame').setView([20.5937, 78.9629], 5);
            L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png').addTo(map);
            var pulseMarker;

            function initializeGeodata() {{
                triggerSpeech("System is scanning your current location.");
                if (navigator.geolocation) {{
                    navigator.geolocation.getCurrentPosition(position => {{
                        const lat = position.coords.latitude;
                        const lon = position.coords.longitude;
                        map.setView([lat, lon], 13);
                        
                        if(pulseMarker) map.removeLayer(pulseMarker);
                        pulseMarker = L.marker([lat, lon]).addTo(map).bindPopup("Current Position Identified").openPopup();
                        
                        // API Fetch for City Name
                        fetch(`https://nominatim.openstreetmap.org/reverse?format=jsonv2&lat=${{lat}}&lon=${{lon}}`)
                        .then(response => response.json())
                        .then(data => {{
                            let cityName = data.address.city || data.address.town || data.address.village || "Active Perimeter";
                            document.getElementById('targetCity').value = cityName;
                            triggerSpeech("Location identified as " + cityName);
                        }});
                    }}, (error) => {{
                        triggerSpeech("GPS tracking failed. Please enable permissions.");
                    }}, {{enableHighAccuracy: true}});
                }}
            }}

            let isListening = false;
            const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
            recognition.continuous = true;

            function toggleVoiceAI() {{
                const btn = document.getElementById('micBtn');
                const label = document.getElementById('voiceStatus');
                if(!isListening) {{
                    recognition.start();
                    btn.classList.add('recording');
                    label.innerHTML = "System Voice: <b style='color:#ff4d4d;'>LISTENING...</b>";
                    isListening = true;
                    triggerSpeech("Voice Assistant is now active.");
                }} else {{
                    recognition.stop();
                    btn.classList.remove('recording');
                    label.innerHTML = "System Voice: <b>STANDBY</b>";
                    isListening = false;
                }}
            }}

            recognition.onresult = (event) => {{
                const result = event.results[event.results.length - 1][0].transcript.toLowerCase();
                if(result.includes("confirm") || result.includes("next")) {{
                    triggerSpeech("Processing coordinates.");
                    setTimeout(() => {{ document.getElementById('geolocForm').submit(); }}, 1000);
                }}
            }};

            function triggerSpeech(msg) {{
                const utterance = new SpeechSynthesisUtterance(msg);
                window.speechSynthesis.speak(utterance);
            }}
        </script>
    </body>
    </html>
    """)

@app.route("/save_current_location", methods=["POST"])
def save_location_session():
    session['current_city'] = request.form.get('city', 'Unknown Sector')
    return redirect(url_for('threat_analysis_page'))

# ---------------------------------------------------------
# ROUTE 2: THREAT ANALYSIS CENTER
# ---------------------------------------------------------
@app.route("/analysis")
def threat_analysis_page():
    return render_template_string(f"""
    <html><head><title>Analysis Center</title>{CSS_STYLING}</head>
    <body onload="triggerSpeech('Select hazard category for evaluation.')">
        <nav>
            <a href="/">Live Tracking</a>
            <a href="/analysis">Threat Analysis</a>
            <a href="/reports">Dashboard</a>
            <a href="/community">Volunteers</a>
        </nav>
        <header class="hero-section">
            <h1>🔥 THREAT ANALYSIS CENTER</h1>
            <p>Active Surveillance Zone: {session.get('current_city', 'Global')}</p>
        </header>
        <main class="main-container">
            <div class="info-card">
                <div class="selection-grid">
                    <div class="selection-item" onclick="pickType('Flood', this)"><i>🌊</i><h4>FLOOD</h4></div>
                    <div class="selection-item" onclick="pickType('Fire', this)"><i>🔥</i><h4>WILDFIRE</h4></div>
                    <div class="selection-item" onclick="pickType('Cyclone', this)"><i>🌀</i><h4>CYCLONE</h4></div>
                    <div class="selection-item" onclick="pickType('Quake', this)"><i>🏚️</i><h4>QUAKE</h4></div>
                </div>
                <form action="/run_ai_model" method="POST">
                    <input type="text" id="hazardType" name="type" placeholder="Category Not Selected" readonly required class="form-input" style="border-color:var(--swadeshi-red); font-weight:bold;">
                    <div style="display:grid; grid-template-columns: 1fr 1fr; gap:25px;">
                        <input type="number" name="rain" placeholder="Rainfall (mm)" required class="form-input">
                        <input type="number" name="wind" placeholder="Wind (km/h)" required class="form-input">
                    </div>
                    <input type="number" name="population" placeholder="Regional Population Density" required class="form-input">
                    <button type="submit" class="action-button">EXECUTE AI CALCULATION ENGINE</button>
                </form>
            </div>
        </main>
        <script>
            function pickType(val, element) {{
                document.getElementById('hazardType').value = val;
                document.querySelectorAll('.selection-item').forEach(item => item.classList.remove('selected'));
                element.classList.add('selected');
                window.speechSynthesis.speak(new SpeechSynthesisUtterance(val + " selected."));
            }}
            function triggerSpeech(m) {{ window.speechSynthesis.speak(new SpeechSynthesisUtterance(m)); }}
        </script>
    </body></html>
    """)

@app.route("/run_ai_model", methods=["POST"])
def run_ai_processing():
    hazard = request.form['type']
    rain = float(request.form['rain'])
    wind = float(request.form['wind'])
    pop = int(request.form['population'])
    
    result = run_comprehensive_ai_logic(hazard, rain, wind, pop)
    disaster_reports.append({
        "city": session.get('current_city', 'Global'),
        "type": hazard,
        "risk": result,
        "timestamp": time.strftime("%H:%M:%S")
    })
    return redirect(url_for('report_dashboard_page'))

# ---------------------------------------------------------
# ROUTE 3: AI RISK DASHBOARD
# ---------------------------------------------------------
@app.route("/reports")
def report_dashboard_page():
    report_rows = ""
    for r in disaster_reports:
        color = "#ff4d4d" if "CRITICAL" in r['risk'] or "HIGH" in r['risk'] else "#2ecc71"
        report_rows += f"""
        <tr>
            <td>{r['timestamp']}</td>
            <td>{r['city']}</td>
            <td>{r['type']}</td>
            <td style='color:{color}; font-weight:900;'>{r['risk']}</td>
        </tr>
        """
    return render_template_string(f"""
    <html><head><title>Dashboard</title>{CSS_STYLING}</head><body>
        <nav>
            <a href="/">Tracking</a>
            <a href="/analysis">Analysis</a>
            <a href="/reports">Dashboard</a>
            <a href="/community">Volunteers</a>
        </nav>
        <header class="hero-section"><h1>📊 RISK SURVEILLANCE LOG</h1></header>
        <main class="main-container"><div class="info-card">
            <table class="data-table">
                <thead><tr><th>Time</th><th>Region</th><th>Incident</th><th>AI Rating</th></tr></thead>
                <tbody>{report_rows}</tbody>
            </table>
            <br><br>
            <a href="/" class="action-button" style="text-decoration:none; display:block; text-align:center; background:#2d3436;">SCAN NEW AREA</a>
        </div></main>
    </body></html>
    """)

# ---------------------------------------------------------
# ROUTE 4: VOLUNTEER NETWORK UNIT
# ---------------------------------------------------------
@app.route("/community")
def volunteer_community_page():
    v_rows = "".join([f"<tr><td>{v['name']}</td><td>{v['skill']}</td><td class='status-active'>ACTIVE RESPONSE</td></tr>" for v in volunteer_registry])
    return render_template_string(f"""
    <html><head><title>Community</title>{CSS_STYLING}</head><body>
        <nav>
            <a href="/">Tracking</a>
            <a href="/analysis">Analysis</a>
            <a href="/reports">Dashboard</a>
            <a href="/community">Volunteers</a>
        </nav>
        <header class="hero-section">
            <h1>🤝 JOIN THE VOLUNTEER FORCE</h1>
            <p>Collaborative Emergency Response Management</p>
        </header>
        <main class="main-container"><div class="info-card">
            <form action="/register_responder" method="POST">
                <input name="name" placeholder="Volunteer Full Name" required class="form-input">
                <input name="skill" placeholder="Core Skillset (Medical / Rescue / IT)" required class="form-input">
                <button type="submit" class="action-button">JOIN NATIONAL EMERGENCY UNIT</button>
            </form>
            <table class="data-table">
                <thead><tr><th>Name</th><th>Expertise</th><th>Status</th></tr></thead>
                <tbody>{v_rows}</tbody>
            </table>
        </div></main>
    </body></html>
    """)

@app.route("/register_responder", methods=["POST"])
def add_volunteer_to_db():
    volunteer_registry.append({"name": request.form['name'], "skill": request.form['skill']})
    return redirect(url_for('volunteer_community_page'))

if __name__ == "__main__":
    # Optimized for local development and technical presentations
    app.run(debug=True, port=5000)