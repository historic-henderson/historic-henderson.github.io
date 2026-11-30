# Henderson walking tour v3 — Main Street, part 1 (east end to Fifth Street).
# Built from the APPROVED lines in research_notes.md. Audio = history only;
# the "today" card holds current tenants so it can change without new audio.

def T(name, kind, blurb="", phone=""):
    return dict(name=name, kind=kind, blurb=blurb, phone=phone)

MAIN1 = [
 dict(slug="river-levee", name="The River, the Ferry, the Railroad & the Bridge", addr="Main St (Hwy 19) at the Minnesota River",
  maplabel="Hwy 19 bridge, Henderson MN", built="1852 on", where="East end of town, by the bridge and levee",
  today=T("Minnesota River levee", "Walking path & river views", "Walk the top of the levee for views of the river. Stay off flooded roads in high water."),
  script=[
   "Welcome to the first stop on Henderson's Main Street, here at the river, where the whole story starts. This stop is a short timeline of how people got to Henderson, and how Henderson got to the rest of the world.",
   "In 1852, Joseph R. Brown laid out a town on this bend of the Minnesota River. In November of 1852, the first house went up on the riverbank. One of the men who built it later remembered that it was covered with hay for want of other material, and not one single nail was to be found in the whole house. By 1853 there were still only four buildings, and two families shared one cabin, split down the middle by nothing more than a hanging sheet.",
   "The river was the highway. Steamboats brought settlers, supplies and the mail. Henderson's first postmaster, Charles Blair, is said to have carried the letters tucked under his hat until he found the person they were meant for. In May of 1856 the boats were unloading cargo here week after week, and old-timers had a saying: the higher the river, the better the business.",
   "Before there was a bridge, there was a ferry. At one point two ferry companies competed so fiercely that the newspaper reported a war to the knife between them. E. B. Haney ran the ferry for years. In 1877, while the bridge was being built, the paper joked that Haney's ferry boat got mad about the new bridge and went down to see what was up.",
   "The railroad never quite reached Main Street. By 1867 the line ran through East Henderson, across the river. A grain elevator went up there in 1871, a telegraph office in 1872, and by 1874 you could ride to St. Paul in about three hours. But in 1881 a new line bypassed Henderson entirely. The East Henderson depot became the gathering place for loafers waiting on the train, and in 1909 it even got a ladies' waiting room. A horse-drawn bus, and later a motor bus, carried passengers between the depot and town. Passenger service ended in 1959, and the depot was torn down in 1964.",
   "The first bridge opened in 1877, ending more than twenty years of ferry service. A few months later, in February of 1878, Haney himself was arrested and fined five dollars for driving his team faster than a walk on the new bridge. In 1920, spring ice took out part of the bridge, and liveryman George Berla rigged an overhead cable to carry mail, express and passengers across. New bridges followed in 1931 and 1987. Most recently, Highway 93 was raised above flood level and reopened on July 21st, 2026.",
   "Living by the river has always meant living with floods. After the floods of 1965 and 1969, some houses on the low ground were moved up the hill. The levee beside you was built in 1990, right over the site of Mattei's old brickyard, where many of Main Street's bricks were made. In June of 1993 the river rose again, right during Sauerkraut Days. More than a hundred volunteers sandbagged, the paper's headline read Come Hell or High Water, It's Sauerkraut Days, and the levee held.",
   "One more river tradition. Since 1912, Henderson's Memorial Day observance has included placing flowers on the river.",
  ],
  nxt="Walk west on Main Street, away from the river, to the school on the north side at 210 Main."),

 dict(slug="210-main", name="Minnesota New Country School", addr="210 Main St", built="1998", where="North side of Main, near the bridge",
  today=T("Minnesota New Country School", "Public charter school", "A working school. Please enjoy it from the sidewalk during school hours."),
  script=[
   "You're at Minnesota New Country School, at 210 Main.",
   "This public charter school started in Le Sueur and moved to a brand-new building here in 1998. Instead of traditional classes, students learn through projects they design themselves. In 1995, students on a field trip found deformed frogs at a nearby farm pond. Their discovery drew scientists and news crews from around the country.",
   "Long before the school, this end of Main Street had its own big dream. In 1919, Henderson boosters opened two factories near here, on the north side of Main close to the bridge: a buckram factory, making the stiff cloth used in hats and bookbinding, and a casket factory, in a wing along Third Street. The town's rallying cry was Forward, Henderson! The first casket was finished in April of 1920. By October of that same year, the venture had failed.",
   "Later, from 1937 to 1983, O'Neill's Standard station stood on this stretch. Inside, Dorothy Bender built many of her famous Sauerkraut Days parade floats. And just before the bridge, on the south side, the Riverside Drive-In opened in 1956. One old photo shows it standing in floodwater.",
  ],
  nxt="Continue west on Main to the bank at 239 Main."),

 dict(slug="239-main", name="First State Bank", addr="239 Main St", built="", where="South side of Main, east end",
  today=T("First State Bank of Le Center, Henderson branch", "Community bank"),
  script=[
   "This is First State Bank, at 239 Main.",
   "First State Bank of Le Center was founded in 1902, and it has had a Henderson branch here since 1999.",
   "Banking on Main Street goes back much further, though. Henderson's first bank opened in January of 1875, in the brick building on the corner of Main and Fifth. You'll meet it, and the bank robbery stories that go with it, a few blocks ahead.",
   "From here, look west. That's where the real brick blocks of Henderson's historic district begin. Keep walking toward them.",
  ],
  nxt="Walk west to Main and Third. Stop 4 is on the north side, at 302 Main."),

 dict(slug="302-main", name="Main & Third: Store, Courthouse, Garage", addr="302 Main St", built="", where="North side, corner of Main & Third",
  today=T("Wingnut Welding & Repair", "Welding & repair shop", "A working shop. Enjoy it from the sidewalk.", "612-226-8791"),
  script=[
   "You're at the corner of Main and Third, at 302 Main. This corner has had more lives than almost any spot in town.",
   "In 1857, Henry Poehler built a store here, with a hall upstairs for meetings and dances. When Henderson was the county seat, Sibley County used this old store as its courthouse, from 1871 until 1879, when the new brick courthouse was finished up the street.",
   "Later, the building became the Altnow wheelwright shop, where wagon wheels were made and repaired. It was torn down in January of 1940.",
   "That same year, a Mobil gas station went up on the corner. It became Wieland Implement, selling Oliver tractors, and then Wieland's Garage, under a Mobil flying-horse sign.",
   "Today it's Wingnut Welding and Repair, which moved here from 529 Main. Look at the roofline, and you can see a peaked roof built right over the old flat one. Keep an eye out for antique machinery around the shop.",
  ],
  nxt="Cross to the south side of Main to the fitness center at 305 Main."),

 dict(slug="305-main", name="Hotel Row", addr="305 Main St", built="2006", where="South side of Main, between Third & Fourth",
  today=T("Jessenland Health & Fitness", "Fitness center"),
  script=[
   "This is 305 Main, home of a modern fitness center. But in the 1800s, this stretch of Main Street was hotel row.",
   "In 1877 the Union House stood on this stretch, with twenty-six rooms. Its porch was the place to argue politics, and when the dinner bell rang there was a rush for the dining room. In March of 1883 a fire swept the block and destroyed the hotel.",
   "Later came the Bosel House, which advertised itself as a homelike hotel. It turned out to be Henderson's last hotel, and it was torn down in 1973.",
   "After that, the Buesing family's house stood here. It came with a 1950s bomb shelter, a reminder of Cold War worries even in a small river town. A car wash followed in 1979, and in 2006, this fitness center.",
  ],
  nxt="Walk a few steps west to the shirt shop at 307 Main."),

 dict(slug="307-main", name="Evolution Shirts & the Masonic Hall", addr="307 Main St", built="", where="South side of Main, between Third & Fourth",
  today=T("Evolution Shirts", "Screen printing & embroidery", "Custom shirts, jackets, banners and more.", "507-248-3133"),
  script=[
   "You're at Evolution Shirts, at 307 Main.",
   "This business is a true Main Street success story. It started in a garage in 2005, moved twice as it grew, and finally bought this building. Today it does screen printing and embroidery for teams, schools and businesses across the region.",
   "Now look next door, to 315 Main. That's the Masonic Hall, built in 1883 for about nineteen hundred and fifty dollars. The local Masons held their first meeting here on November 24th, 1883. Look for the plaque, which gives the year twice, once as A.D. 1883 and once as the Masonic year 5883, along with the lodge number, 80.",
   "Look up at the brick second story, with its arched windows, keystones and cornice. The ground floor is covered in stucco now. Over the years, that ground floor held the post office, starting in 1889, then a doctor's office, and later a radio shop. The Masons sold the building in 1987 and gave the proceeds to the museum and to the Brown River Center. The hall is privately owned today.",
  ],
  nxt="Continue west to the southwest corner of Main and Fourth, at 401 Main."),

 dict(slug="401-main", name="Steckman Brothers Corner", addr="401 Main St", built="1920", where="South side, SW corner of Main & Fourth",
  today=T("Antiques & antique cars", "Privately owned", "Peek in the windows for antique cars and the Chalmers sign."),
  script=[
   "This is the southwest corner of Main and Fourth, at 401 Main.",
   "Early on, this corner held a land office, from 1859 to 1863, where settlers came to file claims. Then came a shoemaker, and in 1878, Bolink's drugstore. Later, the Didra building stood here, shaded by a big tree.",
   "The building you see went up in 1920, built by the Lindorff family. Bill Maeder's two horse teams hauled the rock for the basement. It sold International Harvester farm equipment.",
   "Across the street stood the town livery barn. E. B. Haney ran it after 1885, and by 1905 it kept forty horses. Then the automobile arrived. Autos showed up in 1913, a motor bus in 1914, and the last team of horses left in 1935. The barn was torn down in 1966.",
   "From 1947 to 1971, this was Steckman Brothers. They sold International Harvester equipment, Plymouth and DeSoto cars, and appliances, under the IH emblem sign. From 1936 to 1962, Henderson's Owl Parade started and ended right here on Fourth Street, beside the building. Its float was a giant papier-mâché owl, riding on a commandeered John Deere.",
   "Since 1972, the building has been home to antiques. Look through the windows for antique cars, and for a sign that reads Chalmers. Chalmers cars were sold just around the corner on South Fifth by the Henter Brothers, starting in 1914.",
  ],
  nxt="Walk a few steps west to 405 and 407 Main."),

 dict(slug="405-main", name="The Hensler Buildings", addr="405–407 Main St", built="1905 & 1927", where="South side of Main, between Fourth & Fifth",
  today=T("True Real Estate (405 Main)", "Real estate office"),
  script=[
   "You're at 405 and 407 Main, two buildings with one family story: the Henslers.",
   "In 1905, P. J. Hensler bought the Weis building at 407 for his furniture store and mortuary. In those days, the furniture maker was often the undertaker too. A fire in 1909 damaged the building, and it was repaired.",
   "In 1918 the Henslers bought a motor hearse for thirty-five hundred dollars. It was driven, as people said then, on high, by Margaret Hensler, who trained as an embalmer. By the 1930s she was a woman mortician, a rare thing in her day. A funeral-parlor addition came in 1929, and the family sold the business in 1945.",
   "Next door, at 405, Elroy Hensler built a fireproof cement-block garage in 1927. It had a car door right on Main Street and a gas pump at the curb. Elroy had started out with an electrical shop in the basement of 407, back in 1919. Over the years, 405 sold Paige cars and Shell and then Phillips 66 gas, housed an electrician, and later Meyer Auto Repair. Today it has a newer brick front.",
   "Henderson's newspaper, the Independent, worked out of 405 from 1948 to 1956, and out of 407 starting in 1956.",
  ],
  nxt="Cross to the north side of Main to the old Kipp Building at 408 Main."),

 dict(slug="408-main", name="The Kipp Building & the Old Post Office", addr="408 Main St", built="1860s (probably)", where="North side of Main, between Fourth & Fifth",
  today=T("Vacant", "Building currently empty"),
  script=[
   "This is the Kipp Building, at 408 Main. It probably dates from the 1860s, when it held the Kipp law office.",
   "In 1879, Bolink's drugstore moved in. Druggist Eleburtus Bolink promised to cheerfully attend to calls at night. Later, he took a six-month course in New York and came home a full-fledged M.D. In 1899, Dr. Duclos set up his office upstairs, and by 1902 he had an X-ray machine, remarkably modern for a small town.",
   "In May of 1905 the Henderson post office moved in. It stayed here until March of 1967, sixty-two years. Generations of Henderson families came through this door for their mail.",
   "Next door once stood M. M. Simmer's building, a photography studio and jewelry store. His ad urged, Come one! Come all! It was torn down in 1957, and a small telephone dial house took its place. The new dial system was switched on at six in the morning on October 1st, 1958, and you can still see the old phone company sign.",
   "From 1969 the Kipp Building held a barber shop, and from 1983, hair salons, including the Hair Gallery. Today it's vacant, waiting for its next chapter.",
  ],
  nxt="Cross back to the south side to the bank at 409 Main."),

 dict(slug="409-main", name="The Bank & the Barbershop", addr="409–413 Main St", built="1911 & 1950", where="South side of Main, between Fourth & Fifth",
  today=T("HomeTown Bank (409) · Nathan's Barber Shop (413)", "Community bank · barber, walk-ins welcome", "", "507-248-3216"),
  script=[
   "You're at 409 and 413 Main, home of a bank and a barbershop.",
   "In 1875, the Minkewitz store stood here. In 1906, when a bank was getting started in town, the money bags and ledgers were moved to temporary quarters in a wheelbarrow. In 1911, Anna Wentker built this building, with three storefronts.",
   "In 1931, part of it became Oldenburg's Last Chance, the last place to buy a beer if you were heading east out of town. The Oldenburg family's son, Ray Oldenburg, grew up in Henderson and became a sociologist. He coined the phrase third place, for the cafés, taverns and barbershops where a community gathers, and wrote about them in a 1989 book called The Great Good Place. Keep that idea in mind as you walk. This whole street is full of third places.",
   "The bank moved here from the corner of Main and Fifth in 1978. On March 5th, 1986, it was robbed. The robber was followed all the way to Belle Plaine, caught, and the money was found hidden in a woodpile. Today this is HomeTown Bank.",
   "Next door, 413 was built in 1950 by the Spence family. In 1963 a grain truck crashed into it. It later held a florist, and it has been a barbershop since 1976. Barbering here goes way back. In 1885, a barber named Fritz advertised shaving, hair cutting, and arrests. He was also the town policeman.",
  ],
  nxt="Continue west to the corner of Main and Fifth, to the stone-trimmed Wentker Building at 417 Main."),

 dict(slug="417-main", name="The Wentker Building", addr="417 Main St", built="1899", where="South side, SE corner of Main & Fifth",
  today=T("Schuette's Ice Cream Shoppe", "Old-fashioned soda fountain", "Cones, malts, shakes, sundaes, floats and phosphates.", "507-248-3177"),
  script=[
   "Welcome to the Wentker Building, at 417 Main, on the corner of Main and Fifth.",
   "A store had stood on this corner since 1860, until it burned in 1895. In 1897 Benedict Wentker bought the lot for eight hundred dollars and hired a Mankato builder, with a basement of Kasota stone. Sadly, Benedict died in 1899, before the building was finished.",
   "His widow, Anna Wentker, finished it, and ran the store herself, selling clothing and hats. Like many country stores, it took farm produce in exchange for goods. Anna's daughters carried on the business until 1928. Look up at the stone nameplate with the Wentker name.",
   "In 1935, Bender's drugstore moved in. Its roots go back to Blasing's soda fountain, which opened in 1896. In 1937 the drugstore gave away free goldfish, and in 1953 you could buy a Greyhound bus ticket here, a dollar thirty-five one way to the Twin Cities.",
   "Picture this intersection at Christmas in 1925. A big Christmas tree stood right in the middle of Main and Fifth, and lit up each evening. For the community sing that December, the paper announced that Santa would leave his reindeer at the edge of town and come in a Ford or Sleigh. Every child got a popcorn ball, and caroling around the tree is still a fond memory for longtime residents.",
   "The drugstore became Henderson Drug, then Toody's, and today, Schuette's Ice Cream Shoppe. People still remember thick malts and ten-cent Cokes at the fountain. Step inside, and keep the tradition going.",
  ],
  nxt="Cross Main Street to the north side, to Wagar's at 418 to 422 Main."),

 dict(slug="418-main", name="Keller House & Dempsey's", addr="418–422 Main St", built="1874 & 1885", where="North side, NE corner of Main & Fifth",
  today=T("Wagar's Grocery & Shell", "Grocery & gas", "Henderson's hometown grocery since 1981.", "507-248-3343"),
  script=[
   "You're at Wagar's, at 418 to 422 Main. These connected buildings were once a store, a hotel, and a saloon.",
   "Charles Keller built a store here in 1874. In 1885 he added the Keller House hotel. Some townspeople thought its fancy roofline was an unnecessary expense. The hotel opened on November 5th, 1885, with a grand ball and a supper at eleven at night. There was a piano in the parlor, meals for a quarter, and marble basins with running water. In July of 1886, the Ringling Brothers circus put up forty-five guests here. Later, as the Hoffman House, the hotel served three hundred fifty meals on the Fourth of July in 1891.",
   "In 1888 the store installed a cash carrier, a little system that zipped money and receipts on wires to a cashier. From 1904 to 1968, this was Dempsey's, a combined store and hotel. The Dempsey sisters had run a millinery, a hat shop, in 1889. Dempsey's bought its first truck in 1923 to carry produce to the Twin Cities, added rental food lockers in 1946, and shopping carts in 1947. A dentist worked upstairs from 1932 to 1952. And in 1889 the store gave away pressed-glass dishes that are now collectors' items.",
   "This is the only hotel building on Main Street that survives. Look for its many doors, seven of them, and the worn path of a century of customers.",
   "Next door, 418 began in 1876 as Grode's saloon, known as Gambrinus Headquarters, after the legendary king of beer. Grode liked to dress up in costume, and in 1878 the town's fire company was organized in his hall. In 1887 he took a temperance pledge, but by 1888 he was licensed again. It was later the Crystal Bar, a produce dealer with an expert plucker, and a Red Owl grocery from 1946 to 1969. In the 1990s it was June's Country Crafts. Wagar's has been here since 1981.",
  ],
  nxt="Cross Fifth Street to the long brick front at 500 Main, on the north side."),
]
