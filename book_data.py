"""Practice client of the Mobile Apps with Flutter + AI internship (CareerByteCode). You write Dart and Flutter; this small
Python helper (plain Python 3, nothing to install) writes your set's data files, runs your Dart with the Dart SDK and checks
the output. Flutter screens run in DartPad (https://dartpad.dev, free, in the browser). For the Dart scripts use GitHub
Codespaces or install the free Dart SDK (https://dart.dev/get-dart). Every set (1-20) is its own client with its own bookings."""
import json, os, random, re, shutil, subprocess, sys

SHOPS = ["Glow Salon", "Fit Zone Gym", "Smile Dental", "Paws Pet Care", "Zen Yoga", "Quick Fix Mobiles", "Bright Tutors",
         "Spark Car Wash", "Happy Feet Physio", "Green Leaf Spa", "Style Studio", "Clear Eye Clinic", "Rhythm Dance",
         "Shine Laundry", "Book Nook Cafe", "Tech Fix", "Little Stars Daycare", "Ink Tattoo", "Flower Bay", "Cycle World"]
CITIES = ["Chennai", "Madurai", "Bengaluru", "Coimbatore", "Pune", "Hyderabad", "Kochi", "Mumbai", "Delhi", "Jaipur",
          "Lucknow", "Kolkata", "Ahmedabad", "Mysuru", "Trichy", "Chandigarh", "Indore", "Goa", "Vizag", "Puducherry"]
NAMES = ["Asha", "Ravi", "Meena", "Arun", "Divya", "Karthik", "Priya", "Vikram", "Lakshmi", "Suresh", "Nisha", "Gopi"]
DAYS = ["2027-01-11", "2027-01-12", "2027-01-13"]
TIMES = [f"{h:02d}:{m:02d}" for h in range(10, 18) for m in (0, 30)]          # 16 slots a day, 10:00 to 17:30


def shop(s):
    s = max(1, min(20, int(s)))
    return {"set": s, "biz": SHOPS[s - 1], "city": CITIES[s - 1], "kind": "business that needs a booking app"}


def services(s):
    r = random.Random(7100 + int(s)); base = ["Basic", "Standard", "Premium", "Quick check", "Full session", "Kids"]
    return [{"id": i + 1, "name": n, "mins": r.choice([30, 30, 60]), "price": r.randint(3, 40) * 50} for i, n in enumerate(base)]


def bookings(s):
    """30 bookings: id, customer, phone (or null), service id, day, time, status (BOOKED or CANCELLED). No double bookings."""
    r = random.Random(7200 + int(s)); used = set(); out = []
    while len(out) < 30:
        d, t = r.choice(DAYS), r.choice(TIMES)
        if (d, t) in used:
            continue
        used.add((d, t))
        out.append({"id": len(out) + 1, "customer": r.choice(NAMES), "phone": None if r.random() < 0.2 else "9" + "".join(str(r.randint(0, 9)) for _ in range(9)),
                    "service": r.randint(1, 6), "day": d, "time": t, "status": "CANCELLED" if r.random() < 0.15 else "BOOKED"})
    return out


def write_data(s):
    os.makedirs("data", exist_ok=True)
    json.dump({"shop": shop(s), "services": services(s), "bookings": bookings(s)}, open("data/app.json", "w", encoding="utf-8"), indent=1)
    return "data/app.json"


def api_pages(s):
    """What the bookings API answers, call by call: page 1 ok, page 2 a server error (try again), page 2 ok, page 3 not found."""
    b = bookings(s)
    return [{"status": 200, "body": json.dumps(b[:15])}, {"status": 500, "body": "server busy"}, {"status": 200, "body": json.dumps(b[15:])}, {"status": 404, "body": ""}]


def price_of(s, booking):
    return 0 if booking["status"] == "CANCELLED" else next(x["price"] for x in services(s) if x["id"] == booking["service"])


def free_slots(s, day):
    taken = {b["time"] for b in bookings(s) if b["day"] == day and b["status"] == "BOOKED"}
    return [t for t in TIMES if t not in taken]


def dart(file, args=(), timeout=120):
    """Run a Dart file with the Dart SDK and return its output lines. Stops with Dart's own message on an error."""
    exe = shutil.which("dart")
    if not exe:
        sys.exit("No Dart SDK found: open the repo in GitHub Codespaces or install Dart (https://dart.dev/get-dart), then run again.")
    p = subprocess.run([exe, "--disable-analytics", "run", file] + [str(a) for a in args], capture_output=True, text=True, timeout=timeout)
    if p.returncode != 0:
        print(p.stdout.strip()); print(p.stderr.strip())
        sys.exit(f"Dart stopped with an error (exit {p.returncode}). Fix the line it names, then run again.")
    return p.stdout.splitlines()


def flutter_check(path, need):
    """Check a Flutter screen file has the widgets the day asks for (you run it in DartPad). need = {label: regex}."""
    code = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    got = 0
    for label, rx in need.items():
        ok = re.search(rx, code) is not None; got += ok
        print(f"{'OK ' if ok else 'FIX'} {label}")
    return got, len(need)
