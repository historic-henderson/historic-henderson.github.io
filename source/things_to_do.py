"""'Things to do' page. Check every entry during the yearly April business check.
Each entry: name, what (one line), where, and optionally stop (tour stop slug) and url (https only)."""
THINGS = [
 ("Eat & drink on Main Street", [
   dict(name="Schuette's Ice Cream Shoppe", what="Old-fashioned soda fountain: cones, malts, sundaes and phosphates.", where="417 Main St", stop="417-main"),
   dict(name="Corner Cup", what="Coffee shop.", where="529 Main St", stop="529-main"),
   dict(name="River Bottom Tavern & Brewhouse", what="Restaurant and bar.", where="514 Main St", stop="506-main"),
   dict(name="Charlie's Bar", what="Neighborhood bar.", where="523 Main St", stop="523-main"),
   dict(name="Wagar's Grocery & Shell", what="Hometown grocery for snacks, drinks and picnic supplies.", where="418–422 Main St", stop="418-main"),
 ]),
 ("Shop", [
   dict(name="1993 & Company", what="Shop and event space in the old bank.", where="501 Main St", stop="501-main"),
   dict(name="Henderson Classical Glass", what="Stained-glass studio and gifts.", where="515 Main St", stop="511-main"),
   dict(name="Henderson Wine & Spirits", what="Wine, beer and spirits.", where="503 Main St", stop="503-main"),
   dict(name="Henderson Hardware", what="Hometown hardware store.", where="527 Main St", stop="527-main"),
   dict(name="Evolution Shirts", what="Screen printing and embroidery; Henderson shirts.", where="307 Main St", stop="307-main"),
   dict(name="VCI Tattoo", what="A souvenir to last a lifetime.", where="506 Main St", stop="506-main"),
 ]),
 ("Relax & recharge", [
   dict(name="Henderson Healing Hub", what="Massage, sauna, yoga, acupuncture and tinctures.", where="522 Main St", stop="522-main"),
 ]),
 ("Banks & ATMs", [
   dict(name="First State Bank", what="Bank with an ATM.", where="239 Main St", stop="239-main"),
   dict(name="HomeTown Bank", what="Bank with an ATM.", where="409 Main St", stop="409-main"),
 ]),
 ("Museums & history", [
   dict(name="Sibley County Historical Museum", what="The 1884 Poehler House and the Didra log cabin. Volunteer-run, so call ahead: 507-248-3434.", where="700 Main St", stop="700-main"),
   dict(name="Joseph R. Brown Minnesota River Center", what="Exhibits on Henderson's founder and the river, upstairs in the 1879 courthouse.", where="600 Main St", stop="600-main"),
   dict(name="National Ruby-Throated Hummingbird Center", what="Free nature center in the old St. Joseph's parish center. Open weekends.", where="209 S Sixth St", stop="hummingbird-center"),
   dict(name="Henderson Public Library", what="In the 1873 St. Jude's Episcopal Church.", where="110 S Sixth St", stop="library"),
 ]),
 ("Outdoors in town", [
   dict(name="Hummingbird Garden & Trail", what="A garden open every day, and a paved trail about 7.5 miles to Blakeley.", where="Bender Park", stop="hummingbird-garden"),
   dict(name="Bike & e-bike rental", what="Cruisers and e-bikes at the Outpost, April–October.", where="781 Main St", stop="outpost"),
   dict(name="Allanson's Park", what="Picnic shelter, playground, campground and river-valley views.", where="500 South St", stop="allanson-park"),
   dict(name="Minnesota River levee", what="Walk the levee for river views; there's a DNR boat landing on the east side.", where="East end of Main St", stop="river-levee"),
 ]),
 ("Nearby", [
   dict(name="Ney Nature Center", what="A 446-acre Le Sueur County park with trails through prairie, woods and river bluffs. Free.", where="28238 Nature Center Ln, east of town off Hwy 19", url="https://neycenter.org/"),
   dict(name="Kerfoot Canopy Tour", what="A zipline tour of 14 lines over the river valley. Reservations needed.", where="30200 Scenic Byway Rd, north of town", url="https://kerfootcanopytour.com/"),
   dict(name="High Island Creek Park", what="A wooded Sibley County park with trails down into the creek ravine.", where="North of Henderson on County Rd 6", url="https://www.sibleycounty.gov/Facilities/Facility/Details/High-Island-Creek-Park-4"),
 ]),
 ("Annual events", [
   dict(name="Classic Car Roll-In", what="Tuesday evenings, May–September, Main Street fills with classic cars.", where="Main St"),
   dict(name="Sauerkraut Days", what="Henderson's festival since 1930, in June.", where="Bender Park", stop="bender-park"),
   dict(name="Hummingbird Hurrah", what="Hummingbird banding and garden tips, the third Saturday of August.", where="Hummingbird Garden", stop="hummingbird-garden"),
   dict(name="This year's dates", what="See the City of Henderson's event calendar.", where="City of Henderson", url="https://www.hendersonmn.gov/calendar-of-events"),
 ]),
]
