# Henderson walking tour v3 — Historic Homes. Full addresses printed; no current or
# recent owners' names; every private home asks visitors to view from the sidewalk.
from tour_data_main1 import T

SIDEWALK = "This is a private home, so please enjoy it from the sidewalk."

HOMES = [
 dict(slug="700-main", name="Poehler House / Sibley County Museum", addr="700 Main St", built="1884–85", where="West end of Main Street", private=False,
  today=T("Sibley County Historical Museum", "Museum, run by the Sibley County Historical Society", "Volunteer-run. Check hours or call ahead.", "507-248-3434"),
  script=[
   "Welcome to the Poehler House, home of the Sibley County Historical Museum, at 700 Main.",
   "August and Emilie Poehler built this house in 1884 for their family of six children, using local brick and millwork. It was one of the first homes around with central heating. That first winter, in December of 1884, the boiler burst. The family moved in in 1885, as soon as the carpets were laid.",
   "Count the six chimneys. Upstairs was a flush toilet, fed by a water tank in the attic. It was very likely the first home in the area so equipped. Inside, look for walnut and maple floors, a stenciled dining room, and the original shutters.",
   "Out on the lawn, find the stone hitching post. An 1885 photo shows someone posing on a velocipede, an early bicycle, in front of the house. In 1908 the Poehlers held a St. Patrick's party here. The family left in 1917.",
   "The Sibley County Historical Society bought the house in 1948 and opened the museum on Memorial Day, 1949. Henderson's library got its start in the east room, from 1949 to 1965.",
   "In the yard is the Didra cabin, built around 1858 in East Henderson. Its owner, Didra, was a clockmaker, butcher, Civil War lieutenant, postmaster and county auditor. The cabin served as a summer kitchen for more than a hundred years and was moved here in 1969. It's one of two log cabins you can see in Henderson. The other is Magdalena's House, at Allanson's Park.",
   "Inside the museum, look for the gold scale of the Manuel brothers, who struck it rich in the Black Hills; Cream Beer bottles and a Hepp crate; the old telephone switchboard; a Welch store ledger from 1870 that records one dog bought, for eight dollars; and a German cigar press.",
   "Across the street, at 629, once stood Joseph Brown's 1853 store. It's gone now, replaced by a newer home. Nearby was the Poehler Creamery of 1886, whose buttermaker won a gold medal. It sold buttermilk too, and closed in 1959.",
  ],
  nxt="Walk up Eighth Street to 104 North Eighth."),

 dict(slug="104-n-eighth", name="Hartman House", addr="104 N Eighth St", built="1875", where="Head of Main Street, on the bench", private=True,
  script=[
   "This is the Hartman House, at 104 North Eighth.",
   "Charles W. Hartman was a merchant and a former county auditor. In 1874 he bought five lots here, and in August of 1875 he began a two-story brick house, thirty by forty feet. The paper noted it stood on the bench at the head of Main Street, where it will command a view of Main Street. His wife, Henrietta, was a Poehler.",
   "Hartman left town in 1877, and his family stayed until 1883. In 1884 the house sold for two thousand dollars to Henrietta's sister, Mathilda, and her husband, Charles Comnick. A photo from about 1907 shows the parlor decorated for Christmas.",
   "In the 1890s the Tourist Club held a wooden-shoe progressive party here, with a Dutch lunch, under kerosene chandeliers. Electricity in those days ran only certain hours. Walter and Minnie Comnick lived on in the house, and plumbing was added when Walter fell ill. The house was sold in 1941 to the Haas family.",
   "This is also the house on the hill that a 1965 historian considered, and ruled out, as Joseph Brown's home. You'll hear how that mystery was solved at 317 South Fifth.",
   SIDEWALK,
  ],
  nxt="Next door, at 100 North Eighth, is the Lydia Rice House."),

 dict(slug="100-n-eighth", name="Lydia Rice House", addr="100 N Eighth St", built="1885", where="Head of Main Street", private=True,
  script=[
   "This is the Lydia Rice House, at 100 North Eighth.",
   "Lydia was the eldest daughter of Joseph R. and Susan Brown. Her first husband, Charles Blair, was the foreman of the crew that built the first house in Henderson in 1852, and the town's first postmaster, the one who carried the mail under his hat. He also ran a stage line in 1856 and supplied firewood to Brown's steamboat, the Montello.",
   "Lydia later married C. S. Rice, and she was widowed twice. In May of 1885, the paper reported that she had concluded to build a new residence on the hill near Charles Comnick's. This is that house, and it's still standing.",
   SIDEWALK,
  ],
  nxt="Walk to Sixth Street and north to 405 North Sixth."),

 dict(slug="405-n-sixth", name="Manuel House", addr="405 N Sixth St", built="1879", where="North Sixth Street, the old Frenchtown neighborhood", private=True,
  script=[
   "This is the Manuel House, at 405 North Sixth, built by a man who struck gold.",
   "Fred and Moses Manuel are credited with discovering the Homestake Mine at Lead, South Dakota, one of the richest gold mines in American history. In August of 1877, the paper reported that Fred Manuel brought home forty or fifty thousand dollars.",
   "In 1878 Fred married here, with a reception at Woolsey's Hall, and in 1879 he built this house, in the neighborhood then called Frenchtown. Look up at the mansard roof, in the French Empire style. The family moved in that August. But as one account put it, the restless miner did not stay long.",
   "Later owners included the O'Meara family; Pat Bray, a former sheriff who once chased the bank's runaway clerk all the way to Boston; the T. F. Welch family, in 1907; and the Wiest family. In the late 1980s the house was restored with care, keeping its original features.",
   "You can see the Manuel brothers' gold-nugget scale at the museum.",
   SIDEWALK,
  ],
  nxt="Walk south on Sixth Street to 212 North Sixth."),

 dict(slug="212-n-sixth", name="Henry Poehler Mansion", addr="212 N Sixth St", built="1860s; addition 1882", where="North Sixth Street, on the bluff", private=True,
  script=[
   "This is very likely the Henry Poehler mansion, at 212 North Sixth.",
   "In 1863, Henry Poehler's wife, Elizabeth, took title to this lot, and a brick house went up soon after. No papers survive to say exactly when. Henry added on in 1882, and a veranda came in 1885.",
   "By 1898 the house had been remodeled into a double dwelling. An ad that year offered it, with a good barn and eight lots, worth ten thousand dollars, for just two thousand. Adam Buck bought it in 1899.",
   "On January 3rd, 1901, a chimney fire gutted the house, leaving only the walls. It was going to be torn down. Instead, Elizabeth Wolf bought it and rebuilt, because the walls were still in excellent shape. In 1931 it was divided into four apartments.",
   "In 1984, Budd and Dolores Hagen, founders of Closing The Gap, began restoring it as a single home. They pulled up carpet and linoleum to find maple and walnut floors, and brought in woodwork from salvage yards. A fire in February of 1992 damaged three of its twenty-one rooms, and the Hagens said it gave them the opportunity to restore even more. They added a waterfall and gardens, because, as they said, they liked flowers and birds. In July of 1993, the house hosted a triple wedding.",
   SIDEWALK,
  ],
  nxt="Next door to the south is 208 North Sixth."),

 dict(slug="208-n-sixth", name="Thomas Welch House", addr="208 N Sixth St", built="1859", where="North Sixth Street, on the bluff", private=True,
  script=[
   "This is the Thomas Welch House, at 208 North Sixth.",
   "In 1859, banker Thomas Welch and his partner, John Kirkendall, built twin houses here, in what the paper called commanding situations on the bluff overlooking the town. Welch was born in Ireland and came to Henderson in 1853. He opened the bank at Main and Fifth in 1875, became a state senator, and served on the school board for twenty-five years.",
   "In 1873 Welch added a second story. His ledger, now at the museum, shows the plasterer was paid three dollars a day for nineteen days, and the painting bill came to four hundred forty-six dollars. After an 1885 remodel, it was called one of the finest residences in town.",
   "In 1901, Mayor Albert Poehler lived here. His early automobile made the horse barn obsolete, and around 1911 the barn was moved down the hill, toward Sixth and Market, and turned into a house. Dr. Traxler lived here from 1919.",
   "The Kirkendall twin is gone now. Kirkendall was a Canadian-born sheriff.",
   SIDEWALK,
  ],
  nxt="Next door, at 110 North Sixth, is the Fred Poehler house."),

 dict(slug="110-n-sixth", name="Fred Poehler / E. L. Welch House", addr="110 N Sixth St", built="1880", where="North Sixth Street, just above Main", private=True,
  script=[
   "This is 110 North Sixth, built in 1880 as the fine new brick residence of Fred Poehler Junior.",
   "In January of 1881, about a hundred people came for the housewarming and, as the paper put it, took possession of the mansion. Sadly, Fred died in 1882. His widow, Pauline, and their children stayed until 1889, when they moved to Minneapolis so the children could attend the university.",
   "E. L. Welch, son of the banker Thomas Welch, leased the house and later bought it. An early 1890s photo shows a carriage with white horses out front, and Thomas Welch standing on the sidewalk. When Thomas Welch died in 1893, he lay here, surrounded by what was called the largest and handsomest collection of flowers, before his funeral at the courthouse.",
   "From 1937 to 1941, Sadie Stelter ran a beauty shop here. One woman remembered her mother crying all the way home after seeing hair dryers in the old parlor. The house also hosted music recitals. In the 1960s antiques were sold from the home, and from 1979 it was the Victorian House antique shop.",
   SIDEWALK,
  ],
  nxt="Walk one block east to Fifth Street and north to 208 North Fifth."),

 dict(slug="208-n-fifth", name="Herrmann House", addr="208 N Fifth St", built="1888", where="North Fifth Street, across from the old sawmill", private=True,
  script=[
   "This is the Herrmann House, at 208 North Fifth.",
   "In July of 1888, Leopold Herrmann began building a house on Fifth Street opposite the saw mill. He built it before marrying Louisa Buck.",
   "The Herrmann sawmill ran from 1866 to 1927, on the land where the homes across the street, on the east side of the 200 block, stand today. In 1948, Lay Herrmann remarked that you'd never know the mill's office had stood there, though the lumber the old mill turned out was still around town. Kids chewed slippery elm gum and played on the sawdust piles, hickory chips were saved for smoking hams, and the sound of the saw rigs was the music of fall. In 1937, someone wrote that the town missed the sawmill's steam whistle.",
   "Lay Herrmann ran a machine shop that could fix anything from a watch to an automobile. He even made his own tools. The family added on in 1920 for fifteen hundred dollars, put in a furnace in 1925, and a sleeping porch in 1935. Later, the Herrmann girls, Minerva and Loretta, retired here.",
   SIDEWALK,
  ],
  nxt="Next door, at 204 North Fifth, is the old Cream Beer factory."),

 dict(slug="204-n-fifth", name="The Cream Beer Factory", addr="204 N Fifth St", built="1897", where="North Fifth Street, by the old market square", private=True,
  script=[
   "This spot, 204 North Fifth, is where Henderson made its famous Cream Beer.",
   "Henderson's pop-making goes back to 1859, the ginger pop age. By 1873 the town had the only pop factory in the Minnesota Valley. In May of 1886, Charles Harris began making Cream Beer, a temperance drink from an Eastern recipe, said to be the first in Minnesota. In 1888, John Hepp, known to everyone as Johnny Pop, took it over.",
   "In 1897 a twenty by thirty foot factory was built here, adjoining the market square. A 1994 local history reported that the factory still stood then, as a home.",
   "Cream Beer had its moments. In 1887 the paper asked, did Bott's team get drunk on cream beer? In 1896 an ad offered a five-hundred-dollar reward to anyone who could prove that Cream Beer was inferior to any like beverage in the state. In 1914, Frank Brahs hauled the biggest load ever to Arlington, fifty-five cases, with four horses to pull it up Fort Hill. And one man remembered Johnny Pop hopping on the bottling pad like a tap dancer.",
   "The factory closed in 1935. Legend says the recipe was buried with Johnny Pop. Another story says Aunt Gen burned it. Either way, people swore its flavor and zing were never equaled by Coca-Cola. You can see the bottles and a J. Hepp and Company crate at the museum.",
   SIDEWALK,
  ],
  nxt="Walk south to 111 North Fifth, the Gerken House."),

 dict(slug="111-n-fifth", name="Gerken House", addr="111 N Fifth St", built="1886", where="North Fifth Street, just above Main", private=True,
  script=[
   "This is the Gerken House, at 111 North Fifth, built in 1886 by John Gerken, of the Gerken Building on Main.",
   "In September of 1886, the newspaper editor, Elmer Dearth, gave readers a tour under the headline A BEAUTIFUL RESIDENCE. It had eight rooms, with closets and cupboards, a bay window to the south, and folding doors to the parlor that could be thrown open, making one large room. The woodwork was grained, there were four bedrooms with closets, and a full cellar with stone walls.",
   "The paper credited the builders by name: masonry by Hensler and Peltz, carpentry by Schulte and Krueger, and painting by Albert Iten of Le Sueur.",
   "Before 1915, Bart Lichttenegger, the clerk of court, lived here with his seven children, and his desk was strictly off-limits. In the 1940s through the 1960s, Henry and Rose Brandt replaced the windows and removed the folding doors. The woodwork was still beautiful and original then.",
   SIDEWALK,
  ],
  nxt="Walk east to Fourth Street, to 106 North Fourth."),

 dict(slug="106-n-fourth", name="Haney House & the Express Office", addr="106 N Fourth St", built="1881", where="North Fourth Street, just above Main", private=True,
  script=[
   "This is the Haney House, at 106 North Fourth.",
   "E. B. Haney was one of Henderson's busiest men. He ran a livery stable from 1865, the express office from 1874, and the ferry for more than twenty years, the one that got mad about the new bridge. He drove the depot bus and the hearse, and in 1878 he was fined five dollars for driving too fast on the new bridge. He sold out in 1900, after more than thirty-five years.",
   "In 1881 Haney built this house partly out of John Gerken's old wagon shop, moved onto a lot where a house had burned, with a brick addition. The red brick front you see is most likely that 1881 addition. Look for the round window in the gable, and the second-floor door above the entrance. It may date from the years the house was a duplex, starting in 1929.",
   "In December of 1890, Haney's old express office, the one in an 1880s parade photo, was moved next door and made into a home. It's likely the front of 110 North Fourth.",
   "In September of 1898, the Ladies Tourist Club was organized here, with thirty women present. Their progressive parties featured New England fashions, doughnuts and cider. In 1942, Chesty and Malinda Narr, who rented upstairs, bought the house with about twenty-five dollars in cash.",
   SIDEWALK,
  ],
  nxt="Cross Main and walk to 108 South Fourth."),

 dict(slug="108-s-fourth", name="The Old Drugstore House", addr="108 S Fourth St", built="1887; moved 1894", where="South Fourth Street, just below Main", private=True,
  script=[
   "This house, at 108 South Fourth, started life as a store on Main Street.",
   "It was a wooden store at 507 Main, and from 1887 it was Blasing's Drug Store, whose ads urged you to smoke the Nicollet cigar. In 1894 it was replaced by the brick building that still stands at 507.",
   "Instead of tearing it down, P. J. Hensler, the furniture dealer and undertaker, bought the building and moved it here. In December of 1894 the paper reported it was being remodeled into a dwelling house.",
   "An old photo shows Hensler's horse-drawn hearse in front of his home on South Fourth. Margaret Hensler, who later became one of the area's first women morticians, likely grew up here.",
   SIDEWALK,
  ],
  nxt="Walk one block east and south to 204 South Third."),

 dict(slug="204-s-third", name="Goebel Log House", addr="204 S Third St", built="1853–54", where="South Third Street", private=True,
  script=[
   "This is 204 South Third, and inside it may be the oldest building in Henderson.",
   "In 1853, the town had only four buildings: Brown's store, the Valley House, and two big cabins. The Goebel family shared one of those cabins with the Ayers family, divided by a hanging sheet. Henry Goebel Senior, Henderson's first shoemaker, built his own log house here in late 1853 or early 1854. His daughter Adel, later Mrs. Bolink, was born here in 1858.",
   "Over the years, the log house disappeared inside a larger home. Then, in 1981, after an upstairs fire, workers found the original oak logs, six by twelve inches. Below the old flood high-water marks, the mud-and-straw chinking had crumbled. Above them, it was still intact. The original cabin was sixteen by twenty-four feet, with a sleeping loft, and you could see ax marks and square nails.",
   "In 1994, the cabin's logs survived inside the home. It's possibly the oldest building in Henderson, with one rival: Joseph Brown's brick house on South Fifth.",
   SIDEWALK,
  ],
  nxt="Walk west to Fifth Street and south to 212 South Fifth."),

 dict(slug="212-s-fifth", name="Berla House", addr="212 S Fifth St", built="1901", where="South Fifth Street", private=True,
  script=[
   "This is the Berla House, at 212 South Fifth.",
   "George Berla ran a livery and express business for thirty-seven years. He sold his last team of horses in 1935 and retired in 1947. In 1920, when spring ice took out part of the bridge, he rigged an overhead cable that carried mail, express and passengers across. In 1918 the Berla brothers led a road crew beyond Church Hill, living in tents.",
   "In 1901 he built this house, twenty-four by twenty-four with an addition, which the paper called a commodious and cozy home. He married on October 23rd, 1901, and the couple moved in while it was still redolent of oil paint and varnish.",
   "The Berlas furnished it from P. J. Hensler's store. The bill survives: a bedroom suite for thirty dollars, a dozen chairs for twelve fifty, a rocker, a couch, a kitchen cabinet, thirty-nine yards of carpet, and fringed curtains. The total came to one hundred eighty-nine dollars and twenty-six cents, marked received payment in full. A photo shows the couple with baby Verna. Off the alley behind stood the Berla icehouse.",
   SIDEWALK,
  ],
  nxt="Continue south to 317 South Fifth."),

 dict(slug="317-s-fifth", name="The Search for J. R. Brown's House", addr="317 S Fifth St", built="c. 1855", where="South Fifth Street, near Allanson's Park", private=True,
  script=[
   "Henderson's founder, Joseph R. Brown, built a town, but for over a century nobody was sure which house was his. In 1965, historian Roger Kennedy treated it as a detective story, and you can follow his clues.",
   "Suspect number one was a two-story Greek Revival house a few doors south of Main Street. Brown's daughter, Mrs. John Allanson, had lived there, so people assumed it was his. But the deeds showed the Allansons bought it from the Poehler family in 1881. Not Brown's.",
   "Suspect number two was a handsome brick house on the hill overlooking the town. It looked like a founder's home, but it was built by the Hartmans. Case closed again.",
   "The answer was this small brick house, at 317 South Fifth. It has a steep roof and tall Gothic Revival windows, and it was built with soft, sun-dried brick and locally milled maple and oak. A Poehler recalled Brown building a red brick house here about 1855, and an 1863 legal paper for the property carries the names of both Joseph and his wife, Susan, a sign it was their home. It may be one of the oldest brick buildings in Henderson.",
   SIDEWALK,
  ],
  nxt="That's the end of the Historic Homes. Allanson's Park is just down the street."),
]
