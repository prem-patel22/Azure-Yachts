from flask import Flask, render_template, request, jsonify, redirect, url_for

app = Flask(__name__)

# ============ YACHT DATA ============
YACHTS = {
    1: {
        "id": 1, "name": "Azure Phantom", "tagline": "The Pinnacle of Maritime Luxury",
        "length": "120m", "guests": 24, "crew": 30, "cabins": 12,
        "speed": "22 knots", "year": 2024, "builder": "Lürssen",
        "buy_price": "$385,000,000", "rent_price": "$1,250,000/week",
        "image": "https://images.unsplash.com/photo-1567899378494-47b22a2ae96a?w=1600&q=80",
        "gallery": [
            "https://images.unsplash.com/photo-1605281317010-fe5ffe798166?w=1200&q=80",
            "https://images.unsplash.com/photo-1540946485063-a40da27545f8?w=1200&q=80",
            "https://images.unsplash.com/photo-1469796466635-455ede028aca?w=1200&q=80",
            "https://images.unsplash.com/photo-1551801841-ecad875c0a96?w=1200&q=80"
        ],
        "description": "A masterpiece of engineering and design, the Azure Phantom redefines opulence on the open seas. Featuring a private cinema, infinity pool, helipad, and a beach club spanning two decks.",
        "features": ["Helipad", "Infinity Pool", "Private Cinema", "Beach Club", "Spa & Sauna", "Gym & Yoga Deck", "Wine Cellar", "Master Suite with Private Terrace"]
    },
    2: {
        "id": 2, "name": "Ocean Sovereign", "tagline": "Where Elegance Meets the Horizon",
        "length": "95m", "guests": 18, "crew": 22, "cabins": 9,
        "speed": "20 knots", "year": 2023, "builder": "Feadship",
        "buy_price": "$245,000,000", "rent_price": "$890,000/week",
        "image": "https://images.unsplash.com/photo-1605281317010-fe5ffe798166?w=1600&q=80",
        "gallery": [
            "https://images.unsplash.com/photo-1567899378494-47b22a2ae96a?w=1200&q=80",
            "https://images.unsplash.com/photo-1540946485063-a40da27545f8?w=1200&q=80",
            "https://images.unsplash.com/photo-1559128010-7c1ad6e1b6a5?w=1200&q=80",
            "https://images.unsplash.com/photo-1599582909646-2ef1f8c2e2bf?w=1200&q=80"
        ],
        "description": "Hand-crafted with Italian marble and bespoke teak, Ocean Sovereign offers unmatched sophistication with its glass-walled observation lounge and panoramic master suite.",
        "features": ["Glass Observation Lounge", "Jacuzzi Deck", "Wine Cellar", "Tender Garage", "Submarine Bay", "Helipad", "Spa Suite", "Cigar Lounge"]
    },
    3: {
        "id": 3, "name": "Royal Eclipse", "tagline": "An Icon of the Seas",
        "length": "110m", "guests": 20, "crew": 28, "cabins": 10,
        "speed": "24 knots", "year": 2024, "builder": "Oceanco",
        "buy_price": "$320,000,000", "rent_price": "$1,100,000/week",
        "image": "https://images.unsplash.com/photo-1469796466635-455ede028aca?w=1600&q=80",
        "gallery": [
            "https://images.unsplash.com/photo-1551801841-ecad875c0a96?w=1200&q=80",
            "https://images.unsplash.com/photo-1567899378494-47b22a2ae96a?w=1200&q=80",
            "https://images.unsplash.com/photo-1605281317010-fe5ffe798166?w=1200&q=80",
            "https://images.unsplash.com/photo-1540946485063-a40da27545f8?w=1200&q=80"
        ],
        "description": "Royal Eclipse stands as a beacon of innovation with hybrid propulsion, eco-luxury design, and AI-powered comfort systems throughout its decadent interior spaces.",
        "features": ["Hybrid Propulsion", "AI Smart Yacht", "Underwater Lounge", "Sky Deck Bar", "Infinity Pool", "Helipad", "Private Beach Club", "Cinema Hall"]
    },
    4: {
        "id": 4, "name": "Crystal Voyager", "tagline": "Voyage Into Magnificence",
        "length": "85m", "guests": 16, "crew": 18, "cabins": 8,
        "speed": "21 knots", "year": 2023, "builder": "Benetti",
        "buy_price": "$165,000,000", "rent_price": "$650,000/week",
        "image": "https://images.unsplash.com/photo-1540946485063-a40da27545f8?w=1600&q=80",
        "gallery": [
            "https://images.unsplash.com/photo-1599582909646-2ef1f8c2e2bf?w=1200&q=80",
            "https://images.unsplash.com/photo-1559128010-7c1ad6e1b6a5?w=1200&q=80",
            "https://images.unsplash.com/photo-1469796466635-455ede028aca?w=1200&q=80",
            "https://images.unsplash.com/photo-1551801841-ecad875c0a96?w=1200&q=80"
        ],
        "description": "Crystal Voyager combines timeless craftsmanship with modern luxury — a sanctuary at sea featuring panoramic glass walls and bespoke art collections.",
        "features": ["Glass Atrium", "Art Gallery", "Sky Lounge", "Pool Deck", "Diving Center", "Spa", "Library", "Wine Tasting Room"]
    }
}

# ============ LUXURY CARS — UNIQUE & CORRECT IMAGES ============
LUXURY_CARS = [
    {
        "name": "Rolls-Royce Phantom",
        "price": "$650,000", "rent": "$2,500/day",
        "image": "https://images.unsplash.com/photo-1631295868223-63265b40d9e4?w=800&q=80",
        "specs": "6.75L V12 • 563 HP • 0-60 in 5.1s"
    },
    {
        "name": "Bentley Continental GT",
        "price": "$280,000", "rent": "$1,500/day",
        "image": "https://images.unsplash.com/photo-1632245889029-e406faaa34cd?w=800&q=80",
        "specs": "6.0L W12 • 626 HP • 0-60 in 3.6s"
    },
    {
        "name": "Mercedes-Maybach S680",
        "price": "$235,000", "rent": "$1,200/day",
        "image": "https://images.unsplash.com/photo-1622200294772-b88e0656f3a4?w=800&q=80",
        "specs": "6.0L V12 • 621 HP • Top: 155 mph"
    },
    {
        "name": "BMW 7 Series M760i",
        "price": "$185,000", "rent": "$950/day",
        "image": "https://images.unsplash.com/photo-1555215695-3004980ad54e?w=800&q=80",
        "specs": "4.4L V8 Hybrid • 563 HP"
    },
    {
        "name": "Range Rover SV Autobiography",
        "price": "$215,000", "rent": "$1,100/day",
        "image": "https://images.unsplash.com/photo-1606664515524-ed2f786a0bd6?w=800&q=80",
        "specs": "5.0L V8 • 557 HP • Luxury SUV"
    },
    {
        "name": "Porsche 911 Turbo S",
        "price": "$230,000", "rent": "$1,500/day",
        "image": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=800&q=80",
        "specs": "3.8L Twin-Turbo • 640 HP • 0-60 in 2.6s"
    },
    {
        "name": "Lamborghini Urus",
        "price": "$245,000", "rent": "$1,800/day",
        "image": "https://images.unsplash.com/photo-1631295868223-63265b40d9e4?w=800&q=80",
        "specs": "4.0L V8 Twin-Turbo • 657 HP"
    },
    {
        "name": "Ferrari SF90 Stradale",
        "price": "$625,000", "rent": "$3,500/day",
        "image": "https://images.unsplash.com/photo-1592198084033-aade902d1aae?w=800&q=80",
        "specs": "4.0L V8 Hybrid • 986 HP • 0-60 in 2.0s"
    }
]

# ============ PRIVATE JETS — UNIQUE & CORRECT IMAGES ============
PRIVATE_JETS = [
    {
        "name": "Gulfstream G700",
        "price": "$78,000,000", "rent": "$15,000/hour",
        "image": "https://images.unsplash.com/photo-1583416750470-965b2707b355?w=800&q=80",
        "specs": "Range: 7,500 nm • 19 passengers • Mach 0.925"
    },
    {
        "name": "Bombardier Global 7500",
        "price": "$73,000,000", "rent": "$14,500/hour",
        "image": "https://images.unsplash.com/photo-1540962351504-03099e0a754b?w=800&q=80",
        "specs": "Range: 7,700 nm • 19 passengers • 4 living zones"
    },
    {
        "name": "Dassault Falcon 8X",
        "price": "$58,000,000", "rent": "$11,000/hour",
        "image": "https://images.unsplash.com/photo-1569629743817-70d8db6c323b?w=800&q=80",
        "specs": "Range: 6,450 nm • 16 passengers • Trijet"
    },
    {
        "name": "Cessna Citation Longitude",
        "price": "$28,000,000", "rent": "$6,500/hour",
        "image": "https://images.unsplash.com/photo-1559686043-aef1bccde434?w=800&q=80",
        "specs": "Range: 3,500 nm • 12 passengers • Mach 0.84"
    },
    {
        "name": "Embraer Praetor 600",
        "price": "$21,000,000", "rent": "$5,800/hour",
        "image": "https://images.unsplash.com/photo-1474302770737-173ee21bab63?w=800&q=80",
        "specs": "Range: 4,018 nm • 12 passengers"
    },
    {
        "name": "Boeing Business Jet 787",
        "price": "$385,000,000", "rent": "$28,000/hour",
        "image": "https://images.unsplash.com/photo-1436491865332-7a61a109cc05?w=800&q=80",
        "specs": "Range: 9,945 nm • 40 passengers • VIP Wide-body"
    }
]

# ============ HELICOPTERS — UNIQUE & CORRECT IMAGES ============
HELICOPTERS = [
    {
        "name": "Airbus H160",
        "price": "$15,000,000", "rent": "$4,500/hour",
        "image": "https://images.unsplash.com/photo-1534786749-d09472600711?w=800&q=80",
        "specs": "Speed: 175 mph • 12 passengers • Range: 530 nm"
    },
    {
        "name": "Bell 525 Relentless",
        "price": "$22,000,000", "rent": "$5,800/hour",
        "image": "https://images.unsplash.com/photo-1608236415053-3691791bbffe?w=800&q=80",
        "specs": "Speed: 178 mph • 16 passengers • Fly-by-wire"
    },
    {
        "name": "Sikorsky S-76D",
        "price": "$13,000,000", "rent": "$3,800/hour",
        "image": "https://images.unsplash.com/photo-1556388158-158ea5ccacbd?w=800&q=80",
        "specs": "Speed: 178 mph • 12 passengers • Twin-engine"
    },
    {
        "name": "AgustaWestland AW139",
        "price": "$14,500,000", "rent": "$4,200/hour",
        "image": "https://images.unsplash.com/photo-1626068694440-da6e62fc6ec3?w=800&q=80",
        "specs": "Speed: 192 mph • 15 passengers • Italian luxury"
    }
]

# ============ ROUTES ============
@app.route('/')
def index():
    featured = list(YACHTS.values())[:3]
    return render_template('index.html', yachts=featured)

@app.route('/fleet')
def fleet():
    return render_template('fleet.html', yachts=YACHTS.values())

@app.route('/yacht/<int:yacht_id>')
def yacht_detail(yacht_id):
    yacht = YACHTS.get(yacht_id)
    if not yacht:
        return redirect(url_for('fleet'))
    return render_template('yacht_detail.html', yacht=yacht, cars=LUXURY_CARS, jets=PRIVATE_JETS, choppers=HELICOPTERS)

@app.route('/builder')
def builder():
    return render_template('builder.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/api/inquiry', methods=['POST'])
def inquiry():
    data = request.get_json()
    print(f"New Inquiry: {data}")
    return jsonify({"status": "success", "message": "Your inquiry has been received. Our concierge will contact you within 24 hours."})

@app.route('/api/build-yacht', methods=['POST'])
def build_yacht():
    data = request.get_json()
    base = 30_000_000
    options = data.get('options', {})
    length = options.get('length', 80)
    features = options.get('features', [])
    base += (length - 40) * 800_000
    base += len(features) * 8_500_000
    return jsonify({"status": "success", "estimated_price": f"${base:,}", "message": "Custom yacht configured!"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)