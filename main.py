# =========================
# SHANABHIK RESTAURANT WEBSITE
# FINAL INTERNSHIP TASK 2
# =========================

import webbrowser

print("===================================")
print(" SHANABHIK AI WEBSITE GENERATOR ")
print("===================================")

website_request = input("Enter website request: ")

html = f"""

<!DOCTYPE html>

<html>

<head>

<title>SHANABHIK Pure Veg Restaurant</title>

<style>

#loader{{
    position:fixed;
    width:100%;
    height:100vh;
    background:black;
    display:flex;
    justify-content:center;
    align-items:center;
    z-index:9999;
    flex-direction:column;
}}

#loader h1{{
    color:#ff9933;
    font-size:60px;
}}

#loader p{{
    color:white;
    margin-top:10px;
    font-size:20px;
}}

body {{
    margin:0;
    padding:0;
    font-family:Arial;
    background:#0d0d0d;
    color:white;
    scroll-behavior:smooth;
}}

.navbar {{
    display:flex;
    justify-content:space-between;
    align-items:center;
    padding:20px 50px;
    background:#111;
    position:sticky;
    top:0;
}}

.logo {{
    color:#ff9933;
    font-size:35px;
    font-weight:bold;
}}

.menu a {{
    color:white;
    margin-left:20px;
    text-decoration:none;
    font-size:18px;
}}

.hero {{
    text-align:center;
    padding:120px 20px;
    background:linear-gradient(to right,#111,#1f1f1f);
}}

.hero h1 {{
    font-size:80px;
    color:#ff9933;
}}

.hero p {{
    font-size:24px;
}}

.names {{
    margin-top:20px;
    color:#66ff99;
    font-size:22px;
}}

.btn {{
    margin-top:30px;
    padding:15px 40px;
    border:none;
    background:#ff9933;
    color:white;
    font-size:20px;
    border-radius:12px;
    cursor:pointer;
}}

.section {{
    padding:70px 30px;
    text-align:center;
}}

.section h1 {{
    color:#ff9933;
}}

.cards {{
    display:flex;
    justify-content:center;
    gap:30px;
    flex-wrap:wrap;
    margin-top:40px;
}}

.card {{
    background:#1b1b1b;
    padding:30px;
    width:280px;
    border-radius:20px;
    transition:0.3s;
}}

.card:hover {{
    transform:scale(1.05);
}}

.card h2 {{
    color:#66ff99;
}}

.footer {{
    background:black;
    text-align:center;
    padding:20px;
    color:gray;
}}

.highlight {{
    color:#66ff99;
    font-weight:bold;
}}

img {{
    border-radius:15px;
}}

input {{
    width:90%;
    padding:15px;
    margin:10px;
    border:none;
    border-radius:10px;
}}

@keyframes glow {{

from {{
    text-shadow:0 0 10px orange;
}}

to {{
    text-shadow:0 0 25px #66ff99;
}}

}}

</style>

</head>

<body>

<div id="loader">

<h1>SHANABHIK</h1>

<p>Loading Luxury Dining Experience...</p>

</div>

<div class="navbar">

<div class="logo">SHANABHIK</div>

<div class="menu">
<a href="#">Home</a>
<a href="#">Menu</a>
<a href="#">Gallery</a>
<a href="#">Reviews</a>
<a href="#">Contact</a>
</div>

</div>

<div class="hero">

<h1>SHANABHIK</h1>

<p>Pure Veg Luxury Dining Experience</p>

<div class="names">
Inspired by Shekar • Narmadha • Abhilash • Akshitha
</div>

<button class="btn">Explore Signature Menu</button>

</div>

<div class="section">

<h1 style="
font-size:60px;
animation: glow 2s infinite alternate;
">

✨ Welcome to SHANABHIK ✨

</h1>

</div>

<div class="section">

<h1>Vaiyash Signature Dishes</h1>

<p>
Unique handcrafted pure veg dishes available only at
<span class="highlight">SHANABHIK</span>
</p>

<div class="cards">

<div class="card">
<h2>Royal Paneer Volcano</h2>
<p>Creamy spicy paneer served on sizzling herb rice.</p>
</div>

<div class="card">
<h2>Green Fire Tandoori Momos</h2>
<p>Smoky veg momos with spicy green masala.</p>
</div>

<div class="card">
<h2>Golden Maharaja Thali</h2>
<p>Premium unlimited royal veg thali.</p>
</div>

<div class="card">
<h2>Lotus Dry Fruit Biryani</h2>
<p>Rich aromatic biryani with dry fruits.</p>
</div>

<div class="card">
<h2>Dragon Crispy Corn Delight</h2>
<p>Crispy corn in Indo-Chinese sauce.</p>
</div>

<div class="card">
<h2>Chocolate Paan Paradise</h2>
<p>Chocolate paan dessert fusion special.</p>
</div>

</div>

</div>

<div class="section">

<h1>Our Premium Menu</h1>

<div class="cards">

<div class="card">

<h2>Starters</h2>

<p>Dragon Paneer - ₹299</p>
<p>Crispy Corn - ₹249</p>
<p>Tandoori Momos - ₹279</p>

</div>

<div class="card">

<h2>Main Course</h2>

<p>Royal Paneer Curry - ₹399</p>
<p>Lotus Veg Biryani - ₹499</p>
<p>Maharaja Thali - ₹699</p>

</div>

<div class="card">

<h2>Desserts</h2>

<p>Chocolate Paan - ₹199</p>
<p>Dry Fruit Kulfi - ₹249</p>
<p>Royal Falooda - ₹299</p>

</div>

</div>

</div>

<div class="section">

<h1>Our Food Gallery</h1>

<div class="cards">

<div class="card">

<img src="https://images.unsplash.com/photo-1512621776951-a57141f2eefd"
width="100%">

<h2>Fresh Veg Salad</h2>

<p>
Fresh healthy salad with green vegetables and premium toppings.
</p>

</div>

<div class="card">

<img src="https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8"
width="100%">

<h2>Paneer Tikka</h2>

<p>
Smoky grilled paneer cubes served with spicy mint chutney.
</p>

</div>

<div class="card">

<img src="https://images.unsplash.com/photo-1631452180539-96aca7d48617"
width="100%">

<h2>Royal Veg Biryani</h2>

<p>
Luxury aromatic biryani cooked with fresh vegetables and spices.
</p>

</div>

<div class="card">

<img src="https://images.unsplash.com/photo-1569718212165-3a8278d5f624"
width="100%">

<h2>Veg Noodles Delight</h2>

<p>
Spicy Indo-Chinese noodles loaded with colorful vegetables.
</p>

</div>

<div class="card">

<img src="https://images.unsplash.com/photo-1613292443284-8d10ef9383fe"
width="100%">

<h2>Maharaja Veg Thali</h2>

<p>
Traditional Indian premium veg thali with rich authentic taste.
</p>

</div>

<div class="card">

<img src="https://images.unsplash.com/photo-1579954115545-a95591f28bfc"
width="100%">

<h2>Royal Falooda Dessert</h2>

<p>
Creamy falooda dessert topped with dry fruits and ice cream.
</p>

</div>

</div>

</div>

<div class="section">

<h1>Customer Reviews</h1>

<div class="cards">

<div class="card">
<h2>⭐⭐⭐⭐⭐</h2>
<p>Best pure veg restaurant experience.</p>
<p>- Siraj</p>
</div>

<div class="card">
<h2>⭐⭐⭐⭐⭐</h2>
<p>Vaiyash dishes are truly unique.</p>
<p>- Akki</p>
</div>

<div class="card">
<h2>⭐⭐⭐⭐⭐</h2>
<p>Luxury ambience and premium food.</p>
<p>- Azhar</p>
</div>

<div class="card">
<h2>⭐⭐⭐⭐⭐</h2>
<p>Amazing presentation and taste.</p>
<p>- Tharuni</p>
</div>

<div class="card">
<h2>⭐⭐⭐⭐⭐</h2>
<p>One of the best veg restaurants.</p>
<p>- Vinay</p>
</div>

</div>

</div>

<div class="section">

<h1>Book Your Table</h1>

<div class="card" style="margin:auto;max-width:500px;">

<form>

<input type="text" placeholder="Enter Your Name">

<input type="number" placeholder="Number of Guests">

<input type="date">

<br>

<button class="btn">
Reserve Table
</button>

</form>

</div>

</div>

<!-- Instagram Section -->

<div class="section">

<h1>Follow Us On Instagram</h1>

<p>
Stay connected with SHANABHIK for latest dishes and offers
</p>

<a href="https://instagram.com/" target="_blank">

<button class="btn">
📸 Follow Instagram
</button>

</a>

</div>

<!-- Chef Recommendation -->

<div class="section">

<h1>Chef's Recommendation</h1>

<div class="cards">

<div class="card">

<h2>🔥 Vaiyash Royal Fusion</h2>

<p>
Premium veg platter specially crafted by our master chef.
</p>

</div>

<div class="card">

<h2>👨‍🍳 Signature Green Magic</h2>

<p>
Fresh herbs, creamy sauces and royal spices combined perfectly.
</p>

</div>

</div>

</div>

<!-- Today's Offer -->

<div class="section">

<h1>Today's Special Offer</h1>

<div class="card" style="margin:auto;max-width:500px;">

<h2 style="color:#ff9933;">
Flat 25% OFF
</h2>

<p>
On Maharaja Thali & Signature Desserts
</p>

<button class="btn">
Claim Offer
</button>

</div>

</div>

<!-- Opening Hours -->

<div class="section">

<h1>Opening Hours</h1>

<div class="cards">

<div class="card">

<h2>Monday - Friday</h2>

<p>11:00 AM - 11:00 PM</p>

</div>

<div class="card">

<h2>Saturday - Sunday</h2>

<p>10:00 AM - 1:00 AM</p>

</div>

</div>

</div>

<!-- Chef Quote -->

<div class="section">

<div class="card" style="margin:auto;max-width:700px;">

<h1>👨‍🍳 Chef's Quote</h1>

<p style="font-size:22px;">

“Food is not just taste, it's an unforgettable luxury experience at SHANABHIK.”

</p>

</div>

</div>

<div class="section">

<h1>Contact Us</h1>

<p>Email: shanabhikrestaurant@gmail.com</p>

<p>Phone: +91 9876543210</p>

<p>Location: Hyderabad</p>

</div>

<a href="https://wa.me/919876543210" target="_blank">

<button style="
position:fixed;
bottom:20px;
right:20px;
background:#25D366;
color:white;
border:none;
padding:18px 22px;
border-radius:50px;
font-size:18px;
cursor:pointer;
box-shadow:0px 0px 10px black;
z-index:1000;
">

💬 WhatsApp

</button>

</a>

<div class="footer">

<p>
© 2026 SHANABHIK Pure Veg Restaurant | Vaiyash Signature Dining
</p>

</div>

<script>

window.addEventListener("load", function(){{

setTimeout(function(){{

document.getElementById("loader").style.display = "none";

}}, 2000);

}});

</script>

</body>

</html>

"""

with open("restaurant.html", "w", encoding="utf-8") as file:
    file.write(html)

webbrowser.open("restaurant.html")

print("SHANABHIK Restaurant Website generated successfully!")