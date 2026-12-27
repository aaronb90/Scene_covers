import datetime as dt, hashlib, io, json, os, requests
from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H, LEFT, BASE = 1920, 1080, 131, 976
SIZE, LINE = 179, 160           # genres en thema's
DECADE_SIZE, SUB_SIZE = 300, 197   # jaartallen; SUB_SIZE = 'BEFORE'
TODAY = dt.date.today()

# "Titel:jaar" (series beginnen met ~). Pas gerust aan.
# Elke titel staat bij genres/thema's maar op een plek. "Titel:jaar", series beginnen met ~
CURATED = {
"comedy": "The Hangover:2009;~Mr. Bean:1990;Superbad:2007;Dumb and Dumber:1994;Mrs. Doubtfire:1993;Anchorman: The Legend of Ron Burgundy:2004;Step Brothers:2008;Bridesmaids:2011;Mean Girls:2004;Ace Ventura: Pet Detective:1994;Liar Liar:1997;Meet the Parents:2000;21 Jump Street:2012;Zoolander:2001;Wedding Crashers:2005;Old School:2003;The Other Guys:2010;Dodgeball: A True Underdog Story:2004;Game Night:2018;Napoleon Dynamite:2004;American Pie:1999;Legally Blonde:2001;The 40 Year Old Virgin:2005;Bruce Almighty:2003;Big Daddy:1999;Happy Gilmore:1996;Billy Madison:1995;Coming to America:1988;Beverly Hills Cop:1984;Ted:2012;~Friends:1994;~The Office:2005;~Seinfeld:1989;~Brooklyn Nine-Nine:2013;~The Big Bang Theory:2007;~How I Met Your Mother:2005",
"action": "Mad Max: Fury Road:2015;Die Hard with a Vengeance:1995;John Wick:2014;John Wick: Chapter 4:2023;Mission: Impossible - Fallout:2018;Top Gun: Maverick:2022;Top Gun:1986;Lethal Weapon:1987;Speed:1994;Terminator 2: Judgment Day:1991;Predator:1987;RoboCop:1987;Face/Off:1997;The Rock:1996;Bad Boys:1995;Furious 7:2015;Fast Five:2011;The Fast and the Furious:2001;Kill Bill: Vol. 1:2003;The Equalizer:2014;Nobody:2021;Extraction:2020;The Expendables:2010;Con Air:1997;Point Break:1991;Rambo:2008;First Blood:1982;Bullet Train:2022;Deadpool & Wolverine:2024;~Reacher:2022;~24:2001",
"thriller": "Se7en:1995;Gone Girl:2014;Prisoners:2013;No Country for Old Men:2007;Nightcrawler:2014;The Fugitive:1993;Sicario:2015;Jaws:1975;Cape Fear:1991;Basic Instinct:1992;Collateral:2004;Uncut Gems:2019;Rear Window:1954;Misery:1990;Taken:2008;Panic Room:2002;Phone Booth:2002;The Girl on the Train:2016;Fatal Attraction:1987;The Game:1997;Buried:2010;Don't Breathe:2016;Fall:2022",
"crime": "Pulp Fiction:1994;Reservoir Dogs:1992;The Usual Suspects:1995;L.A. Confidential:1997;Snatch:2000;Ocean's Eleven:2001;Heat:1995;City of God:2002;The Town:2010;Baby Driver:2017;Drive:2011;Training Day:2001;Point Blank:1967;Lock, Stock and Two Smoking Barrels:1998;Inside Man:2006;The Italian Job:2003;~Breaking Bad:2008;~Better Call Saul:2015;~Narcos:2015;~The Wire:2002;~Ozark:2017;~Money Heist:2017;~Top Boy:2011",
"mystery": "Memento:2000;The Sixth Sense:1999;Vertigo:1958;Chinatown:1974;Mulholland Drive:2001;The Da Vinci Code:2006;Angels & Demons:2009;The Others:2001;Searching:2018;The Pale Blue Eye:2022;~Twin Peaks:1990;~Sherlock:2010;~Lost:2004;~Severance:2022;~True Detective:2014;~Mare of Easttown:2021;~From:2022;~Silo:2023",
"nordic-noir": "The Girl with the Dragon Tattoo:2009;The Girl with the Dragon Tattoo:2011;~The Bridge:2011;~The Killing:2007;~Trapped:2015;~Wallander:2008;Insomnia:1997;Headhunters:2011;The Keeper of Lost Causes:2013;A Conspiracy of Faith:2016;The Absent One:2014;Wind River:2017;~The Chestnut Man:2021",
"drama": "The Shawshank Redemption:1994;Forrest Gump:1994;The Green Mile:1999;Good Will Hunting:1997;Dead Poets Society:1989;The Pursuit of Happyness:2006;One Flew Over the Cuckoo's Nest:1975;American Beauty:1999;Rain Man:1988;Million Dollar Baby:2004;Whiplash:2014;The Truman Show:1998;Gran Torino:2008;Citizen Kane:1941;Sunset Boulevard:1950;The Whale:2022;Manchester by the Sea:2016;Marriage Story:2019;Scent of a Woman:1992;Requiem for a Dream:2000;~Succession:2018;~This Is Us:2016;~Mad Men:2007;~The Pitt:2025;~Grey's Anatomy:2005;~The Bear:2022;~Yellowstone:2018;~Euphoria:2019",
"documentary": "Fahrenheit 9/11:2004;An Inconvenient Truth:2006;Blackfish:2013;This Is It:2009;The Social Dilemma:2020;Food, Inc.:2009;The Great Hack:2019;Super Size Me:2004;Seaspiracy:2021;Bowling for Columbine:2002;13th:2016;Apollo 11:2019;Man on Wire:2008;Citizenfour:2014;Amy:2015;~Cosmos: A Spacetime Odyssey:2014;~Chef's Table:2015;~The Vietnam War:2017",
"biography": "Oppenheimer:2023;Michael:2026;The Wolf of Wall Street:2013;The Social Network:2010;A Beautiful Mind:2001;The King's Speech:2010;The Theory of Everything:2014;The Imitation Game:2014;Ali:2001;Gandhi:1982;Steve Jobs:2015;The Aviator:2004;Raging Bull:1980;The Blind Side:2009;Erin Brockovich:2000;Hidden Figures:2016;Milk:2008;I, Tonya:2017;Darkest Hour:2017;The Iron Lady:2011;Priscilla:2023;A Complete Unknown:2024",
"historical": "Gladiator:2000;Braveheart:1995;Ben-Hur:1959;Spartacus:1960;Napoleon:2023;Kingdom of Heaven:2005;300:2007;Troy:2004;Lincoln:2012;Lawrence of Arabia:1962;Elizabeth:1998;The Last Samurai:2003;Apocalypto:2006;The Favourite:2018;Gladiator II:2024;Cleopatra:1963;The Ten Commandments:1956;Marie Antoinette:2006;The Last Duel:2021;~The Crown:2016;~Vikings:2013;~Shogun:2024;~Rome:2005;~The Last Kingdom:2015;~Downton Abbey:2010;~Chernobyl:2019",
"war": "Saving Private Ryan:1998;Schindler's List:1993;1917:2019;Dunkirk:2017;Apocalypse Now:1979;Full Metal Jacket:1987;Platoon:1986;Hacksaw Ridge:2016;Inglourious Basterds:2009;The Pianist:2002;Black Hawk Down:2001;Fury:2014;The Thin Red Line:1998;Das Boot:1981;Letters from Iwo Jima:2006;All Quiet on the Western Front:2022;American Sniper:2014;The Hurt Locker:2008;Enemy at the Gates:2001;The Bridge on the River Kwai:1957;The Longest Day:1962;Pearl Harbor:2001;~Band of Brothers:2001;~The Pacific:2010;~Masters of the Air:2024",
"adventure": "Raiders of the Lost Ark:1981;Indiana Jones and the Last Crusade:1989;Indiana Jones and the Temple of Doom:1984;Jurassic Park:1993;Jurassic World:2015;Pirates of the Caribbean: The Curse of the Black Pearl:2003;Pirates of the Caribbean: Dead Man's Chest:2006;The Mummy:1999;The Goonies:1985;King Kong:2005;National Treasure:2004;Uncharted:2022;Jumanji: Welcome to the Jungle:2017;The Lost City:2022;Jungle Cruise:2021;Life of Pi:2012;Kong: Skull Island:2017;The Secret Life of Walter Mitty:2013",
"sports": "Rocky:1976;Creed:2015;Remember the Titans:2000;Moneyball:2011;Rush:2013;Ford v Ferrari:2019;The Fighter:2010;Coach Carter:2005;Friday Night Lights:2004;Any Given Sunday:1999;Warrior:2011;King Richard:2021;Challengers:2024;F1:2025;Cool Runnings:1993;Slap Shot:1977;Southpaw:2015;Miracle:2004;The Karate Kid:1984;~Ted Lasso:2020",
"romance": "Titanic:1997;The Notebook:2004;Pride & Prejudice:2005;La La Land:2016;Casablanca:1942;Ghost:1990;Dirty Dancing:1987;Romeo + Juliet:1996;Before Sunrise:1995;Eternal Sunshine of the Spotless Mind:2004;Brokeback Mountain:2005;Atonement:2007;Call Me by Your Name:2017;The Fault in Our Stars:2014;Gone with the Wind:1939;Dear John:2010;The Vow:2012;Me Before You:2016;Twilight:2008;Fifty Shades of Grey:2015;It Ends with Us:2024;After:2019;~Bridgerton:2020;~Outlander:2014;~Normal People:2020;~The Summer I Turned Pretty:2022",
"sci-fi": "Interstellar:2014;Blade Runner 2049:2017;Dune:2021;Dune: Part Two:2024;The Matrix:1999;Alien:1979;Aliens:1986;Star Wars:1977;The Empire Strikes Back:1980;Return of the Jedi:1983;Star Wars: The Force Awakens:2015;Rogue One: A Star Wars Story:2016;Inception:2010;Arrival:2016;E.T. the Extra-Terrestrial:1982;Back to the Future:1985;Avatar:2009;Avatar: The Way of Water:2022;District 9:2009;Minority Report:2002;Independence Day:1996;War of the Worlds:2005;~Stranger Things:2016;~The Mandalorian:2019;~Andor:2022;~Foundation:2021;~Fallout:2024",
"fantasy": "The Lord of the Rings: The Fellowship of the Ring:2001;The Lord of the Rings: The Two Towers:2002;The Lord of the Rings: The Return of the King:2003;Harry Potter and the Philosopher's Stone:2001;Harry Potter and the Prisoner of Azkaban:2004;Harry Potter and the Goblet of Fire:2005;Harry Potter and the Deathly Hallows: Part 2:2011;The Hobbit: An Unexpected Journey:2012;Pan's Labyrinth:2006;The Chronicles of Narnia: The Lion, the Witch and the Wardrobe:2005;The Princess Bride:1987;Alice in Wonderland:2010;Fantastic Beasts and Where to Find Them:2016;The NeverEnding Story:1984;Wicked:2024;Maleficent:2014;Edward Scissorhands:1990;~Game of Thrones:2011;~House of the Dragon:2022;~The Witcher:2019;~The Lord of the Rings: The Rings of Power:2022",
"horror": "The Shining:1980;It:2017;The Exorcist:1973;A Nightmare on Elm Street:1984;The Conjuring:2013;Hereditary:2018;Saw:2004;The Ring:2002;Poltergeist:1982;The Thing:1982;28 Days Later:2002;Midsommar:2019;Insidious:2010;Sinners:2025;Nosferatu:2024;Get Out:2017;Sinister:2012;The Babadook:2014;Talk to Me:2023;Annabelle:2014;The Nun:2018;Smile:2022;Weapons:2025;~The Haunting of Hill House:2018;~The Walking Dead:2010",
"western": "The Good, the Bad and the Ugly:1966;Once Upon a Time in the West:1968;Django Unchained:2012;Unforgiven:1992;Dances with Wolves:1990;True Grit:2010;Tombstone:1993;3:10 to Yuma:2007;The Magnificent Seven:2016;The Magnificent Seven:1960;For a Few Dollars More:1965;A Fistful of Dollars:1964;The Searchers:1956;High Noon:1952;Butch Cassidy and the Sundance Kid:1969;The Wild Bunch:1969;Open Range:2003;Hostiles:2017;~1883:2021;~Deadwood:2004",
"family": "Paddington:2014;Paddington 2:2017;Matilda:1996;Jumanji:1995;Mary Poppins:1964;The Wizard of Oz:1939;The Sound of Music:1965;Charlie and the Chocolate Factory:2005;Wonka:2023;Night at the Museum:2006;Hook:1991;The Parent Trap:1998;Cheaper by the Dozen:2003;Beethoven:1992;Free Willy:1993;Stuart Little:1999;Enchanted:2007;Beauty and the Beast:2017;The Jungle Book:2016;A Minecraft Movie:2025",
"animation": "Spirited Away:2001;The Lion King:1994;Toy Story:1995;Shrek:2001;Finding Nemo:2003;Up:2009;WALL·E:2008;Coco:2017;Spider-Man: Into the Spider-Verse:2018;Ratatouille:2007;Monsters, Inc.:2001;The Incredibles:2004;Frozen:2013;Frozen II:2019;How to Train Your Dragon:2010;Zootopia:2016;Inside Out:2015;Inside Out 2:2024;Aladdin:1992;Beauty and the Beast:1991;The Super Mario Bros. Movie:2023;Despicable Me:2010;Minions:2015;Ice Age:2002;Kung Fu Panda:2008;Madagascar:2005;Moana:2016;~Arcane:2021;~The Simpsons:1989",
"music": "Bohemian Rhapsody:2018;Elvis:2022;Rocketman:2019;A Star Is Born:2018;8 Mile:2002;The Greatest Showman:2017;Walk the Line:2005;Ray:2004;School of Rock:2003;Straight Outta Compton:2015;Grease:1978;Mamma Mia! Here We Go Again:2018;Amadeus:1984;Purple Rain:1984;This Is Spinal Tap:1984;Almost Famous:2000;Sing Street:2015;Pitch Perfect:2012;Moulin Rouge!:2001;Les Misérables:2012;West Side Story:1961;Singin' in the Rain:1952;Saturday Night Fever:1977",
"nederlands": "Zwartboek:2006;Turks fruit:1973;Soldaat van Oranje:1977;Oorlogswinter:2008;De Tweeling:2002;Karakter:1997;Antonia:1995;Flodder:1986;Amsterdamned:1988;New Kids Turbo:2010;Gooische Vrouwen:2011;Michiel de Ruyter:2015;De Slag om de Schelde:2020;Alles is Liefde:2007;Abel:1986;Borgman:2013;Spoorloos:1988;De lift:1983;Ferry:2021;~Penoza:2010;~Undercover:2019;~Mocro Maffia:2018",
"based-on-a-true-story": "Catch Me If You Can:2002;The Revenant:2015;Spotlight:2015;12 Years a Slave:2013;Argo:2012;Apollo 13:1995;The Impossible:2012;Captain Phillips:2013;Sully:2016;127 Hours:2010;Lone Survivor:2013;Society of the Snow:2023;Green Book:2018;The Big Short:2015;Deepwater Horizon:2016;Patriots Day:2016;Only the Brave:2017;Thirteen Lives:2022;American Gangster:2007;Lion:2016;The Terminal:2004;Hachi: A Dog's Tale:2009",
"true-crime": "~Making a Murderer:2015;~The Jinx: The Life and Deaths of Robert Durst:2015;~Tiger King:2020;~Don't F**k with Cats: Hunting an Internet Killer:2019;~The Staircase:2004;~Conversations with a Killer: The Ted Bundy Tapes:2019;~The Keepers:2017;~Wild Wild Country:2018;~Evil Genius:2018;~American Murder: Gabby Petito:2025;American Murder: The Family Next Door:2020;The Tinder Swindler:2022;Amanda Knox:2016;The Thin Blue Line:1988;Abducted in Plain Sight:2017;Dear Zachary: A Letter to a Son About His Father:2008;~Night Stalker: The Hunt for a Serial Killer:2021;~Worst Roommate Ever:2022;~The Puppet Master: Hunting the Ultimate Conman:2022",
"mindfuck": "Fight Club:1999;Shutter Island:2010;Donnie Darko:2001;Black Swan:2010;Tenet:2020;Coherence:2013;Enemy:2013;The Prestige:2006;The Butterfly Effect:2004;Vanilla Sky:2001;Annihilation:2018;I'm Thinking of Ending Things:2020;Mr. Nobody:2009;~Dark:2017;~Black Mirror:2011",
"plot-twist": "Primal Fear:1996;Psycho:1960;Planet of the Apes:1968;The Village:2004;Now You See Me:2013;Unbreakable:2000;The Departed:2006;The Sting:1973;Orphan:2009;Predestination:2014;The Invisible Guest:2017;Fractured:2019;~Behind Her Eyes:2021",
"serial-killer": "The Silence of the Lambs:1991;Zodiac:2007;American Psycho:2000;Monster:2003;Red Dragon:2002;Hannibal:2001;The Bone Collector:1999;Copycat:1995;Longlegs:2024;Halloween:1978;Scream:1996;The House That Jack Built:2018;Kiss the Girls:1997;~Dexter:2006;~Mindhunter:2017;~Hannibal:2013;~You:2018;~Dahmer - Monster: The Jeffrey Dahmer Story:2022",
"spy": "Skyfall:2012;Casino Royale:2006;Goldfinger:1964;GoldenEye:1995;Dr. No:1962;No Time to Die:2021;Mission: Impossible:1996;Mission: Impossible - Ghost Protocol:2011;The Bourne Identity:2002;The Bourne Ultimatum:2007;Tinker Tailor Soldier Spy:2011;Kingsman: The Secret Service:2014;Bridge of Spies:2015;Atomic Blonde:2017;Salt:2010;True Lies:1994;North by Northwest:1959;Munich:2005;~Homeland:2011;~Slow Horses:2022;~The Americans:2013;~The Night Agent:2023",
"whodunit": "Knives Out:2019;Glass Onion:2022;Wake Up Dead Man:2025;Murder on the Orient Express:2017;Murder on the Orient Express:1974;Death on the Nile:2022;Death on the Nile:1978;A Haunting in Venice:2023;Clue:1985;Gosford Park:2001;See How They Run:2022;The Name of the Rose:1986;Identity:2003;The Hateful Eight:2015;Murder Mystery:2019;~Only Murders in the Building:2021;~Broadchurch:2013;~The Residence:2025;~The White Lotus:2021",
"sports-documentary": "Senna:2010;Free Solo:2018;Icarus:2017;Hoop Dreams:1994;When We Were Kings:1996;Diego Maradona:2019;14 Peaks: Nothing Is Impossible:2021;The Dawn Wall:2017;~The Last Dance:2020;~Formula 1: Drive to Survive:2019;~Beckham:2023;~Sunderland 'Til I Die:2018;~Welcome to Wrexham:2022;~Break Point:2023",
"road-trip": "Thelma & Louise:1991;Little Miss Sunshine:2006;Easy Rider:1969;We're the Millers:2013;Due Date:2010;Road Trip:2000;Planes, Trains and Automobiles:1987;Zombieland:2009;The Motorcycle Diaries:2004;Nebraska:2013;Paris, Texas:1984;Tommy Boy:1995;RV:2006;EuroTrip:2004;National Lampoon's Vacation:1983;Vacation:2015;Logan Lucky:2017",
"nature-wildlife": "March of the Penguins:2005;My Octopus Teacher:2020;Oceans:2009;Earth:2007;African Cats:2011;Chimpanzee:2012;Bears:2014;Born in China:2016;The Elephant Queen:2019;Virunga:2014;Grizzly Man:2005;~Planet Earth:2006;~Planet Earth II:2016;~Planet Earth III:2023;~Blue Planet II:2017;~Our Planet:2019;~Frozen Planet:2011;~Dynasties:2018;~Africa:2013;~Prehistoric Planet:2022",
"time-loop": "Groundhog Day:1993;Edge of Tomorrow:2014;Source Code:2011;Palm Springs:2020;Happy Death Day:2017;Happy Death Day 2U:2019;Triangle:2009;Run Lola Run:1998;Boss Level:2021;ARQ:2016;Before I Fall:2017;The Map of Tiny Perfect Things:2021;Timecrimes:2007;Looper:2012;~Russian Doll:2019",
"legal-drama": "12 Angry Men:1957;A Few Good Men:1992;To Kill a Mockingbird:1962;A Time to Kill:1996;Philadelphia:1993;The Lincoln Lawyer:2011;The Trial of the Chicago 7:2020;Anatomy of a Fall:2023;My Cousin Vinny:1992;Michael Clayton:2007;The Judge:2014;Just Mercy:2019;~Suits:2011;~The Lincoln Lawyer:2022;~How to Get Away with Murder:2014",
"maffia-gangster": "The Godfather:1972;The Godfather Part II:1974;Goodfellas:1990;Casino:1995;Scarface:1983;The Untouchables:1987;Donnie Brasco:1997;Once Upon a Time in America:1984;Gangs of New York:2002;The Irishman:2019;Road to Perdition:2002;Public Enemies:2009;Legend:2015;Carlito's Way:1993;A Bronx Tale:1993;~The Sopranos:1999;~Peaky Blinders:2013;~Boardwalk Empire:2010;~Gomorrah:2014",
"holiday": "The Holiday:2006;Mr. Bean's Holiday:2007;Forgetting Sarah Marshall:2008;Couples Retreat:2009;Just Go with It:2011;Blended:2014;Ticket to Paradise:2022;Roman Holiday:1953;The Inbetweeners Movie:2011;Johnny English Reborn:2011;Under the Tuscan Sun:2003;Eat Pray Love:2010;Mamma Mia!:2008;Weekend at Bernie's:1989;Valentine's Day:2010",
"summer": "Stand by Me:1986;The Sandlot:1993;Adventureland:2009;The Way Way Back:2013;Dazed and Confused:1993;500 Days of Summer:2009;Grown Ups:2010;Project X:2012;Spring Breakers:2012;The Beach:2000;I Know What You Did Last Summer:1997;American Pie 2:2001;~Outer Banks:2020;~Baywatch:1989",
"artificial-intelligence": "Ex Machina:2015;Her:2013;Blade Runner:1982;2001: A Space Odyssey:1968;The Terminator:1984;A.I. Artificial Intelligence:2001;I, Robot:2004;M3GAN:2023;The Creator:2023;Transcendence:2014;WarGames:1983;Chappie:2015;Upgrade:2018;TRON: Legacy:2010;Mission: Impossible - Dead Reckoning Part One:2023;~Westworld:2016",
"satire-parody": "Dr. Strangelove:1964;Don't Look Up:2021;Jojo Rabbit:2019;Borat:2006;Tropic Thunder:2008;Airplane!:1980;The Naked Gun:1988;Hot Shots!:1991;Scary Movie:2000;Monty Python's Life of Brian:1979;Monty Python and the Holy Grail:1975;Austin Powers: International Man of Mystery:1997;Idiocracy:2006;Thank You for Smoking:2005;Network:1976;The Menu:2022;Barbie:2023;Starship Troopers:1997;Johnny English:2003;~The Boys:2019;~Veep:2012",
"christmas": "Home Alone:1990;Home Alone 2: Lost in New York:1992;Love Actually:2003;Elf:2003;How the Grinch Stole Christmas:2000;The Santa Clause:1994;It's a Wonderful Life:1946;Miracle on 34th Street:1994;National Lampoon's Christmas Vacation:1989;Jingle All the Way:1996;The Christmas Chronicles:2018;The Family Stone:2005;Christmas with the Kranks:2004;Deck the Halls:2006;Last Christmas:2019;Daddy's Home 2:2017;Scrooged:1988;Spirited:2022;Office Christmas Party:2016;Fred Claus:2007;The Night Before:2015",
"superhero": "The Dark Knight:2008;Batman Begins:2005;The Dark Knight Rises:2012;The Batman:2022;Batman:1989;Superman:1978;Superman:2025;Man of Steel:2013;Avengers: Endgame:2019;Avengers: Infinity War:2018;The Avengers:2012;Iron Man:2008;Spider-Man:2002;Spider-Man 2:2004;Spider-Man: No Way Home:2021;Black Panther:2018;Logan:2017;X-Men:2000;Deadpool:2016;Guardians of the Galaxy:2014;Thor: Ragnarok:2017;Doctor Strange:2016;Captain America: The Winter Soldier:2014;Wonder Woman:2017;Aquaman:2018;Joker:2019;~Loki:2021;~The Penguin:2024",
"romcom": "Notting Hill:1999;Pretty Woman:1990;When Harry Met Sally...:1989;10 Things I Hate About You:1999;Crazy, Stupid, Love.:2011;The Proposal:2009;How to Lose a Guy in 10 Days:2003;Bridget Jones's Diary:2001;50 First Dates:2004;Hitch:2005;You've Got Mail:1998;Sleepless in Seattle:1993;Crazy Rich Asians:2018;Anyone But You:2023;The Ugly Truth:2009;27 Dresses:2008;Friends with Benefits:2011;Set It Up:2018;The Wedding Planner:2001;What Women Want:2000;Maid in Manhattan:2002;Clueless:1995;~Emily in Paris:2020;~Nobody Wants This:2024",
"social-issues": "Do the Right Thing:1989;American History X:1998;Crash:2005;The Help:2011;BlacKkKlansman:2018;Moonlight:2016;Slumdog Millionaire:2008;Nomadland:2020;The Florida Project:2017;Precious:2009;The Hate U Give:2018;Trainspotting:1996;Boyz n the Hood:1991;Fruitvale Station:2013;~Adolescence:2025;~The Handmaid's Tale:2017;~Maid:2021",
"conspiracy": "JFK:1991;All the President's Men:1976;Enemy of the State:1998;Conspiracy Theory:1997;The Parallax View:1974;Three Days of the Condor:1975;The Manchurian Candidate:2004;Capricorn One:1977;Snowden:2016;Shooter:2007;The Bourne Supremacy:2004;V for Vendetta:2006;Eyes Wide Shut:1999;They Live:1988;Bugonia:2025;~The X-Files:1993;~Mr. Robot:2015;~Paradise:2025",
"survival": "Alive:1993;The Grey:2011;Everest:2015;A Quiet Place:2018;The Shallows:2016;All Is Lost:2013;The Hunger Games:2012;The Hunger Games: Catching Fire:2013;The Maze Runner:2014;Gravity:2013;The Martian:2015;The Descent:2005;47 Meters Down:2017;Crawl:2019;~The Last of Us:2023;~Yellowjackets:2021",
"loner": "Taxi Driver:1976;Cast Away:2000;I Am Legend:2007;Léon: The Professional:1994;Lost in Translation:2003;Moon:2009;Into the Wild:2007;Le Samouraï:1967;The Machinist:2004;One Hour Photo:2002;The American:2010;A Man Called Otto:2022",
"k-drama": "~Squid Game:2021;~Crash Landing on You:2019;~Guardian: The Lonely and Great God:2016;~Descendants of the Sun:2016;~The Glory:2022;~Vincenzo:2021;~Itaewon Class:2020;~Kingdom:2019;~Extraordinary Attorney Woo:2022;~All of Us Are Dead:2022;~Queen of Tears:2024;~Hotel del Luna:2019;~My Mister:2018;~Signal:2016;~Reply 1988:2015;~Hometown Cha-Cha-Cha:2021;~Moving:2023;~Sweet Home:2020;~Mr. Sunshine:2018;~When Life Gives You Tangerines:2025;~Alchemy of Souls:2022",
"reality-tv": "~Survivor:2000;~Big Brother:2000;~The Traitors:2023;~De Verraders:2021;~Expeditie Robinson:2000;~Love Island:2015;~Too Hot to Handle:2020;~Love Is Blind:2020;~The Amazing Race:2001;~MasterChef:2010;~RuPaul's Drag Race:2009;~The Bachelor:2002;~Keeping Up with the Kardashians:2007;~Selling Sunset:2019;~Queer Eye:2018;~The Voice:2011;~Temptation Island:2001;~The Circle:2020;~Hell's Kitchen:2005;~Squid Game: The Challenge:2023",
# jaartallen (mogen overlappen, maar nooit tegelijk zichtbaar)
"2020s": "Oppenheimer:2023;Michael:2026;Barbie:2023;Top Gun: Maverick:2022;Dune:2021;Dune: Part Two:2024;Spider-Man: No Way Home:2021;Avatar: The Way of Water:2022;The Batman:2022;Elvis:2022;Sinners:2025;F1:2025;Wicked:2024;Deadpool & Wolverine:2024;No Time to Die:2021;Everything Everywhere All at Once:2022;Killers of the Flower Moon:2023;Gladiator II:2024;A Minecraft Movie:2025;Superman:2025;Jurassic World Rebirth:2025;~House of the Dragon:2022;~Wednesday:2022;~The Last of Us:2023;~The Pitt:2025",
"2010s": "Inception:2010;Interstellar:2014;Mad Max: Fury Road:2015;Avengers: Endgame:2019;The Wolf of Wall Street:2013;Django Unchained:2012;La La Land:2016;Joker:2019;The Social Network:2010;Skyfall:2012;Bohemian Rhapsody:2018;Get Out:2017;Gone Girl:2014;Black Panther:2018;Star Wars: The Force Awakens:2015;The Revenant:2015;Jurassic World:2015;Whiplash:2014;~Game of Thrones:2011;~Stranger Things:2016;~Peaky Blinders:2013",
"2000s": "Gladiator:2000;The Dark Knight:2008;The Lord of the Rings: The Return of the King:2003;Avatar:2009;Pirates of the Caribbean: The Curse of the Black Pearl:2003;Harry Potter and the Philosopher's Stone:2001;The Departed:2006;No Country for Old Men:2007;Kill Bill: Vol. 1:2003;Spider-Man:2002;The Hangover:2009;Mean Girls:2004;Casino Royale:2006;Inglourious Basterds:2009;The Notebook:2004;Slumdog Millionaire:2008;Batman Begins:2005;Iron Man:2008;~Lost:2004;~Prison Break:2005;~The Office:2005",
"1990s": "Pulp Fiction:1994;Forrest Gump:1994;Titanic:1997;Jurassic Park:1993;The Matrix:1999;The Shawshank Redemption:1994;Goodfellas:1990;Fight Club:1999;Home Alone:1990;Terminator 2: Judgment Day:1991;Se7en:1995;The Silence of the Lambs:1991;Braveheart:1995;Saving Private Ryan:1998;Heat:1995;The Truman Show:1998;Independence Day:1996;The Sixth Sense:1999;~Friends:1994;~Twin Peaks:1990;~Baywatch:1989",
"1980s": "Back to the Future:1985;E.T. the Extra-Terrestrial:1982;Raiders of the Lost Ark:1981;Die Hard:1988;The Shining:1980;Ghostbusters:1984;Top Gun:1986;Scarface:1983;Blade Runner:1982;The Terminator:1984;Dirty Dancing:1987;The Breakfast Club:1985;The Empire Strikes Back:1980;Rain Man:1988;Full Metal Jacket:1987;Ferris Bueller's Day Off:1986;Beverly Hills Cop:1984;RoboCop:1987;~Miami Vice:1984;~The A-Team:1983;~Knight Rider:1982",
"1970s": "The Godfather:1972;Star Wars:1977;Jaws:1975;Rocky:1976;Taxi Driver:1976;Grease:1978;Alien:1979;Apocalypse Now:1979;The Exorcist:1973;A Clockwork Orange:1971;One Flew Over the Cuckoo's Nest:1975;Superman:1978;Saturday Night Fever:1977;Chinatown:1974;Halloween:1978;The Sting:1973;Dirty Harry:1971;Turks fruit:1973;Close Encounters of the Third Kind:1977;Kramer vs. Kramer:1979",
"1960s": "Psycho:1960;Lawrence of Arabia:1962;2001: A Space Odyssey:1968;The Good, the Bad and the Ugly:1966;The Sound of Music:1965;Mary Poppins:1964;Goldfinger:1964;Dr. No:1962;Spartacus:1960;Breakfast at Tiffany's:1961;West Side Story:1961;Doctor Zhivago:1965;The Graduate:1967;Bonnie and Clyde:1967;Once Upon a Time in the West:1968;The Birds:1963;The Great Escape:1963;To Kill a Mockingbird:1962;Butch Cassidy and the Sundance Kid:1969;Cleopatra:1963",
"1950s-before": "Casablanca:1942;Gone with the Wind:1939;The Wizard of Oz:1939;Citizen Kane:1941;It's a Wonderful Life:1946;Singin' in the Rain:1952;Ben-Hur:1959;Vertigo:1958;Rear Window:1954;North by Northwest:1959;Some Like It Hot:1959;12 Angry Men:1957;Sunset Boulevard:1950;Roman Holiday:1953;The Bridge on the River Kwai:1957;Modern Times:1936;Metropolis:1927;King Kong:1933;The Ten Commandments:1956;The Third Man:1949",
}
LABELS = {"based-on-a-true-story": "BASED ON A\nTRUE STORY", "true-crime": "TRUE CRIME",
          "nature-wildlife": "NATURE &\nWILDLIFE", "sports-documentary": "SPORTS\nDOCUMENTARY",
          "artificial-intelligence": "ARTIFICIAL\nINTELLIGENCE", "maffia-gangster": "MAFFIA &\nGANGSTER",
          "satire-parody": "SATIRE &\nPARODY", "sci-fi": "SCI-FI", "k-drama": "K-DRAMA",
          "1950s-before": "1950s &\nBEFORE",
          "2020s": "2020s", "2010s": "2010s", "2000s": "2000s", "1990s": "1990s",
          "1980s": "1980s", "1970s": "1970s", "1960s": "1960s"}

# ---- nieuwe titels: tijdelijk erbij, alleen blijvende hits blijven ----
NEW_DAYS = 183                          # ongeveer 6 maanden na de release
NEW_VOTES = {"movie": 1500, "tv": 500}  # "erg populair" (TMDB-stemmen)
NEW_RATING = 6.5
ALLTIME = {"movie": (6000, 7.0), "tv": (2500, 7.5)}   # (stemmen, score) om daarna te blijven
ASIAN = {"ja", "ko", "zh", "cn", "th", "hi", "ta", "te", "ml", "kn", "bn", "id", "vi", "tl", "ms"}

def get(path, **p):
    r = requests.get("https://api.themoviedb.org/3" + path,
                     params={"api_key": os.environ["TMDB_API_KEY"], **p}, timeout=30)
    r.raise_for_status()
    return r.json()

INFO = {}
def info(kind, ident):
    if (kind, ident) not in INFO:
        INFO[kind, ident] = get(f"/{kind}/{ident}", append_to_response="keywords")
    return INFO[kind, ident]

def released(d):
    return d.get("release_date") or d.get("first_air_date") or ""

def allowed(cat, d):
    """Geen animatie of Aziatisch, behalve waar dat hoort."""
    genres = {g["id"] for g in d.get("genres", [])}
    lang = d.get("original_language")
    if cat == "k-drama":
        return lang == "ko" and 16 not in genres
    if 16 in genres and cat not in ("animation", "family"):
        return False
    return lang not in ASIAN or (cat in ("animation", "family") and 16 in genres)

def classify(kind, d):
    """Precies een categorie per nieuwe titel: de meest typerende."""
    g = {x["id"] for x in d.get("genres", [])}
    k = d.get("keywords", {})
    words = {x["name"].lower() for x in k.get("keywords", k.get("results", []))}
    lang = d.get("original_language")
    if 16 in g:
        return "animation"
    if lang == "ko" and kind == "tv":
        return "k-drama"
    if lang in ASIAN:
        return None
    if 99 in g:
        if words & {"sports", "sport", "sports documentary"}: return "sports-documentary"
        if "true crime" in words: return "true-crime"
        if words & {"wildlife", "nature documentary"}: return "nature-wildlife"
        return "documentary"
    if 10764 in g:
        return "reality-tv"
    if g & {10763, 10767, 10766}:                     # nieuws, talkshow, soap
        return None
    if lang == "nl":
        return "nederlands"
    themes = (("superhero", {"superhero"}), ("christmas", {"christmas"}), ("time-loop", {"time loop"}),
              ("serial-killer", {"serial killer"}), ("whodunit", {"whodunit"}), ("spy", {"spy", "secret agent"}),
              ("maffia-gangster", {"mafia", "gangster"}), ("biography", {"biography"}),
              ("sports", {"sports", "sport"}))
    for cat, keys in themes:
        if words & keys:
            return cat
    if {35, 10749} <= g:
        return "romcom"
    for gid, cat in ((27, "horror"), (37, "western"), (10752, "war"), (10768, "war"), (10402, "music"),
                     (10749, "romance"), (878, "sci-fi"), (10765, "sci-fi"), (14, "fantasy"), (10751, "family"),
                     (28, "action"), (10759, "action"), (53, "thriller"), (9648, "mystery"), (80, "crime"),
                     (12, "adventure"), (36, "historical"), (35, "comedy"), (18, "drama")):
        if gid in g:
            return cat
    return None

def find_new(state):
    """Voegt erg populaire releases toe en verwijdert verlopen titels."""
    auto = state.setdefault("auto", {})
    since = (TODAY - dt.timedelta(days=NEW_DAYS)).isoformat()
    known = {t.rsplit(":", 1)[0].lstrip("~").lower()
             for c, v in CURATED.items() if not c[:4].isdigit() for t in v.split(";")}
    for kind, date in (("movie", "primary_release_date"), ("tv", "first_air_date")):
        for page in (1, 2, 3):
            hits = get(f"/discover/{kind}", page=page, include_adult="false", sort_by="popularity.desc",
                       **{date + ".gte": since, date + ".lte": TODAY.isoformat(),
                          "vote_count.gte": NEW_VOTES[kind], "vote_average.gte": NEW_RATING})["results"]
            for x in hits:
                key = f"{kind}:{x['id']}"
                if key in auto or str(x.get("title") or x.get("name")).lower() in known:
                    continue
                cat = classify(kind, info(kind, x["id"]))
                if cat:
                    auto[key] = cat
    for key in list(auto):
        kind, ident = key.split(":")
        try:
            d = info(kind, int(ident))
        except requests.RequestException:
            continue
        if not stays(kind, d):
            del auto[key]

def stays(kind, d):
    if released(d) >= (TODAY - dt.timedelta(days=NEW_DAYS)).isoformat():
        return True
    votes, rating = ALLTIME[kind]
    return d.get("vote_count", 0) >= votes and d.get("vote_average", 0) >= rating

def resolve(key):
    """'Titel:jaar' of 'movie:123' -> (soort, id)."""
    kind, _, num = key.partition(":")
    if kind in ("movie", "tv") and num.isdigit():
        return kind, int(num)
    title, year = key.rsplit(":", 1)
    kind = "tv" if title.startswith("~") else "movie"
    title = title.lstrip("~")
    param = "first_air_date_year" if kind == "tv" else "primary_release_year"
    hits = get(f"/search/{kind}", query=title, **{param: year})["results"]
    hits = hits or get(f"/search/{kind}", query=title)["results"]
    if not hits:
        return None
    exact = [h for h in hits if title.lower() in
             (str(h.get(k, "")).lower() for k in ("title", "name", "original_title", "original_name"))]
    return kind, (exact or hits)[0]["id"]

def scene(kind, ident, turn):
    """Groot beeld zonder tekst; wisselt per keer dat de titel terugkomt."""
    imgs = get(f"/{kind}/{ident}/images", include_image_language="null")["backdrops"]
    imgs = [i for i in imgs if i["width"] >= 1280]
    if not imgs:
        return None
    imgs.sort(key=lambda i: (-i.get("vote_average", 0), -i.get("vote_count", 0)))
    r = requests.get("https://image.tmdb.org/t/p/original" + imgs[turn % min(len(imgs), 6)]["file_path"],
                     timeout=60)
    r.raise_for_status()
    return Image.open(io.BytesIO(r.content)).convert("RGB")

FONT_URL = "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf"

def load_font(size=SIZE, path="/tmp/Montserrat.ttf"):
    if not os.path.exists(path):
        r = requests.get(FONT_URL, timeout=60)
        r.raise_for_status()
        open(path, "wb").write(r.content)
    font = ImageFont.truetype(path, size)
    font.set_variation_by_name("SemiBold")
    return font

def compose(img, cat):
    label = LABELS.get(cat, cat.replace("-", " ").upper())
    img = ImageOps.fit(img, (W, H), Image.LANCZOS, centering=(0.5, 0.35))
    black = Image.new("RGB", (W, H), (0, 0, 0))
    bottom = Image.new("L", (1, H))
    bottom.putdata([int(235 * max(0, (y / H - 0.4) / 0.6)) for y in range(H)])
    left = Image.new("L", (W, 1))
    left.putdata([int(150 * max(0, 1 - x / (W * 0.6))) for x in range(W)])
    for mask in (bottom, left):
        img.paste(black, (0, 0), mask.resize((W, H)))
    draw = ImageDraw.Draw(img)
    lines = label.split("\n")
    if cat == "1950s-before":
        parts = [(lines[0], DECADE_SIZE, BASE - 190), (lines[1], SUB_SIZE, BASE)]
    elif cat[:4].isdigit():
        parts = [(label, DECADE_SIZE, BASE)]
    else:
        parts = [(t, SIZE, BASE - (len(lines) - 1 - i) * LINE) for i, t in enumerate(lines)]
    for text, size, y in parts:
        draw.text((LEFT, y), text, font=load_font(size), fill="white", anchor="ls")
    return img

def pick(cat, s, pool, blocked):
    """Langst niet getoonde titel die nergens anders in beeld is."""
    pool.sort(key=lambda k: (s["used"].get(k, ""), hashlib.md5((cat + k).encode()).hexdigest()))
    for key in pool:
        try:
            hit = resolve(key)
            ident = hit and f"{hit[0]}:{hit[1]}"
            if not hit or ident in blocked or ident == s.get("shown"):
                continue
            d = info(*hit)
            if not allowed(cat, d):
                continue
            # ook vaste titels van na 2024 vallen af als ze geen blijvende hit blijken
            year = released(d)[:4]
            if year >= "2025" and not stays(hit[0], d):
                continue
            img = scene(*hit, s["count"].get(key, 0))
            if img is None:
                continue
            compose(img, cat).save(f"scenes/{cat}.jpg", quality=90)
            s["used"][key] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
            s["count"][key] = s["count"].get(key, 0) + 1
            s["shown"] = ident
            print(cat, "->", key)
            return ident
        except Exception as e:
            print(cat, key, "overslaan:", type(e).__name__)
    return None

def main():
    state = json.load(open("state.json")) if os.path.exists("state.json") else {}
    if state.get("v") != 3:
        state = {"v": 3}
    os.makedirs("scenes", exist_ok=True)
    try:
        find_new(state)
    except Exception as e:
        print("nieuwe titels overslaan:", type(e).__name__)
    cats = sorted(CURATED, key=lambda c: c[:4].isdigit())     # eerst genres/thema's, dan jaartallen
    shown, failed = set(), []
    for i, cat in enumerate(cats):
        s = state.setdefault(cat, {"used": {}, "count": {}})
        pool = CURATED[cat].split(";")
        pool += [k for k, c in state.get("auto", {}).items()
                 if c == cat or (cat == "2020s" and c not in ("reality-tv", "documentary"))]
        # ook beelden die later in deze run nog blijven staan als er iets misgaat
        waiting = {state.get(c, {}).get("shown") for c in cats[i + 1:]}
        ident = pick(cat, s, pool, shown | waiting)
        if ident:
            shown.add(ident)
        else:
            failed.append(cat)
            shown.add(s.get("shown"))
    json.dump(state, open("state.json", "w"), indent=1)
    if failed:
        raise SystemExit("Mislukt: " + ", ".join(failed))

if __name__ == "__main__":
    main()
