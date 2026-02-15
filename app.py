from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'wanderlust_secret_2024'

# ─── Data ──────────────────────────────────────────────────────────────────

PACKAGES = [
    {
        "id": 1, "name": "Kerala Backwaters", "location": "Kerala, India",
        "price": 15999, "duration": "5D/4N", "category": "domestic",
        "rating": 4.8, "reviews": 312,
        "highlights": ["Houseboat cruise", "Munnar tea gardens", "Kovalam beach"],
        "image_url": "https://images.unsplash.com/photo-1602216056096-3b40cc0c9944?w=600&q=80",
        "desc": "Drift through emerald lagoons, spice-scented forests, and sun-drenched beaches on India's tropical southwest coast."
    },
    {
        "id": 2, "name": "Rajasthan Royal Tour", "location": "Rajasthan, India",
        "price": 22500, "duration": "7D/6N", "category": "domestic",
        "rating": 4.9, "reviews": 418,
        "highlights": ["Jaipur palaces", "Jaisalmer fort", "Camel safari"],
        "image_url": "https://images.unsplash.com/photo-1524230659092-07f99a75c013?w=600&q=80",
        "desc": "Step into a living fairytale of majestic forts, golden deserts, and the legendary hospitality of the royal state."
    },
    {
        "id": 3, "name": "Himachal Adventure", "location": "Himachal Pradesh, India",
        "price": 18750, "duration": "6D/5N", "category": "domestic",
        "rating": 4.7, "reviews": 265,
        "highlights": ["Manali snow", "Rohtang Pass", "River rafting"],
        "image_url": "https://images.unsplash.com/photo-1626621341517-bbf3d9990a23?w=600&q=80",
        "desc": "Breathe in crisp mountain air, challenge roaring rivers, and sleep under a sky blazing with Himalayan stars."
    },
    {
        "id": 4, "name": "Bali Dream Escape", "location": "Bali, Indonesia",
        "price": 54999, "duration": "7D/6N", "category": "international",
        "rating": 4.9, "reviews": 589,
        "highlights": ["Ubud rice terraces", "Tanah Lot", "Seminyak beach"],
        "image_url": "https://images.unsplash.com/photo-1537996194471-e657df975ab4?w=600&q=80",
        "desc": "Surrender to a world of ancient temples, lush terraced hills, and silky-soft beaches at the island of gods."
    },
    {
        "id": 5, "name": "Swiss Alps Splendour", "location": "Switzerland",
        "price": 135000, "duration": "8D/7N", "category": "international",
        "rating": 5.0, "reviews": 203,
        "highlights": ["Jungfrau summit", "Interlaken", "Rhine Falls"],
        "image_url": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=600&q=80",
        "desc": "Glide through postcard-perfect valleys, scale legendary peaks, and discover why Switzerland is the crown jewel of Europe."
    },
    {
        "id": 6, "name": "Thailand Splendour", "location": "Thailand",
        "price": 49999, "duration": "6D/5N", "category": "international",
        "rating": 4.8, "reviews": 441,
        "highlights": ["Bangkok temples", "Phi Phi islands", "Thai massage"],
        "image_url": "https://images.unsplash.com/photo-1552465011-b4e21bf6e79a?w=600&q=80",
        "desc": "Wander gilded temples, feast on street-side delights, and let sapphire island waters wash every worry away."
    },
    {
        "id": 7, "name": "Goa Sun & Sand", "location": "Goa, India",
        "price": 12500, "duration": "4D/3N", "category": "domestic",
        "rating": 4.6, "reviews": 674,
        "highlights": ["Beach hopping", "Old Goa churches", "Night markets"],
        "image_url": "https://images.unsplash.com/photo-1512343879784-a960bf40e7f2?w=600&q=80",
        "desc": "Feel the golden sand between your toes as you drift from sun-soaked shores to colonial streets steeped in history."
    },
    {
        "id": 8, "name": "Dubai Luxury Extravaganza", "location": "Dubai, UAE",
        "price": 89999, "duration": "5D/4N", "category": "international",
        "rating": 4.9, "reviews": 327,
        "highlights": ["Burj Khalifa", "Desert safari", "Dubai Mall"],
        "image_url": "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=600&q=80",
        "desc": "Rise above the clouds in glass towers, race across dunes at sunset, and immerse yourself in unapologetic luxury."
    },
    # ── New Domestic Packages ──
    {
        "id": 9, "name": "Kashmir Valley Dream", "location": "Jammu & Kashmir, India",
        "price": 24999, "duration": "7D/6N", "category": "domestic",
        "rating": 4.9, "reviews": 386,
        "highlights": ["Dal Lake shikara", "Gulmarg skiing", "Pahalgam meadows"],
        "image_url": "https://images.unsplash.com/photo-1571536802807-30451e3955d8?w=600&q=80",
        "desc": "Glide across mirror-still lakes, wander saffron fields in full bloom, and breathe the purest mountain air on earth in paradise."
    },
    {
        "id": 10, "name": "Andaman Island Bliss", "location": "Andaman & Nicobar, India",
        "price": 29500, "duration": "6D/5N", "category": "domestic",
        "rating": 4.8, "reviews": 298,
        "highlights": ["Radhanagar Beach", "Scuba diving", "Cellular Jail"],
        "image_url": "https://images.unsplash.com/photo-1544551763-46a013bb70d5?w=600&q=80",
        "desc": "Plunge into crystal-clear turquoise waters, explore coral reefs teeming with life, and unwind on beaches voted among Asia's finest."
    },
    {
        "id": 11, "name": "Coorg Coffee Trail", "location": "Coorg, Karnataka, India",
        "price": 14200, "duration": "4D/3N", "category": "domestic",
        "rating": 4.7, "reviews": 221,
        "highlights": ["Coffee plantation tour", "Abbey Falls", "Namdroling Monastery"],
        "image_url": "https://images.unsplash.com/photo-1501854140801-50d01698950b?w=600&q=80",
        "desc": "Lose yourself in misty, coffee-scented hills, discover ancient warrior temples, and sip the freshest brew straight from the estate."
    },
    # ── New International Packages ──
    {
        "id": 12, "name": "Maldives Overwater Escape", "location": "Maldives",
        "price": 149999, "duration": "5D/4N", "category": "international",
        "rating": 5.0, "reviews": 174,
        "highlights": ["Overwater villa", "Snorkelling with manta rays", "Sunset dolphin cruise"],
        "image_url": "https://images.unsplash.com/photo-1514282401047-d79a71a590e8?w=600&q=80",
        "desc": "Wake up to the Indian Ocean lapping beneath your glass-floor villa and fall asleep under a sky blanketed with stars above the atoll."
    },
    {
        "id": 13, "name": "Japan Cherry Blossom Tour", "location": "Japan",
        "price": 119999, "duration": "9D/8N", "category": "international",
        "rating": 4.9, "reviews": 255,
        "highlights": ["Kyoto temples", "Mount Fuji", "Tokyo Shibuya crossing"],
        "image_url": "https://images.unsplash.com/photo-1528360983277-13d401cdc186?w=600&q=80",
        "desc": "Walk through pink-canopied streets in Kyoto, stand in awe before Fuji-san, and experience the electric heartbeat of modern Tokyo."
    },
    {
        "id": 14, "name": "Paris & French Riviera", "location": "France",
        "price": 159999, "duration": "10D/9N", "category": "international",
        "rating": 4.9, "reviews": 189,
        "highlights": ["Eiffel Tower", "Nice & Cannes coastline", "Loire Valley châteaux"],
        "image_url": "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?w=600&q=80",
        "desc": "Sip café au lait beside the Seine, cruise the glittering Côte d'Azur, and tour fairytale châteaux in the golden Loire Valley."
    },
]

SERVICES = [
    {"icon": "✈️", "title": "Flight Booking", "desc": "Compare and book domestic & international flights with best fares guaranteed."},
    {"icon": "🏨", "title": "Hotel Reservations", "desc": "Curated stays from budget guesthouses to five-star palaces — all in one place."},
    {"icon": "🚌", "title": "Bus Tickets", "desc": "Comfortable intercity and tourist buses with real-time seat availability."},
    {"icon": "🚂", "title": "Train Tickets", "desc": "Seamless Indian Railways booking with live PNR status and coach selection."},
    {"icon": "🚗", "title": "Car Rentals", "desc": "Self-drive and chauffeur-driven vehicles across 200+ cities in India."},
    {"icon": "🎒", "title": "Tour Packages", "desc": "All-inclusive curated packages designed by travel experts for every budget."},
    {"icon": "🏖️", "title": "Holiday Deals", "desc": "Flash sales and exclusive member discounts on top holiday destinations."},
    {"icon": "🛡️", "title": "Travel Insurance", "desc": "Comprehensive coverage for medical, cancellations, and trip interruptions."},
]

# ─── Routes ────────────────────────────────────────────────────────────────

@app.route('/')
def home():
    featured = PACKAGES[:6]
    return render_template('home.html', featured=featured)

@app.route('/packages')
def packages():
    category = request.args.get('category', 'all')
    if category == 'all':
        pkgs = PACKAGES
    else:
        pkgs = [p for p in PACKAGES if p['category'] == category]
    return render_template('packages.html', packages=pkgs, active_category=category)

@app.route('/package/<int:pkg_id>')
def package_detail(pkg_id):
    pkg = next((p for p in PACKAGES if p['id'] == pkg_id), None)
    if not pkg:
        flash("Package not found.", "error")
        return redirect(url_for('packages'))
    return render_template('package_detail.html', package=pkg)

@app.route('/book-package/<int:pkg_id>', methods=['GET', 'POST'])
def book_package(pkg_id):
    pkg = next((p for p in PACKAGES if p['id'] == pkg_id), None)
    if not pkg:
        return redirect(url_for('packages'))
    if request.method == 'POST':
        flash(f"🎉 Booking confirmed for {pkg['name']}! A confirmation email has been sent.", "success")
        return redirect(url_for('packages'))
    return render_template('book_package.html', package=pkg)

@app.route('/tickets')
def tickets():
    return render_template('tickets.html')

@app.route('/book-ticket', methods=['POST'])
def book_ticket():
    data = request.form
    flash(f"✅ Ticket booked from {data.get('from_city')} to {data.get('to_city')} on {data.get('travel_date')}!", "success")
    return redirect(url_for('tickets'))

@app.route('/vehicles')
def vehicles():
    return render_template('vehicles.html')

@app.route('/book-vehicle', methods=['POST'])
def book_vehicle():
    data = request.form
    vtype = data.get('vehicle_type', 'vehicle')
    flash(f"🚗 {vtype.title()} booked successfully from {data.get('pickup')} on {data.get('pickup_date')}!", "success")
    return redirect(url_for('vehicles'))

@app.route('/services')
def services():
    return render_template('services.html', services=SERVICES)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        flash(f"Thank you {name}! We'll get back to you within 24 hours. 🙏", "success")
        return redirect(url_for('contact'))
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True, port=5050)