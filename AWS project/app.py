from flask import Flask, abort, render_template
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
app.config["PROPERTY"] = {"phone": "+91 832 555 0142", "email": "hello@blissfulabodes.example", "address": "18 Palm Cove Road, Goa, India", "pin": "403001"}
app.config["PROPERTY"] = {"phone": "+91 832 555 0142", "email": "hello@blissfulabodes.example", "address": "18 Palm Cove Road, Goa, India", "pin": "403001"}
app.config["PROPERTY"] = {"phone": "+91 832 555 0142", "email": "hello@blissfulabodes.example", "address": "18 Palm Cove Road, Goa, India", "pin": "403001"}

ROOM_TEMPLATES = [
    {"type":"Suite","size":"48 m²","image":"https://images.unsplash.com/photo-1611892440504-42a792e24d32?auto=format&fit=crop&w=1200&q=85","images":["https://images.unsplash.com/photo-1611892440504-42a792e24d32?auto=format&fit=crop&w=1200&q=85","https://images.unsplash.com/photo-1617104678098-de229db51175?auto=format&fit=crop&w=1200&q=85","https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?auto=format&fit=crop&w=1200&q=85"],"description":"A light-filled coastal retreat with thoughtful details.","facilities":["Ocean view","Private balcony","Rain shower","High-speed Wi-Fi"]},
    {"type":"Deluxe","size":"36 m²","image":"https://images.unsplash.com/photo-1617104678098-de229db51175?auto=format&fit=crop&w=1200&q=85","images":["https://images.unsplash.com/photo-1617104678098-de229db51175?auto=format&fit=crop&w=1200&q=85","https://images.unsplash.com/photo-1611892440504-42a792e24d32?auto=format&fit=crop&w=1200&q=85","https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?auto=format&fit=crop&w=1200&q=85"],"description":"A calm garden hideaway for slow mornings and restorative evenings.","facilities":["Garden terrace","Queen bed","Rain shower","Breakfast included"]},
    {"type":"Classic","size":"30 m²","image":"https://images.unsplash.com/photo-1618221195710-dd6b41faaea6?auto=format&fit=crop&w=1200&q=85","images":["https://images.unsplash.com/photo-1618221195710-dd6b41faaea6?auto=format&fit=crop&w=1200&q=85","https://images.unsplash.com/photo-1611892440504-42a792e24d32?auto=format&fit=crop&w=1200&q=85","https://images.unsplash.com/photo-1617104678098-de229db51175?auto=format&fit=crop&w=1200&q=85"],"description":"Natural textures and a restful king bed make an inviting island base.","facilities":["King bed","Work desk","Rain shower","Garden view"]},
]
ROOMS = []
for floor in range(1, 7):
    for slot in range(1, 6):
        template = ROOM_TEMPLATES[(slot - 1) % len(ROOM_TEMPLATES)]
        premium = slot <= 2
        room_number = f"{floor}{slot:02d}"
        price = (12500 if slot == 1 else 10500) if premium else (8500 if slot == 3 else 6500)
        original = round(price * 1.15 / 500) * 500
        room = dict(template)
        room.update({"id":f"room-{room_number}","name":f"Floor {floor} {template['type']} Room {room_number}","price":price,"original_price":original,"capacity":5,"floor":floor,"room_number":room_number,"ac":"AC" if slot % 2 else "Non-AC","tag":f"Save {round((original-price)*100/original)}% · {'Premium' if premium else 'Great value'}"})
        ROOMS.append(room)

@app.route('/')
def index(): return render_template('index.html', rooms=ROOMS[:3])
@app.route('/settings')
def settings(): return render_template('settings.html')
@app.route('/logout', methods=['GET','POST'])
def logout(): return render_template('login.html', logged_out=True)
@app.route('/settings')
def settings(): return render_template('settings.html')
@app.route('/logout', methods=['GET','POST'])
def logout(): return render_template('login.html', logged_out=True)
@app.route('/settings')
def settings(): return render_template('settings.html')
@app.route('/logout', methods=['GET','POST'])
def logout(): return render_template('login.html', logged_out=True)
@app.route('/rooms')
def rooms(): return render_template('rooms.html', rooms=ROOMS)
@app.route('/rooms/<room_id>')
def room_detail(room_id):
    room=next((x for x in ROOMS if x['id']==room_id),None)
    if not room: abort(404)
    return render_template('room_details.html',room=room)
@app.route('/about')
def about(): return render_template('about.html')
@app.route('/contact')
def contact(): return render_template('contact.html')
@app.route('/login')
def login(): return render_template('login.html')
@app.route('/register')
def register(): return render_template('register.html')
@app.route('/booking/<room_id>')
def booking(room_id):
    room=next((x for x in ROOMS if x['id']==room_id),None)
    if not room: abort(404)
    return render_template('booking.html',room=room)
@app.route('/dashboard')
def guest_dashboard(): return render_template('guest_dashboard.html')
@app.route('/staff')
def staff_dashboard(): return render_template('staff_dashboard.html')
@app.route('/admin')
def admin_dashboard(): return render_template('admin_dashboard.html')
@app.route('/profile')
def profile(): return render_template('profile.html')
@app.errorhandler(404)
def not_found(_): return render_template('errors/404.html'),404
@app.errorhandler(500)
def server_error(_): return render_template('errors/500.html'),500

if __name__=='__main__': app.run(debug=True)
