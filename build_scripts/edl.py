# Edit decision list. Each entry: (file, ss, out_dur, opts)
# opts: cap=caption, speed=0.5 slowmo, mode='wide'(16:9 crop, y=frac), audio=vol (keep live audio), photo=True
S = "/tmp/claude-0/s/783875094753/scratchpad/src/Claude video/"
def V(n): return S + (n if '.' in n else f"IMG_{n}.MOV")

CHAPTERS = []  # filled below: dict(title, sub, num, clips=[...])
def ch(num, title, sub, clips, music):
    CHAPTERS.append(dict(num=num, title=title, sub=sub, clips=clips, music=music))

# ---------- COLD OPEN ----------
ch(0, None, None, [
  (V("3440"), 9.5, 3.0, dict(speed=0.5)),
  (V("3386"), 2.0, 2.3, {}),
  (V("3566"), 20.0, 2.3, {}),
  (V("3525"), 9.5, 2.5, dict(speed=0.5)),
  (V("3437"), 1.0, 2.3, {}),
  (V("3294"), 12.0, 2.0, {}),
  (V("3345"), 3.0, 2.5, dict(speed=0.5)),
  (V("3501"), 2.0, 2.3, {}),
  (V("45925ABA-EE40-4666-B776-39E26600F868.mp4"), 6.0, 2.3, {}),
  (V("3486"), 4.0, 2.3, {}),
  (V("3580"), 6.0, 2.3, {}),
  (V("3621"), 10.0, 2.3, {}),
  (V("3424"), 0.0, 3.0, {}),
  (V("3405"), 0.5, 7.5, dict(mode='wide', y=0.42, title='OPEN')),
], music='intro')

ch(1, "The Journey Begins", "Kuala Lumpur  →  Muscat   ·   1 December", [
  (V("2856"), 1.0, 6.0, dict(cap="Checking in at KLIA, Kuala Lumpur — next stop: Oman!")),
  (V("2860"), 0.0, 4.5, dict(cap="Boarding our direct flight to Muscat")),
  (V("2863"), 9.0, 5.0, dict(cap="Passports ready, seats found — let the adventure begin")),
  (V("3252"), 0.0, 7.0, dict(cap="Touchdown! Welcome to Muscat International Airport")),
  (V("IMG_2870.JPG"), 0, 7.0, dict(photo=True, cap="The whole family, finally in Oman")),
  (V("2883"), 0.0, 5.0, dict(cap="Grandma's favourite way to get around: a ride-on suitcase")),
  (V("2888"), 0.0, 5.0, dict(cap="Our first Omani sunset")),
], music='travel')

ch(2, "Muscat", "Mutrah Corniche, Souq & Mountains   ·   2 December", [
  (V("3275"), 2.0, 7.0, {}),
  (V("2934"), 0.0, 4.5, dict(cap="Driving through the gateway along the coast road")),
  (V("2934"), 14.0, 4.0, {}),
  (V("2934"), 31.0, 4.5, {}),
  (V("2938"), 0.0, 5.3, dict(cap="Cruising along the Mutrah Corniche")),
  (V("3294"), 0.0, 8.0, dict(cap="Our little traveller, dressed in a traditional Omani outfit")),
  (V("3297"), 0.0, 6.5, dict(cap="Mutrah Souq — one of the oldest markets in the Arab world")),
  (V("3298"), 0.0, 8.0, dict(cap="Frankincense, spices and endless alleys to explore")),
  (V("3297"), 7.0, 4.0, {}),
  (V("3311"), 2.0, 7.0, dict(cap="Then into Muscat's rugged mountains")),
  (V("2965"), 0.0, 9.0, dict(cap="White villages hidden between the peaks")),
  (V("3126"), 0.0, 7.0, {}),
], music='travel')

ch(3, "Nizwa", "The Ancient Heart of Oman   ·   3 December", [
  (V("3339"), 0.0, 7.0, {}),
  (V("3338"), 0.0, 4.0, dict(cap="Early start: road trip inland to Nizwa")),
  (V("3342"), 0.0, 5.0, dict(cap="Nizwa — Oman's historic former capital")),
  (V("3342"), 10.5, 8.0, dict(cap="Touring the old town on a little open-air train")),
  (V("3342"), 31.0, 6.0, {}),
  (V("3344"), 0.0, 7.0, dict(cap="Date palms and sun-baked lanes")),
  (V("3352"), 0.0, 7.6, dict(cap="A warm Omani welcome at the souq gate — and a new headscarf!")),
  (V("3356"), 1.0, 5.0, dict(cap="Nizwa Souq is famous for its dates and Omani halwa")),
  (V("3356"), 9.0, 6.0, {}),
  (V("3375"), 0.0, 4.5, dict(cap="Evening back in Muscat — Mall of Oman, home of Snow Oman")),
  (V("3374"), 0.0, 4.0, {}),
  (V("3371"), 4.0, 3.5, {}),
], music='travel2')

ch(4, "Wahiba Sands", "Into the Desert   ·   4 December", [
  (V("3382"), 8.0, 9.0, dict(cap="Only in Oman: a camel riding in the back of a pickup!")),
  (V("3383"), 0.0, 4.0, dict(cap="Switching to 4x4s at the edge of the desert")),
  (V("3384"), 2.0, 5.0, {}),
  (V("3385"), 5.0, 7.0, dict(cap="Heading into the Sharqiya (Wahiba) Sands")),
  (V("3386"), 0.0, 9.0, dict(cap="Endless red dunes — and our first desert camel")),
  (V("3387"), 6.0, 7.5, {}),
  (V("3388"), 0.0, 8.0, dict(cap="Home for the night: a camp tucked between the dunes")),
  (V("3396"), 0.0, 5.0, {}),
  (V("3398"), 0.0, 5.5, dict(cap="A traditional Bedouin-style majlis tent")),
  (V("3399"), 0.0, 11.0, dict(cap="First things first: sliding down the dunes!")),
  (V("3400"), 0.0, 5.0, {}),
  (V("3401"), 3.0, 8.0, dict(cap="The camels arrive")),
  (V("3402"), 0.0, 9.0, {}),
  (V("3405"), 2.0, 9.0, dict(cap="Some dunes here rise up to 100 metres high")),
], music='desert')

ch(5, "Quad Biking", "Racing the Sunset", [
  (V("3406"), 0.0, 7.0, {}),
  (V("3407"), 8.0, 5.0, dict(cap="Helmets on. Engines on.")),
  (V("3424"), 0.0, 7.0, dict(cap="Ready... set...")),
  (V("3437"), 0.0, 8.0, dict(cap="GO!")),
  (V("3280"), 2.0, 8.0, {}),
  (V("3437"), 12.0, 6.0, {}),
  (V("3280"), 10.0, 5.0, {}),
  (V("3437"), 27.0, 6.0, {}),
  (V("3440"), 8.0, 7.0, dict(speed=0.5, cap="Golden hour in the Wahiba Sands")),
  (V("3441"), 7.0, 8.0, {}),
  (V("3445"), 0.0, 6.0, {}),
  (V("3280"), 20.0, 6.0, {}),
  (V("3441"), 17.0, 7.0, dict(speed=0.5)),
  (V("3448"), 6.0, 6.0, {}),
  (V("3450"), 0.0, 8.0, {}),
  (V("3406"), 14.0, 7.5, dict(cap="And just like that, the sun slips behind the dunes")),
], music='quad')

ch(6, "A Night in the Desert", "Fire, Food & Oud", [
  (V("3451"), 0.0, 7.0, {}),
  (V("3476"), 0.0, 6.5, dict(cap="The moon rises over the dunes")),
  (V("3469"), 2.0, 6.0, {}),
  (V("3475"), 0.0, 9.0, dict(cap="BBQ skewers sizzling on the grill")),
  (V("3481"), 1.0, 7.5, dict(cap="Family time around the fire pit")),
  (V("3482"), 8.0, 9.0, dict(cap="Blue hour at camp")),
  (V("3488"), 12.0, 7.0, {}),
  (V("3316"), 1.0, 7.0, dict(cap="Dinner under the majlis lights")),
  (V("3488"), 52.0, 7.0, dict(cap="Big smiles from the camp chefs")),
  (V("3486"), 0.0, 15.0, dict(audio=1.0, cap="Live oud music — the sound of Arabia")),
  (V("3503"), 0.0, 11.0, dict(audio=1.0, cap="Traditional Omani music under the stars")),
  (V("3504"), 10.0, 18.0, dict(audio=1.0, cap="A traditional Omani cane dance")),
  (V("3504"), 33.0, 8.5, dict(audio=1.0)),
  (V("3505"), 2.0, 7.0, dict(audio=1.0)),
  (V("3493"), 0.0, 5.0, {}),
  (V("3494"), 0.0, 5.0, {}),
  (V("3496"), 6.0, 6.5, {}),
  (V("3501"), 0.0, 11.0, dict(cap="Dancing around the campfire")),
  (V("3502"), 0.0, 7.0, {}),
  (V("3515"), 0.0, 8.0, dict(cap="Good night, desert")),
], music='night')

ch(7, "Desert Morning", "Sunrise in the Sands   ·   5 December", [
  (V("3521"), 0.0, 9.0, {}),
  (V("3524"), 4.0, 8.0, dict(cap="Early risers climbing the big dune")),
  (V("3348"), 0.0, 10.0, dict(cap="Grandpa made it to the top!")),
  (V("3345"), 0.0, 9.0, dict(cap="Sand sledding — round two")),
  (V("3366"), 0.0, 8.0, dict(cap="Camel ride time")),
  (V("3525"), 0.0, 9.0, {}),
  (V("3525"), 9.0, 7.0, dict(speed=0.5, cap="Say hello!")),
  (V("3531"), 17.0, 10.0, dict(cap="Meeting the baby camels")),
  (V("3526"), 0.0, 6.0, {}),
  (V("3530"), 0.0, 4.9, {}),
  (V("3532"), 0.0, 5.5, {}),
  (V("3391"), 0.0, 7.0, dict(cap="Convoy out of the desert — goodbye, Wahiba!")),
  (V("3543"), 0.0, 7.0, dict(cap="That evening, back in Muscat: a stroll through the souq streets")),
  (V("3541"), 3.0, 6.0, {}),
], music='morning')

ch(8, "Sultan Qaboos Grand Mosque", "Muscat   ·   6 December", [
  (V("3561"), 0.0, 9.0, {}),
  (V("3566"), 4.0, 8.0, dict(cap="The main chandelier: about 14 metres tall, with around 600,000 crystals")),
  (V("3566"), 13.0, 7.0, {}),
  (V("3561"), 8.0, 6.0, dict(cap="The prayer-hall carpet holds about 1.7 billion hand-tied knots")),
  (V("3566"), 20.0, 6.0, dict(speed=0.5)),
  (V("3568"), 15.0, 7.0, dict(cap="A place of peace and prayer")),
  (V("3579"), 0.0, 5.9, dict(cap="The marble courtyard glowing at night")),
  (V("3580"), 4.0, 5.1, {}),
  (V("3584"), 0.0, 7.3, dict(cap="Even our youngest traveller was in awe")),
], music='mosque')

ch(9, "Between the Mountains & the Sea", "Our Final Days   ·   7–8 December", [
  (V("45925ABA-EE40-4666-B776-39E26600F868.mp4"), 0.0, 9.9, {}),
  (V("3605"), 0.0, 10.0, dict(cap="A quiet villa with mountains behind and the sea in front")),
  (V("3607"), 0.0, 7.0, dict(cap="Afternoon horse riding")),
  (V("3609"), 0.0, 7.4, {}),
  (V("3610"), 0.0, 7.0, dict(cap="A dusk drive through the mountains")),
  (V("3611"), 0.0, 4.5, dict(cap="The local neighbours came to say hi")),
  (V("3611"), 8.0, 9.0, {}),
  (V("3614"), 0.0, 8.0, dict(cap="Pool lights and a rising moon")),
  (V("3616"), 0.0, 4.5, {}),
  (V("3620"), 0.0, 9.0, dict(cap="Our last sunrise in Oman")),
  (V("3621"), 8.0, 10.0, {}),
  (V("3626"), 0.0, 7.0, {}),
  (V("3621"), 17.0, 7.0, {}),
], music='finale')

ch(10, None, None, [
  (V("IMG_2870.JPG"), 0, 8.0, dict(photo=True, title='THANKS')),
  (V("3405"), 0.0, 10.0, dict(mode='wide', y=0.42, title='END')),
], music='finale')
