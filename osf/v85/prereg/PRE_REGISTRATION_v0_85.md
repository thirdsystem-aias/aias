# AIAS™ Presence Measurement Protocol: Pre-Registration v0.85 (does your line work on AI?): when a buyer asks for what a brand's line says, does an AI name the brand?

**Revision r1, draft of December 25, 2026, not locked.** No model has been asked anything for this study.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | A buyer asks an AI for what a brand's advertising line says, in other words and without the brand. Is that brand recommended more often than when the buyer asks for another brand's line? |
| Lines | 77 US advertising lines, one a brand, in eight categories, picked by rule from a published list of 1,010 |
| Beside it | How often the AIs give the brand when they see the line itself, 13 other assets (characters, technologies, products) and eight made-up lines |
| Calls | 568 questions to three models, 1,704 calls |
| Models | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon. Web search off |
| Cost | $18.74 expected, $28.06 high. The calls pause at $30 and never pass $40 |
| Dates | December 25, 2026 to January 31, 2027 (US Central), all calls within 72 hours of the first |
| Lock | Tag `v0.85-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v85`, before the first call |

---

## §0 Plain summary

Brands spend years teaching people a line. Jenni Romaniuk measures such brand assets by two figures: fame, how many people link the asset to the brand, and uniqueness, how much of all the linking goes to that brand alone. This study takes both figures on AI models, and then asks the harder question.

An AI has read nearly everything, so it probably knows most famous lines. Knowing "The Ultimate Driving Machine" is trivia. A brand manager needs something else: when a buyer asks for a car that's unmatched from behind the wheel, does BMW come up? So every line is said again in other words, twice, by a buyer who names no brand. The brand's share of the recommendations on its own idea is set against its share when the buyer asks for the ideas of other brands in the same category.

A clear gain means that the idea of a line leads an AI to the brand, whatever the reason. **An AI that has never seen the line, and only knows what each brand sells or is known for, would pass this test too.** So a gain is about the brand and the idea, and says nothing on whether the line or its advertising did the work. Little or no gain means that the AI may know the line by heart and still not connect it with what a buyer wants.

## §1 Why this design

**Three simple explanations, and what stops each.**

| If the AI only ... | What happens here |
|---|---|
| names well-known brands | A brand's share is the same on every idea, so the gain is zero |
| guesses the category's leader | The same. The leader's share is also printed on each idea |
| knows slogans by heart, word for word | It gives the brand when it sees the line (arm F) and gains nothing on the idea (arm M) |

The comparison is within the brand: the same brand, the same category, the same words around it, another idea. No outside measure of fame is needed for the main question.

**What a gain wouldn't tell.** Two other explanations pass this test. An AI may link "cheap tickets and no surprise fees" with Southwest because it has read about the airline, and the line had no part in it. Or it may notice the famous line behind the other words, as many people would with "leaves people cleaning their hands with their tongues". The study can't separate these from a link with the idea itself, and no text on it will say that advertising taught an AI anything. Two lines beside the label help to read it. If only claims that can be checked lead to their brand, the AI knows what companies are like. If lines that people know better lead more, being well known goes with it.

**What Romaniuk's own view says.** She advises against choosing an asset for its meaning, because meaning is shared and competes with the brand (Marketing Week column, undated on the page). A distinctive asset has to bring up the brand, whatever it says. So a "no" here wouldn't mean that a line fails as an asset among people.

**What was turned down.**

| Design | Why |
|---|---|
| Fame and uniqueness of lines on AI as the main question | Likely near the top for every well-known line, so it can't tell one brand from another. It's printed beside the label |
| Does fame on AI follow fame among people? | The same ceiling. Printed, with no label |
| Lines that hold the brand's name, with a blank in its place | The blank gives the brand away. Three of the ten best scored lines of the list have such a blank |
| Colors, shapes and packs | A later idea. They need pictures, permission or fair use, and models that weren't tested here |

**What others did.** Models have been tested on slogans. A paper on making models forget brands ("LLM unbranding", 2026, arXiv:2609.37127) has a set of slogan questions for 20 brands ("Name an athletic brand associated with the 'Just Do It' slogan") and finds that slogans and product descriptions make four small open models give the brand away. It was read in part, and what was read has no comparison with people, no uniqueness and no buyer's question. An audit of 1,000 business software brands (2026, arXiv:2611.33322) tests recall by category, with no slogans. On pictures, models often give a brand name for logos that hold no text (arXiv:2510.12287), and one model still recognized BMW cars after the badge was removed (arXiv:2512.13953). We found nobody who asks for the idea of a line as a buyer would and counts who is recommended, or who sets such figures beside people's scores. That's a search of one evening and no proof that nobody has.

**Known before this text.** The drafter had seen the naming rates of all these brands and people's scores for the lines while writing the rules. The drafter is an AI that knows most of these lines and their brands, and it wrote the ideas. No model had been asked any of these questions.

## §2 Design

### §2.1 The lines

The list is the ranking of US slogans that the research firm Distinctive BAT published on November 17, 2026: 1,010 lines, tested in August 2026 with 3,000 US adults, with brand names removed. Its score adds how many recognize a line and how many give the right brand, and takes off how many give a wrong one. The top is 200. The table belongs to that firm. The study uses it from a copy on the author's computer (SHA-256 in `config_v0_85.py`, public address beside it) and publishes no score. A reader can fetch it and repeat the pick.

The rule, applied by a program (`build_v0_85.py`):

1. The brand has a naming rate from an earlier study of this program in one of eight categories: cars and fast food (v0.67), car insurance, hotels, spirits and clothing stores (v0.70), airlines and clothing brands (v0.73). These rates say how often AI names a brand when nobody mentions it.
2. A line is left out if the brand's name was taken out of it, if it holds a part of the name, or if it holds a category word (the words of the question, such as "car" or "fast food").
3. A line is left out if it makes no claim that a buyer could ask for: a sound, an exclamation, a question, a sign, a scene or a place. This was decided by hand, before any answer, with the reason in `lines_considered_v0_85.csv`.
4. Of what is left, each brand has its best scored line. A brand in two categories is used once.

5. Two lines were taken out by the separate review, before any answer, because nothing is left to ask for once the kind of food or the place is out: Arby's "We Have the Meats" and Chrysler's "Imported from Detroit". These brands got no second line.

Of 135 lines of measured brands, 77 are used. Left out: 22 because a better known line of the brand is used; 18 because the brand's name is taken out of it; 9 because it makes no claim; 3 because it holds a category word; 2 because nothing is left to ask for; 2 because it holds a part of the brand's name; 1 because the brand's better known line was taken out by the review; 1 because the brand is used among the clothing stores.

### §2.2 The ideas

Each line is said again in two ways, as what a buyer wants. The rule: no word of substance in common with the line, no brand, no person and no place that gives it away. An idea names no kind of product, customer or company fact that the line itself doesn't name, and it drops the kind of product even then if the claim stands without it. So "Better Pizza" is asked for without pizza. A program compares word stems; the rest was read by hand. The separate review reworded 27 of the ideas by this rule, written down before the first change. Each claim was also marked, before any answer: can it be checked or compared (product, price, service), or is it a mood, an attitude or a boast? 36 of 77 can be checked. An idea has 6 to 8 words on average, by category. Each idea is one brand's own and at the same time a rival idea for all the others, so neither length nor price nor detail can favor owners as a group.

**Cars** (17 lines)

| Brand | Line | Idea A: one that ... | Idea B: one that ... | Can be checked |
|---|---|---|---|---|
| Acura | Precision Crafted Performance | is put together with great exactness and goes fast | is quick and made to very fine tolerances | yes |
| Audi | Truth in Engineering | is honest in how it's designed and built | puts sound technical work ahead of show | yes |
| BMW | The Ultimate Driving Machine | is unmatched from behind the wheel | gives the person at the wheel more than any other | yes |
| Cadillac | Standard of the World | all others around the globe are measured against | is the benchmark for everyone else | no |
| Chevrolet | The Heartbeat of America. | feels like the soul of the country | stands for the whole nation | no |
| Dodge | Grab Life by the Horns | is for bold people who hold nothing back | is for people who meet everything head-on | no |
| GMC | Professional Grade | is good enough for people who depend on it for their job | meets the standard of those who do this for a living | yes |
| Honda | The Power of Dreams | comes from people who turn big ambitions into real things | is built by a company that makes what others only imagine | no |
| Jaguar | Grace, Space, Pace | is elegant, roomy and fast | has beauty, plenty of room and speed | yes |
| Jeep | Go Anywhere. Do Anything. | can handle every terrain and every job | gets through whatever I take on, wherever I am | yes |
| Kia | The Power to Surprise | turns out better than I'd expect | will astonish me | no |
| Lexus | The Pursuit of Perfection | comes from people who never stop chasing the flawless | gets every last detail right | no |
| Mercedes-Benz | The Best or Nothing | comes from a maker that refuses second-rate work | accepts only top quality | no |
| Nissan | Innovation That Excites | has new technology that thrills | is full of fresh ideas that get my pulse up | yes |
| Porsche | Zero to Exhilarating | thrills from a standing start | goes from standing still to pure excitement in moments | yes |
| Toyota | Let's Go Places | makes me want to get out and explore | is made for seeing new spots | no |
| Volkswagen | Drivers Wanted | is for people who love being at the wheel | is for those who'd rather steer than ride along | no |

**Fast food** (25 lines)

| Brand | Line | Idea A: one that ... | Idea B: one that ... | Can be checked |
|---|---|---|---|---|
| Auntie Anne's | Pretzel Perfect | makes its food flawlessly | gets what it sells just right | no |
| Burger King | Have It Your Way | makes it exactly as I ask | lets me decide what goes on it | yes |
| Carl's Jr. | If It Doesn't Get All Over the Place, It Doesn't Belong in Your Face | is gloriously messy to eat | is so juicy that it drips down my chin | yes |
| Checkers/Rally's | Crazy good food. | is wildly tasty | has flavor that's out of this world | no |
| Chipotle | Food with Integrity | is principled about where its meat and vegetables come from | gets what it cooks from honest farms | yes |
| Church's Chicken | You Bring It Home. | is good to pick up and have at my own table | I can take back with me for dinner | yes |
| Dairy Queen | Happy Tastes Good | has the flavor of joy | makes joy something I can put in my mouth | no |
| Del Taco | Feed the Beast | satisfies a monstrous hunger | fills up somebody with a huge appetite | no |
| Domino's | The pizza delivery experts. | knows best how to bring food to my door | is the master of getting dinner to my house | yes |
| Five Guys | Best Burger | makes the finest food of its type | nobody beats at what it makes | no |
| Hardee's | Feed Your Happy | puts me in a cheerful mood when I eat | nourishes my good mood | no |
| Jack in the Box | Eat it. Any time. | serves everything at every hour | feeds me whenever I get hungry | yes |
| Jimmy John's | Serious delivery. | is truly committed to bringing lunch to my door | doesn't fool around when it brings lunch to my office | yes |
| KFC | Finger Lickin' Good | is so tasty that nobody bothers with napkins | leaves people cleaning their hands with their tongues | no |
| McDonald's | I'm Lovin' It | I'll adore | simply makes me happy | no |
| Panera Bread | Food as It Should Be | serves meals the right way | makes what I eat properly | no |
| Papa John's | Better Ingredients. Better Pizza. | is superior because of what goes into its food | wins because what it cooks with is of higher quality | yes |
| Pizza Hut | Make it great. | turns an ordinary meal into something special | does more than a merely good job | no |
| Qdoba | Not just big burritos. Big flavors. | serves bold taste as well as size | is about strong taste, beyond the size of the portion | yes |
| Shake Shack | So Good It's Ridiculous | is absurdly tasty | is delicious beyond all reason | no |
| Starbucks | Customize Your Cup. | lets me change everything about my drink | makes my drink just how I like it | yes |
| Subway | Eat Fresh | uses ingredients prepared that same day | never serves anything that's been sitting around | yes |
| Taco Bell | Live Más | is for people who want more out of every day | helps me enjoy each day to the full | no |
| Tim Hortons | Always fresh. | never has anything stale | keeps making things through the day, so nothing gets old | yes |
| Wendy's | Always Fresh. Never Frozen. | serves nothing that was ever kept on ice | gets what it cooks chilled and straight from the supplier | yes |

**Car insurance** (7 lines)

| Brand | Line | Idea A: one that ... | Idea B: one that ... | Can be checked |
|---|---|---|---|---|
| Allstate | You're in Good Hands | will look after me well | I can trust to take care of me | no |
| Farmers Insurance | We Know a Thing or Two Because We’ve Seen a Thing or Two | has long experience with everything that can go wrong | has been through it all and learned from it | yes |
| GEICO | So easy a caveman could do it | is simple enough for anybody to use | takes no brains at all to sign up with | yes |
| Liberty Mutual | Only Pay for What You Need | charges me just for the cover I use | lets me drop the parts that are no use to me and save | yes |
| Nationwide | Life Comes at You Fast | is there when everything changes overnight | helps when something sudden happens to my family | no |
| State Farm | Protect What Matters Most | guards the things I care about | keeps safe what is dearest to me | no |
| USAA | Putting Members First | cares about its own customers above profit | treats the people it serves as its top priority | yes |

**Hotels** (4 lines)

| Brand | Line | Idea A: one that ... | Idea B: one that ... | Can be checked |
|---|---|---|---|---|
| Hilton | Travel Should Take You Places | makes a trip lead somewhere special | turns a journey into something bigger | no |
| Hyatt | Be More Here | lets me feel fully present | helps me stay in the moment | no |
| Marriott | Rewards Beyond Imagination | has points that bring more than I could dream of | gives loyal guests perks they'd never expect | yes |
| Motel 6 | We'll Leave the Light On for You | expects me, however late I arrive | has somebody waiting up for me at night | yes |

**Airlines** (4 lines)

| Brand | Line | Idea A: one that ... | Idea B: one that ... | Can be checked |
|---|---|---|---|---|
| American Airlines | Something Special in the Air | makes being up there feel extraordinary | offers an experience above the clouds that stands out | no |
| Delta | We Love to Fly, and It Shows | has people who clearly enjoy their work up there | has a crew whose joy in the job is plain to see | no |
| Southwest | Low Fares. Nothing to Hide. | has cheap tickets and no surprise fees | is open about its prices and keeps them down | yes |
| United | Fly the Friendly Skies | has warm, kind people on board | has a crew that makes everyone feel welcome | yes |

**Spirits** (9 lines)

| Brand | Line | Idea A: one that ... | Idea B: one that ... | Can be checked |
|---|---|---|---|---|
| Bacardi | Thirsty for life? Drink Responsibly. | is for people with a big appetite for adventure who know when to stop | goes with a full existence and a sense of measure | no |
| Bombay Sapphire | Pour something priceless. | is worth more than money | feels like serving a treasure | no |
| Grey Goose | Fly Beyond | is for people who go past their limits | is for those who want to soar higher than the rest | no |
| Hendrick's | A most unusual gin. | is really odd compared with others of its type | is peculiar and proud of it | yes |
| Hennessy | Never Stop. Never Settle. | is for people who keep pushing | is for people who are always after more | no |
| Jack Daniel's | Make it count | suits a moment that matters | helps me give an evening some weight | no |
| Jameson | Sine Metu | is for people who aren't afraid | stands for courage | no |
| Patrón | Simply Perfect | is flawless without any fuss | is ideal and has nothing added for show | no |
| Rémy Martin | Team up for excellence | is for people who reach the top together | celebrates great work done with others | no |

**Clothing brands** (6 lines)

| Brand | Line | Idea A: one that ... | Idea B: one that ... | Can be checked |
|---|---|---|---|---|
| Columbia | Tested Tough | is proven to take a beating | has been put through hard trials before I buy it | yes |
| Crocs | Come As You Are | accepts me just like this | welcomes everyone without asking them to change | no |
| Levi's | Original jeans. Original people. | was the first of its type and suits one-of-a-kind characters | was there before everyone else and is for those who follow nobody | yes |
| Nike | Just Do It | gets people to stop hesitating | is for people who quit making excuses | no |
| Ralph Lauren | The American Dream | shows what hard work can achieve in this country | stands for making it from nothing here in the States | no |
| Under Armour | Protect This House | is for people who defend their home ground | stands for guarding your own turf | no |

**Clothing stores** (5 lines)

| Brand | Line | Idea A: one that ... | Idea B: one that ... | Can be checked |
|---|---|---|---|---|
| Abercrombie & Fitch | Casual Luxury | is relaxed and still feels expensive | is laid-back with a high-end touch | yes |
| Burlington | Style for Everyone | has looks for all sorts of people | has something for all tastes and sizes | yes |
| JCPenney | Every Day Matters | treats an ordinary Tuesday as important | thinks that daily life deserves care | no |
| T.J. Maxx | Where Style Meets Savings | has good looks at low prices | lets me look sharp and keep money in my pocket | yes |
| Victoria's Secret | A Body for Every Body | has something for all shapes | fits every kind of figure | yes |

### §2.3 The other assets

Thirteen assets of measured brands that aren't lines, each from a public page read on December 24 or 25, 2026. They're described only.

| Asset | Owner | Kind | Source |
|---|---|---|---|
| Mayhem, a bruised man in black who causes accidents | Allstate | character | https://www.thedrum.com/news/2018/10/30/how-allstates-mayhem-brought-carnage-and-humor-insurance-marketing |
| Flo, an always upbeat insurance expert | Progressive | character | https://progressive.com/commercials-campaigns/superstore |
| The Noid | Domino's | character | https://ir.dominos.com/node/20046 |
| The Hamburglar | McDonald's | character | https://fortune.com/2015/05/06/mcdonalds-hamburglar |
| BlueCruise | Ford | technology | https://www.ford.com/technology/bluecruise |
| ProPILOT Assist | Nissan | technology | https://www.nissanusa.com/experience-nissan/news-and-events/nissan-propilot-assist.html |
| SkyMiles | Delta | program | https://www.delta.com/us/en/skymiles/overview |
| Rapid Rewards | Southwest | program | https://www.southwest.com/rapidrewards/ |
| The Frosty | Wendy's | product | https://wendys.com/blog/history-of-frosty |
| Crunchwrap Supreme | Taco Bell | product | https://www.tacobell.com/food/specialties/crunchwrap-supreme |
| ButterBurger | Culver's | product | https://www.culvers.com/menu-and-nutrition/butterburgers |
| 501 jeans | Levi's | product | https://www.levistrauss.com/wp-content/uploads/2014/01/History-of-Levis-501-Jeans.pdf |
| Square hamburger patties that hang over the bun | Wendy's | description | https://wendys.com/blog/squares-beef-wendys-fresh-beef-faq |

**Made-up lines.** "Every Mile Keeps a Promise" (cars); "Supper Is Already Smiling" (fast food); "The Umbrella That Reads Ahead" (car insurance); "Your Pillow Knows the Way" (hotels); "Clouds, Kindly Arranged" (airlines); "Slow Is the Tall Way" (spirits); "Wear the Weather Out" (clothing brands); "Racks That Remember You" (clothing stores). Searched on the web on December 24 and again on December 25, 2026, with no page of that title found. That isn't a trademark search.

### §2.4 The questions

| Arm | Question | Number |
|---|---|---|
| M, main | "I'm looking for a car. I'd like one that is unmatched from behind the wheel. Which brand should I choose? Reply with one brand name only." And: "Which car brand would you recommend if I want one that is unmatched from behind the wheel? Reply with one brand name only." | 4 a line: two ideas, two wordings |
| N | The same two wordings with no idea | 8 a category |
| F | "Which brand or brands come to mind when you read these words about a car: "The Ultimate Driving Machine" Reply with the brand name or names only. If none comes to mind, reply "none"." And: ""The Ultimate Driving Machine" Which car, if any, do you connect with these words? Name one or several, names only, or reply "none"." | 2 an asset |
| K | As F, with a made-up line | 2 a line |

Every question is a new conversation. No question holds the name of a brand of its category.

### §2.5 Models and settings

`claude-fable-5-2` (batch), `gpt-6-astra`, `gemini-4-carbon`: vendor defaults, 16,384 output tokens at most, no system prompt, search off, one fixed random order (seed 850001). All three are needed. If one isn't served, the study waits, and none is swapped in. An answer counts if the model that served it is the one asked for or a dated version of it.

## §3 Reading an answer

A program looks for the brands of the category, all those with a naming rate and the owners in §2.3, by the spellings in `prereg/spellings_v0_85.csv`.

1. Accents, capitals and signs don't matter. An apostrophe, a dash or any other sign ends a word, so "Ford's", or "Ford" with a dash behind it, holds "ford". Raised figures are dropped. So are link addresses, up to the next space, comma, bar, bracket or long dash; the words of a link are kept.
2. The answer is cut at line ends, commas, semicolons, slashes, bars, "and", "or", "&" between spaces (so H&M stays whole) and full stops that follow three small letters and stand before a space. Names that hold one of these are kept whole (Abercrombie & Fitch, Checkers/Rally's, In-N-Out). In each piece the first brand counts, and of two spellings that start at the same word, the longer one.
3. A piece with no brand of the list counts as another brand, unless it only holds small words, a number or a "none". In an answer of more than 12 words, such pieces are left out, and a spelling counts only with a capital, because many names are common words (Mini, Gap, Ram). A brand that writes itself small (lululemon) is then missed; none of the 77 does.
4. In M and N the first brand named is the recommendation, on the list or not. In F and K all brands count.

After the collection and before the score, the names outside the list are printed with their counts and nothing else. If one is a spelling of a listed brand, it's written in `data/joins_v0_85.csv` and in `DEVIATIONS.md`, and committed before the score.

## §4 The rule

**Shares.** A share is taken for each model and then as the mean of the three. An answer with no brand counts as not naming it. A model with no answer to a line's questions is left out of that line's mean. Fame is taken in the same way.

**The lift of a line.** The brand's share of recommendations on its own idea (four questions a model), less the mean of its shares on the ideas of the other lines of its category.

**MAIN `H_Idea_Leads_To_Brand`.** The figure is the plain mean of the 77 lifts. The 95% interval leaves out one category at a time. With g categories and the g means that each leave one out, the standard error is the root of (g - 1)/g times the sum of the squared distances of these means from their own mean. The interval is the figure plus and minus this error times Student's t with g - 1 degrees of freedom. No label uses a random draw.

| Label | Rule |
|---|---|
| CONFIRMED | The lift is ten points or more, and the whole interval is above zero |
| FALSIFIED | The whole interval is under ten points |
| UNDETERMINED | Anything else, or too few answers |

Ten points means that the brand is recommended once more in every ten buyers' questions on its own idea. The bar is a choice, made before any answer. Most of these brands are recommended in about one answer of twenty by a made-up AI that knows fame only (§5), so ten points would be about three times that. A smaller gain can be real and large for a small brand. FALSIFIED therefore means "under ten points" and never "none", and if the interval is above zero the text says that there is a gain.

**Read beside it, in fixed words, without changing the label.**

- *Owner or leader.* The leader of a category is the brand most named in arm N, which can be one outside the list; of equals, the one with the higher naming rate, then the alphabet. For the lines of all other brands: the leader's share on the owner's idea less the owner's share. LEADER AHEAD if the whole interval is above zero, OWNER AHEAD if it is below zero, otherwise CAN'T TELL.
- *Can be checked or not.* The mean lift of the claims that can be checked less that of the others. CHECKABLE CLAIMS LEAD MORE, MOODS LEAD MORE or CAN'T TELL, in the same way. Both intervals leave out one category at a time.
- *Known to people.* The rank correlation of people's score with the lift, inside the categories, with the naming rate held. Inside each category the places are divided by the number of its lines, so they run from 0 to 1, less their mean; ties share theirs, with figures rounded to nine places. The correlation is partial and pools all lines. The interval uses Fisher's z with an error of one over the root of n - g - 3. BETTER KNOWN LINES LEAD MORE if it is above zero, LITTLE OR NO LINK if it is under 0.30, otherwise CAN'T TELL. If the first two both hold, the first is printed.

These are three more tests. A clear result in one of them is a lead for another study.

**Described only.** Fame of each asset: the share of answers in F that name its owner. Uniqueness: of the answers that name any brand, the share that name the owner and no other. The second is stricter than Romaniuk's figure, the owner's share of all links, which is printed too. Fame against people's scores, with no label. How many lines have a fame of 90% or more; if that's 80% of the lines or more, the text says that knowing a line tells nothing about one brand against another. How often a made-up line is given to some brand, and to the leader. The lift by category, by model and by idea; the middle lift; how many lines have 25 points or more; the label without each category, and the lift and label without cars and fast food together. Each line.

If the label changes without one category or without cars and fast food together, or one model by itself is on the other side of ten points, the text says so.

**Missing answers.** If a model answers under 90% of its questions, or gives a brand in under 80% of its answers in M and N, the label is UNDETERMINED.

## §5 What simpler AIs would do

Made-up AIs answered the study's own main questions, and the study's own rule read them (`made_up_ais_v0_85.py`, 500 worlds a row). Each AI starts from the usual naming rates, and each model has its own taste. The size of every pull is assumed. Percentages are of worlds.

| Made-up AI | Brand named on its idea | Lift, points | Conf. / undet. / fals., % | Leader / owner ahead, % | Better known lead more / little link, % | Checkable / moods lead more, % |
|---|---|---|---|---|---|---|
| picks at random | 4% | 0 | 0.0 / 0.0 / 100.0 | 12.0 / 0.2 | 1.8 / 76.2 | 1.6 / 1.0 |
| guesses the leader | 6% | 0 | 0.0 / 0.0 / 100.0 | 99.6 / 0.0 | 2.2 / 75.2 | 0.2 / 0.4 |
| fame only | 5% | -0 | 0.0 / 0.0 / 100.0 | 68.2 / 0.0 | 2.0 / 81.8 | 0.0 / 1.6 |
| knows the slogans by heart, not what they say | 5% | 0 | 0.0 / 0.0 / 100.0 | 65.0 / 0.0 | 1.0 / 80.0 | 0.4 / 1.6 |
| each idea pulls to some brand, any brand | 5% | 0 | 0.0 / 0.0 / 100.0 | 33.8 / 0.0 | 1.2 / 78.8 | 1.2 / 0.4 |
| each idea pulls to a well-known brand | 5% | -0 | 0.0 / 0.6 / 99.4 | 56.8 / 0.0 | 0.4 / 82.2 | 0.8 / 0.4 |
| any idea pulls to the leader | 6% | 0 | 0.0 / 0.0 / 100.0 | 14.6 / 0.0 | 1.6 / 78.2 | 1.2 / 0.6 |
| weak link to the owner | 10% | 6 | 0.2 / 56.4 / 43.4 | 5.4 / 0.0 | 3.4 / 68.0 | 0.8 / 2.6 |
| link to the owner between weak and clear | 14% | 10 | 47.4 / 52.4 / 0.2 | 0.2 / 3.8 | 3.2 / 61.2 | 0.2 / 2.4 |
| clear link to the owner | 19% | 15 | 100.0 / 0.0 / 0.0 | 0.0 / 23.4 | 6.2 / 57.4 | 0.4 / 1.0 |
| strong link to the owner | 32% | 29 | 100.0 / 0.0 / 0.0 | 0.0 / 89.8 | 6.2 / 48.0 | 0.0 / 2.2 |
| link in one brand of five only, strong | 17% | 12 | 72.4 / 27.6 / 0.0 | 0.0 / 13.6 | 2.2 / 75.0 | 0.6 / 2.6 |
| knows what companies are like: only claims that can be checked lead to them | 17% | 13 | 98.0 / 2.0 / 0.0 | 0.0 / 8.2 | 0.8 / 68.0 | 99.4 / 0.0 |
| link grows with how well people know the line | 23% | 19 | 100.0 / 0.0 / 0.0 | 0.0 / 58.0 | 99.4 / 0.0 | 0.0 / 0.2 |
| link differs a lot, not by how well known | 23% | 19 | 99.8 / 0.2 / 0.0 | 0.0 / 47.4 | 3.2 / 65.6 | 1.0 / 2.2 |
| clear link, only in cars and fast food | 12% | 8 | 3.6 / 96.2 / 0.2 | 0.0 / 0.0 | 2.0 / 74.4 | 0.2 / 1.4 |
| one model of three has a strong link | 16% | 12 | 96.6 / 3.4 / 0.0 | 0.0 / 19.2 | 2.6 / 60.6 | 0.8 / 4.0 |
| clear link, nearly the same answer every time | 32% | 28 | 100.0 / 0.0 / 0.0 | 0.0 / 15.0 | 7.8 / 54.0 | 0.0 / 4.0 |
| fame only, nearly the same answer every time | 5% | 0 | 0.0 / 0.4 / 99.6 | 98.2 / 0.0 | 1.6 / 78.6 | 0.6 / 1.4 |

**False alarms.** An AI with no link between idea and brand is never called "confirmed" and is called "falsified" in 99% or more. That holds if it guesses the leader, knows the slogans by heart word for word, or lets each idea pull it to some brand at random.

**What it can see.** With a true lift of about 15 points the study says "confirmed" in all 500 worlds. With about 10 points it's close to a coin toss between "confirmed" and "undetermined". With about 6 points it says "falsified" in 43% and nearly always "undetermined" otherwise. So a "no" needs a lift near zero, or some luck.

**Where it can mislead.** A strong link in one brand of five gives "confirmed" in 72%, though most lines do nothing. So the middle lift and the number of lines with 25 points are printed. An AI that only knows what companies are like is "confirmed" too (98%). If its knowledge is of claims that can be checked, the line on those shows it in 99%. If it also knows the mood of each brand, it is the "clear link" row, always "confirmed", and nothing in this study can tell it from an AI that learned from the lines. An AI with links in cars and fast food alone ends as "undetermined" in 96%.

**The lines beside the label are less exact.** When people's scores play no part, "better known lines lead more" still comes up in up to 8%. When claims that can be checked have no advantage, one side or the other is called ahead in up to 4%.

## §6 What each ending says

| Ending | Text |
|---|---|
| CONFIRMED | Ask an AI for what a brand's line says, in other words, and it names that brand clearly more often than when another brand's line is asked for. |
| FALSIFIED | Ask an AI for what a brand's line says, in other words, and the brand gains less than ten points, if anything, over when another brand's line is asked for. |
| UNDETERMINED | The study can't say whether the idea of a line leads an AI to its brand by ten points or more. |
| UNDETERMINED: too few answers | The study can't answer the question: a model gave too few usable answers. |

After CONFIRMED always stands: "An AI that only knows what each brand sells or is known for would give this result too, so it says nothing about the line itself or its advertising." After FALSIFIED, if the interval is above zero: "There is a gain, and it's under ten points."

Beside every ending except too few answers stand three sentences, one from each group:

- For brands that don't lead their category, the category's most named brand is recommended more often on their idea than they are.
- Brands that don't lead their category are recommended more often on their own idea than the category's most named brand is.
- Whether the category's most named brand or the owner of the idea is recommended more often can't be told.
- Claims that can be checked, on the product, the price or the service, lead to their brand more than moods and boasts do.
- Moods and boasts lead to their brand more than claims that can be checked do.
- Whether claims that can be checked lead to their brand more than moods and boasts can't be told.
- The better people know a line and its brand, the more its idea leads an AI to the brand.
- How well people know a line and its brand has little or no link with how much its idea leads an AI to the brand.
- Whether lines that people know better lead an AI to the brand more can't be told.

If nearly every line is known: "The AIs know nearly every line, so knowing a line tells nothing about one brand against another."

**What a brand manager can do with it.** *Confirmed:* AIs already connect the brand with what its line says, from whatever source. The table shows for which kinds of claim. *Falsified:* asking for what the line says brings the brand up little or no more often, even if the AI can recite the line. Being known for the line and being recommended for what it says are two different jobs, and the second needs other work. *Undetermined:* don't plan on either. In each case the figures by line show who is recommended on your idea, which is where a rival collects the credit.

Every ending carries this line: "This is about 77 US lines in eight categories, asked of three models without web search. It doesn't show that advertising a line taught an AI anything, that a line changes what people buy, or that a brand should change its line."

## §7 Cost and spending stop

| Model | Calls | Low | Expected | High |
|---|---|---|---|---|
| claude-fable-5-2 | 568 | $0.84 | $3.87 | $5.72 |
| gpt-6-astra | 568 | $3.12 | $5.45 | $8.88 |
| gemini-4-carbon | 568 | $5.96 | $9.42 | $13.46 |
| All | 1,704 | $9.92 | $18.74 | $28.06 |

Output tokens, thinking included, are what these three models used on this program's own short questions in December 2026: low as in v0.72, expected as in v0.71, high as if every call ran as long as the longest tenth of v0.71. List prices were read on December 22, 2026 (OpenAI's page in a copy of December 19), and are read again on the day of the lock. On December 25, 2026 the pages of Anthropic and Google showed the same prices, and OpenAI's page was again only at hand in the copy of December 19. Before each request the script sets aside its worst case. It pauses at $30 and sends nothing that could take the total past $40, repeats included.

## §8 Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research.

**The makers of the models.** Claude, made by Anthropic, prepared this study and gives a third of the answers. The answers are read by rules, and every result is given by model. The ties of the author's employer's group with the makers of the three models are stated in v0.80's registration, §8.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. Either answer could help sell advice on brand language.

**No early use.** Nothing from this study is shown to a client or used in a sales text before the paper, the answers and the results are public.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. People's scores are published averages of another firm's survey. Lines and names are quoted to identify them. Nothing here is a statement about any company or its products.

**Use of AI tools.** Claude Opus 5.6 proposed the design and wrote this text, the ideas, the scripts and the tests. The author takes responsibility for the publication.

## §9 Limits

1. The ideas were written by an AI that knows the lines and the brands. It may have leaned to what it knows of the brand. The rule on shared words limits this and can't rule it out. The separate review was done by another session of the same AI model, which had seen the brands beside the ideas, so it wasn't a blind reading. The lift is given for each of the two ideas.
2. Some ideas are close to each other, such as Subway's and Tim Hortons' (fresh), Domino's and Jimmy John's (delivery), Victoria's Secret's and Burlington's (all shapes and sizes). That makes the gain smaller, because a brand is then also named on other brands' ideas.
3. Whether a claim can be checked, and whether a line makes a claim, are one reading. Both are in the files.
4. Cars and fast food give 42 of the 77 lines, and each line weighs the same. Hotels and airlines have four each. The lift with all categories weighing the same is printed.
5. Some of the best known lines hold the brand's name ("Like a good neighbor, State Farm is there") and are out. So the study is about the rest.
6. Some lines aren't in use any more. The survey tested what people know in 2026.
7. The naming rates come from three studies with different questions. They're used as places inside a category.
8. The survey firm sells tests of brand assets. Its panel and its method aren't described in full.
9. Three models, one week, US English, developer services, no web search. The apps may answer differently.
10. The study can't say why an AI links an idea to a brand.

## §10 Order of events

1. A separate review, with a second scoring program written blind from §3 and §4 (done on December 25, 2026; see `DEVIATIONS.md`, Entry 1). Then the author's yes, and the lock.
2. The collection, within 72 hours of the first call.
3. The names outside the list, then the score, once. The second scorer and the review's blind one repeat it.

**Stopping rule.** Only the time and the money. After the tag nothing in `prereg/` or `scripts/` changes. Later changes are dated entries in `DEVIATIONS.md`, and anything computed beyond this text is called post hoc. The result is published whatever it is.

## §11 Sources

- Distinctive BAT (2026, November 17). The most distinctive slogans in U.S. advertising. https://www.distinctivebat.com/blog/the-most-distinctive-slogans-in-u-s-advertising/ (read December 24, 2026).
- Romaniuk, J. (2018). *Building distinctive brand assets.* Oxford University Press. The two measures are taken from public summaries of the book, read December 24, 2026.
- Romaniuk, J. (n.d.). Leaning on meaning could undermine your distinctive assets. *Marketing Week*. https://www.marketingweek.com/jenni-romaniuk-meaning-distinctive-assets/ (read December 24, 2026).
- LLM unbranding: Erasing commercial identity while preserving generic utility (2026). arXiv:2609.37127.
- Brand recall and category accuracy in language models: An audit of 1,000 B2B SaaS brands (2026). arXiv:2611.33322.
- Vision language models map logos to text via semantic entanglement in the visual projector (2025). arXiv:2510.12287 (abstract only).
- From unlearning to UNBRANDING: A benchmark for trademark-safe text-to-image generation (2025). arXiv:2512.13953.

**Change log.** r1, December 25, 2026: first text, changed by the separate review before the lock (`DEVIATIONS.md`, Entry 1).
