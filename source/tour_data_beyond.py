# Henderson walking tour v3 — Beyond Main Street, plus opener and closer.
from tour_data_main1 import T

OPENER = dict(slug="welcome", name="Welcome to Henderson", addr="", script=[
 "Welcome to historic Henderson, Minnesota.",
 "In 1852, Joseph R. Brown laid out a town on this bend of the Minnesota River. A year later there were just four buildings. Within a generation, Henderson was a busy river port and the seat of Sibley County, with a Main Street lined in brick.",
 "Much of that brick was made right here, at the Mattei and Schwartz brickyards, and trimmed with Kasota stone from just up the valley. After a fire in 1878, the town banned new wooden buildings near Main Street, and that's a big reason the street looks the way it does today.",
 "The people who built Henderson came from Germany, Ireland, French Canada and the eastern states. Looking back in 1907, Henry Poehler said of those early days: we were all like one family, all poor alike in worldly goods, but rich in courage and hopes.",
 "This tour has three parts. Main Street walks you from the river west, building by building. Beyond Main Street takes you to the parks, churches, school hill and the cemetery. And Historic Homes shows you some of the town's oldest houses. Most of those are private homes, so please enjoy them from the sidewalk.",
 "Tap any stop to listen, or scan the sign in the window when you get there. Take your time. Henderson has been here a while.",
])

CLOSER = dict(slug="thanks", name="The Third Place", addr="", script=[
 "Thanks for walking Henderson with us.",
 "Ray Oldenburg grew up here, the son of the family that ran the Last Chance tavern on Main Street. He became a sociologist, and he gave a name to something he first saw in towns like this one: the third place. Not home, and not work, but the café, the barbershop, the soda fountain, the tavern and the hardware store, where people gather just to be together.",
 "Henderson's Main Street has been full of third places for more than a hundred and seventy years. Some of them are still open. Stop in, say hello, and become part of the story.",
 "Thanks for walking it with us.",
])

BEYOND = [
 dict(slug="fire-hall", name="Fire Hall & Powerhouse", addr="Market St at N. Fifth St", where="One block north of Main",
  today=T("Henderson Fire Department", "Volunteer fire department"),
  script=[
   "You're at Henderson's fire hall, on Market Street near Fifth.",
   "Henderson's first fire company, Hook and Ladder Company Number One, was organized in 1859. It fought fires with a bucket brigade. The paper called its members a lively, energetic set of fellows.",
   "In the spring of 1878, a fire burned the block from 408 Main to Fourth Street. That June, the town banned new wooden buildings within seventy-five feet of Main. That's why Main Street is brick. The same year, a fire company was organized at Grode's Hall, at 418 Main, and a new fire engine was built right in town, by the Bisson Brothers, at Sixth and Market. Fire halls followed in 1878, in brick in 1885, and in 1985 and 1986 on this same site, with the old bell. Henderson's firefighters are still volunteers.",
   "Dennis Graham, who wrote much of Henderson's fire history, also founded the Roll-In car show.",
   "Across the street stands the old powerhouse. It opened in 1897, and the first customers reserved their bulbs in advance: twenty at Poehler's store, five at a saloon, and three each at the newspaper, the barber and the post office. By April of 1898 the town had nearly six hundred bulbs, though the power ran only certain hours. Later, at Sauerkraut Days, the kraut was cooked with live steam from the powerhouse, across from the artesian well.",
   "Henderson's memorable fires include the hotel row fire of 1883, the Merchants Hotel on Christmas Day, 1909, the livery barn in 1921, the newspaper office in 1947, Arvilla's confectionery and the meat market in 1960, and the Legion Hall in February 1993.",
  ],
  nxt="Walk to the Bender Park parking lot on North Fifth Street to find the historical marker."),

 dict(slug="dakota-exile", name="Exiled from Their Homeland", addr="Bender Park, N. Fifth St lot", where="Bender Park, North Fifth Street parking lot",
  today=None,
  script=[
   "This marker tells one of the hardest stories in Henderson's history.",
   "For generations this valley was the homeland of the Dakota people. After the U.S.–Dakota War of 1862, the Dakota who had not fought, mostly women and children, were forced to leave. On November 7, 1862, about 1,658 people set out from the Lower Sioux Agency under armed guard, bound for a camp at Fort Snelling. The six-day journey brought them through Henderson.",
   "Here, an angry woman seized a nursing baby from its mother's arms and threw it to the ground. Soldiers returned the child to its mother, but the baby died hours later. Samuel J. Brown, Joseph Brown's son, rode with the wagon train as an interpreter and recorded what happened.",
   "The marker also shares the memory of Good Star Woman, who was eight years old that November. Her father, on horseback, pulled a travois, and she and her sisters hid on it under a buffalo skin.",
   "Many more Dakota died that winter, and most were exiled from Minnesota. Today a Dakota commemorative walk passes through Henderson to honor those ancestors.",
   "At the old courthouse on Main Street, a memorial honors John Other Day, a Dakota man who guided 62 settlers to safety during the war. Please take a moment here to remember.",
  ],
  nxt="Walk into Bender Park."),

 dict(slug="bender-park", name="Bender Park & Sauerkraut Days", addr="Bender Park, Market St", where="North of Main, along Mill Creek",
  today=T("Bender Park", "City park", "Ball fields, shelters and the Sauerkraut Days grounds."),
  script=[
   "Welcome to Bender Park. This ground has had four lives.",
   "First, it was a schoolyard. Henderson's first school, a log building, stood here in 1854 and 1855. Then, in 1875, it became a racetrack, run by a driving park association. In June of 1876, horses with names like Wild Irishman and Julia raced in front of a grandstand. Later it was Poehler's pasture, where the town played ball. It became a city park in 1893, and in 1980 it was named Fred Bender Memorial Park. The creek beside you, Mill Creek, is named for the steam sawmill of 1854.",
   "This is the home of Sauerkraut Days. On August 30th, 1930, John Bredemus called a meeting at the oil station, and in a single evening the town decided to hold a celebration. The kraut was cooked with live steam at the powerhouse. Kraut was free, and you paid for the hot dog. By 1960, two tons of kraut fed thirty-five thousand people.",
   "There were sauerkraut-eating contests. Bit Whitford ate five pounds, made it into Ripley's Believe It or Not, and got an extra-wide seat in the auditorium in 1935. A 1930 contest ended in a tie, and the paper asked, or was it fixed? In 1959, Terry Dempsey ate two and a half pounds in eight and a half seconds. He later became a judge.",
   "Crowds stood six deep for the parades. Governors Olson and Stassen came, and in 1948 Hubert Humphrey brought a young Walter Mondale. After a 1965 fire, the Tiegs family went into the float business, and built fifty-two parade floats in 1976. Dorothy Bender's floats were famous too. Sauerkraut Days paused during World War Two, in 1955 and in 1965. It ended after 1974, because it had grown too successful, and came back in 1992.",
   "Henderson had other festivals here too. In winter, Eskimo Day had snowmobile drag races and stew, though one year it was canceled for being too warm. From 1981 to 1991 came Mosquito Days, honoring the state bird. In the mosquito-hunting contest, the catch was weighed, not counted, and one winner, a five-year-old, brought in about 7,338. The Lions built the ball fields and shelters, and in 1979 the Jaycees and Lions built the concession stand.",
  ],
  nxt="Follow the path to the Hummingbird Garden and the trailhead."),

 dict(slug="hummingbird-garden", name="Hummingbird Garden & Trailhead", addr="Bender Park", where="Bender Park, at the Hummingbird Trail",
  today=T("Henderson Hummingbird Garden", "Public garden & trailhead", "Open every day. Hummingbirds May–October; Hummingbird Hurrah the third Saturday of August."),
  script=[
   "You're at the Hummingbird Garden, open every day.",
   "Since 2008, Henderson has held the Hummingbird Hurrah on the third Saturday of August. Visitors can watch hummingbirds being banded, and pick up tips for attracting them at home. Ruby-throated hummingbirds visit from about May to October.",
   "This is also the trailhead for the Hummingbird Trail, a paved path that runs about seven and a half miles north to Blakeley. It's open for walking, biking and wheelchairs.",
   "Biking in Henderson goes back a long way. In 1891 there were four bicycles in town. By 1893 there were thirty, and that number doubled by fall. And in 1928, the paper noted that Peter Manuel had finally parted from his old love, the bicycle.",
   "Want to ride? You can rent a bike at the Outpost, at the west end of Main Street.",
  ],
  nxt="Head back to Main and walk up Sixth Street to the library at 110 South Sixth."),

 dict(slug="library", name="St. Jude's Church & the Library", addr="110 S Sixth St", where="One block south of Main on Sixth",
  today=T("Henderson Public Library", "Public library", "", "507-248-3880"),
  script=[
   "This is the Henderson Public Library, built in 1873 as St. Jude's Episcopal Church.",
   "The first Episcopal service in Henderson was held in 1856, in the new schoolhouse. That Easter, the visiting minister from Shakopee found the roads impassable, so he traveled the valley by canoe, a round trip of about three hundred miles. In 1860 the congregation built a chapel by the river, at Main and Second, but it flooded out. Bishop Whipple visited that December. The church was named for St. Jude, the patron saint of impossible causes.",
   "The congregation shared its space with others: German Methodists in 1864, and Lutherans in 1872. Bishop Whipple consecrated this church on July 31st, 1873. Look for the congregation's marker. Inside are memorial windows, one for the Welch family, and one with a Masonic emblem and the name Kirby, given in 1906 for twenty-five dollars by J. P. Kirby.",
   "Henderson's library began in 1949, in a room at the museum, started by the Tourist Club and the Junior Historical Society. In 1965 the church was given to the city and became the library. A local welding shop made the iron bell tower replica out front. Inside, look for the Christmas village of Henderson replicas. Since 1974 the library has been part of the regional library system.",
  ],
  nxt="Continue up Sixth Street to the Hummingbird Center at 209 South Sixth."),

 dict(slug="hummingbird-center", name="Hummingbird Center & St. Joseph's", addr="209 S Sixth St", where="On the hill, two blocks south of Main",
  today=T("National Ruby-Throated Hummingbird Center", "Free nature center", "Open weekends; check for winter hours."),
  script=[
   "You're at the National Ruby-Throated Hummingbird Center, on the grounds of the former St. Joseph's Catholic Church.",
   "The parish began in 1859 with about forty families. In 1860 a bell on the hilltop rang morning, noon and evening. In 1874 a brick parish house and school were built. The Notre Dame sisters came in 1880, and the school had about eighty students.",
   "In the 1880s, a leaf-burning fire threatened the buildings. Men climbed onto the roofs, and Emma Kill saved the statue of the Virgin Mary. In 1888 the brick church was built under Father Jansen. While it went up, Mass was held in the Masonic Hall and the courthouse. On September 18th, 1903, lightning struck the spire and tore it up in seven places. It went down through the parish house, wrecked the electric lights, and gave Father Jansen a good shock, but somehow it caused no fire.",
   "The rectory was built in 1926, and the parish center in 1959, on the old school site overlooking the valley. The parish marked its hundred and twenty-fifth anniversary in 1985. The last Mass was held on November 5th, 2023, and the city bought the property that December.",
   "Today the parish center is the free Hummingbird Center, open weekends, with a coffee hour in winter, rentable space, and a deck with a view of the valley. The Girl Scouts have hidden geocaches nearby. For a time, the old rectory was home to the Songwriter Sanctuary.",
  ],
  nxt="Follow the paved trail south to Allanson's Park."),

 dict(slug="allanson-park", name="Allanson's Park", addr="500 South St", where="South end of town, on the paved trail loop",
  today=T("Allanson's Park", "City park & campground", "Campsites, a shelter with restrooms and showers, and a playground."),
  script=[
   "Welcome to Allanson's Park.",
   "Joseph R. Brown set this land aside as a park in 1855, and for years it was known as Brown's Park. Brown's daughter Ellen married J. S. Allanson, a Cambridge-educated engineer. The Allanson name seems to have come from a 1948 newspaper story that called it Allanson's Park, perhaps by mistake, and the name stuck.",
   "Look for Magdalena's House, a log cabin from the 1850s, from nearby Jessenland. It belonged to Magdalena Moser and was donated to the park by David Tesch. It's one of two log cabins you can see in Henderson. The other is at the museum.",
   "In the 1980s, Harvest Hay Day brought scrip drops to the park. In 1985 a helicopter dropped five hundred dollars in scrip to four or five hundred people, and in 1987 Pat Steckman did it from a boom truck.",
   "Joseph Brown's own house is close by, at 317 South Fifth. It's on the Historic Homes walk.",
   "The new paved trail loop passes through here. It runs from downtown past the library, up to Allanson's, then follows the sidewalk down to Highway 93 and back up to downtown near 1993 and Company. The park also has a campground, a shelter with restrooms and showers, and a playground.",
  ],
  nxt="Return to Main and climb Eighth Street to the 1900 Building."),

 dict(slug="1900-building", name="The 1900 Building", addr="127 N Eighth St", where="School Hill, at the head of Main",
  today=T("MNCS younger grades & small businesses", "School & businesses", "Includes Diamond Custom Cabinetry at 125 N. Eighth. A working school: please view from the sidewalk."),
  script=[
   "This is the 1900 Building, on School Hill.",
   "Henderson's schools climbed this hill step by step. The first, a log school, stood in today's Bender Park in 1854 and 1855. In 1856 a schoolhouse went up in the grove across Sixth Street from St. Paul's. It doubled as the town hall, polling place and church. In 1867 a brick school was built, the first on School Hill. The first graduating class came in 1882. In 1889, women voted in a school election, and someone said, let the women decide. By 1899 the old school was called a disease germ breeder.",
   "So in 1900 Henderson built this building, for twelve thousand dollars, designed by a Mankato architect. It used two hundred thousand local bricks and Kasota stone trim, and it had modern heat and light. There were four classrooms, a high school with a lab and library, and a gym in the attic. One report boasted of the best equipped laboratories. The front faced town, with HIGH SCHOOL over the arch. The side facing the alley today was the back.",
   "A south wing came in 1938, and a glazed-tile addition with a sixty-five-foot smokestack in 1955. By 1972, four hundred sixty students crowded a building meant for three hundred sixty. Hilltop Elementary opened in 1974.",
   "In 1984, Closing The Gap moved upstairs. Some of its rent was paid in computer help. In 1987, Governor Perpich arrived by helicopter. In 1993 the building sold for twenty thousand dollars and became the Henderson Business Center. Today Minnesota New Country School's younger grades are here, with small businesses in the newer wings, including Diamond Custom Cabinetry.",
  ],
  nxt="Walk north on Eighth Street, past Fort Road, to the Veterans Memorial."),

 dict(slug="veterans-memorial", name="Veterans & Firefighters Memorial", addr="N. Eighth St, north of Fort Rd", where="On the bluff above town",
  today=T("Veterans & Firefighters Memorial", "Memorial, bench & view"),
  script=[
   "You're at the Veterans and Firefighters Memorial. Take a moment on the bench. This is one of the best views in town, especially at sunrise.",
   "A bird's-eye postcard from the 1940s was taken from about here, back when the road ran straight up to Eighth Street.",
   "Henderson has held Memorial Day since 1886, when the local Grand Army of the Republic post of Civil War veterans marched in dark blue with gold buttons. In 1928, Father Jansen, in his eighties, still walked the route. By 1931 the veterans' widows had taken their place. Since 1912, flowers have been placed on the river.",
   "Henderson veterans include John Gerken, who served in the Union Army; Lieutenant Didra, in the Civil War; and William Murray, who lost an arm in France in 1918 and went on to become a painter.",
   "This memorial also honors Henderson's volunteer firefighters, who have served the town since 1859.",
  ],
  nxt="Follow Fort Road up the hill to the Brown Monument and cemetery."),

 dict(slug="brown-monument", name="Joseph R. Brown Monument & Cemetery", addr="Fort Rd", where="Joseph R. Brown Cemetery, Fort Road",
  today=T("Joseph R. Brown State Monument", "Cemetery & monument"),
  script=[
   "This is the Joseph R. Brown Monument, Henderson's tribute to its founder.",
   "In 1820, a young Brown ran away from his apprenticeship, and the notice for him described a talkative, pert boy who smoked cigars. He joined the Army and came to Fort Snelling. He helped write Minnesota's territorial laws, and the state constitution is said to be in his handwriting. He founded Henderson in 1852, started the Henderson Democrat newspaper in 1856, and built a mill and a steamboat, the Montello. An 1882 history of the valley said Brown furnished the brains and laid the plans to which other men worked.",
   "Fort Road was the only natural wagon route up the bluff, and wagon trains climbed it on the way to Fort Ridgely.",
   "Brown set aside this cemetery in 1852. He died in New York in November of 1870. After a Masonic funeral, a special train from St. Paul brought him home, and he was buried here. The cemetery was renamed for him. But for years there was not even a tombstone. In 1909 State Senator Albert Poehler secured a thousand dollars, and this thirty-two-foot monument was dedicated on September 27th, 1910, unveiled by Brown's great-granddaughter. Lights were strung on it for the dedication, and since 1964 a light on a timer has come on with the city streetlights.",
   "Brown's wife, Susan, died in 1904. She is buried at St. Mary's, near the Old Agency, by Sisseton, South Dakota.",
   "Look for other stones too: Henry Poehler; the Kempff angel, which was scrubbed every year before Memorial Day until 1929; and Louisa Wiedenbaum, born around 1782. In 1987 Ray Oldenburg gave the hillside to the cemetery.",
  ],
  nxt="That's the end of Beyond Main Street. Head back down to Main, or start the Historic Homes walk."),
]
