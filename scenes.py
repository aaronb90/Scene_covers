import datetime as dt, hashlib, io, json, os, requests
from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H, SIZE, LEFT, BASE, LINE = 1920, 1080, 167, 131, 976, 150
TODAY = dt.date.today()

# "Titel:jaar" (series beginnen met ~). Pas gerust aan.
CURATED = {
# genres
"comedy": "The Hangover:2009;~Mr. Bean:1990;Superbad:2007;Dumb and Dumber:1994;Home Alone:1990;Mrs. Doubtfire:1993;Anchorman: The Legend of Ron Burgundy:2004;Step Brothers:2008;Bridesmaids:2011;Mean Girls:2004;Ace Ventura: Pet Detective:1994;Liar Liar:1997;Meet the Parents:2000;21 Jump Street:2012;Zoolander:2001;~Friends:1994;~The Office:2005;Wedding Crashers:2005;Tropic Thunder:2008;Borat:2006;Napoleon Dynamite:2004;Old School:2003;The Other Guys:2010;Dodgeball: A True Underdog Story:2004;Game Night:2018",
"action": "Mad Max: Fury Road:2015;Die Hard:1988;John Wick:2014;The Dark Knight:2008;Mission: Impossible - Fallout:2018;Casino Royale:2006;Kill Bill: Vol. 1:2003;Lethal Weapon:1987;Speed:1994;The Bourne Ultimatum:2007;Face/Off:1997;Furious 7:2015;Extraction:2020;John Wick: Chapter 4:2023;The Raid:2011;Taken:2008;Nobody:2021;The Equalizer:2014;Die Hard with a Vengeance:1995;Mission: Impossible - Rogue Nation:2015;Bad Boys:1995;The Rock:1996",
"thriller": "Se7en:1995;The Silence of the Lambs:1991;Gone Girl:2014;Prisoners:2013;Shutter Island:2010;No Country for Old Men:2007;Nightcrawler:2014;Zodiac:2007;The Fugitive:1993;Sicario:2015;Cape Fear:1991;Basic Instinct:1992;Collateral:2004;Uncut Gems:2019;Rear Window:1954;Misery:1990;Taken:2008;Panic Room:2002;Phone Booth:2003;The Girl on the Train:2016;Wind River:2017",
"crime": "The Godfather:1972;Pulp Fiction:1994;Goodfellas:1990;Scarface:1983;The Departed:2006;Heat:1995;City of God:2002;Casino:1995;Reservoir Dogs:1992;American Gangster:2007;The Usual Suspects:1995;L.A. Confidential:1997;Snatch:2000;Ocean's Eleven:2001;The Irishman:2019;Catch Me If You Can:2002;~Breaking Bad:2008;~Peaky Blinders:2013;~Narcos:2015;~The Sopranos:1999;~The Wire:2002",
"mystery": "Knives Out:2019;Shutter Island:2010;Se7en:1995;Memento:2000;Gone Girl:2014;Zodiac:2007;Vertigo:1958;Chinatown:1974;Mulholland Drive:2001;The Da Vinci Code:2006;Murder on the Orient Express:2017;Glass Onion:2022;~Twin Peaks:1990;~Sherlock:2010;The Girl with the Dragon Tattoo:2011;Death on the Nile:2022;~Broadchurch:2013;~True Detective:2014;~Mare of Easttown:2021;The Pale Blue Eye:2022;Searching:2018",
"nordic-noir": "The Girl with the Dragon Tattoo:2009;The Girl with the Dragon Tattoo:2011;~The Bridge:2011;~The Killing:2007;~Trapped:2015;~Wallander:2008;Insomnia:1997;Headhunters:2011;The Keeper of Lost Causes:2013;A Conspiracy of Faith:2016;The Absent One:2014;Wind River:2017;~The Chestnut Man:2021",
"drama": "The Shawshank Redemption:1994;Forrest Gump:1994;Titanic:1997;The Green Mile:1999;Schindler's List:1993;Fight Club:1999;Good Will Hunting:1997;Dead Poets Society:1989;Whiplash:2014;The Pursuit of Happyness:2006;A Beautiful Mind:2001;Joker:2019;Oppenheimer:2023;12 Angry Men:1957;One Flew Over the Cuckoo's Nest:1975;American Beauty:1999;The Social Network:2010;Rain Man:1988;Million Dollar Baby:2004;~Succession:2018;~The Crown:2016",
"documentary": "Free Solo:2018;March of the Penguins:2005;Super Size Me:2004;Fahrenheit 9/11:2004;An Inconvenient Truth:2006;Blackfish:2013;Senna:2010;My Octopus Teacher:2020;This Is It:2009;The Social Dilemma:2020;Food, Inc.:2009;The Great Hack:2019;Seaspiracy:2021;The Tinder Swindler:2022;Diego Maradona:2019;~Planet Earth:2006;~Planet Earth II:2016;~Our Planet:2019;~The Last Dance:2020;~Making a Murderer:2015;~Tiger King:2020;~Formula 1: Drive to Survive:2019;~Beckham:2023;~Cosmos: A Spacetime Odyssey:2014;~Chef's Table:2015;~Conversations with a Killer: The Ted Bundy Tapes:2019;~Don't F**k with Cats: Hunting an Internet Killer:2019",
"biography": "Oppenheimer:2023;Michael:2026;Bohemian Rhapsody:2018;The Wolf of Wall Street:2013;The Social Network:2010;Catch Me If You Can:2002;A Beautiful Mind:2001;Schindler's List:1993;Braveheart:1995;Lincoln:2012;The King's Speech:2010;Elvis:2022;Rocketman:2019;The Theory of Everything:2014;The Imitation Game:2014;Ray:2004;Walk the Line:2005;Ali:2001;Gandhi:1982;Amadeus:1984;Steve Jobs:2015",
"historical": "Gladiator:2000;Braveheart:1995;Ben-Hur:1959;Spartacus:1960;Napoleon:2023;Kingdom of Heaven:2005;Troy:2004;Lincoln:2012;Amadeus:1984;Lawrence of Arabia:1962;Elizabeth:1998;The Last Samurai:2003;Apocalypto:2006;12 Years a Slave:2013;The Favourite:2018;~Chernobyl:2019;~The Crown:2016;~Vikings:2013;~Shogun:2024;The Northman:2022;~Rome:2005;~The Last Kingdom:2015",
"war": "Saving Private Ryan:1998;1917:2019;Dunkirk:2017;Apocalypse Now:1979;Full Metal Jacket:1987;Platoon:1986;Hacksaw Ridge:2016;The Pianist:2002;Schindler's List:1993;Black Hawk Down:2001;Fury:2014;The Thin Red Line:1998;Das Boot:1981;Letters from Iwo Jima:2006;All Quiet on the Western Front:2022;American Sniper:2014;The Hurt Locker:2008;Enemy at the Gates:2001;~Band of Brothers:2001;~The Pacific:2010;The Longest Day:1962",
"adventure": "Raiders of the Lost Ark:1981;Jurassic Park:1993;The Lord of the Rings: The Fellowship of the Ring:2001;Pirates of the Caribbean: The Curse of the Black Pearl:2003;Indiana Jones and the Last Crusade:1989;The Mummy:1999;The Goonies:1985;Jumanji:1995;Life of Pi:2012;Cast Away:2000;The Revenant:2015;King Kong:2005;National Treasure:2004;The Jungle Book:2016;Uncharted:2022;Jumanji: Welcome to the Jungle:2017;Indiana Jones and the Temple of Doom:1984;The Lost City of Z:2017;Pirates of the Caribbean: Dead Man's Chest:2006;The Mummy Returns:2001",
"sports": "Rocky:1976;Raging Bull:1980;Creed:2015;Remember the Titans:2000;Moneyball:2011;Rush:2013;Ford v Ferrari:2019;The Fighter:2010;Coach Carter:2005;Friday Night Lights:2004;Any Given Sunday:1999;The Blind Side:2009;Warrior:2011;King Richard:2021;Challengers:2024;F1:2025;Cool Runnings:1993;Slap Shot:1977;~Ted Lasso:2020;Southpaw:2015;Miracle:2004",
"romance": "Titanic:1997;The Notebook:2004;Pride & Prejudice:2005;La La Land:2016;Casablanca:1942;Dirty Dancing:1987;Pretty Woman:1990;Romeo + Juliet:1996;Notting Hill:1999;Before Sunrise:1995;Brokeback Mountain:2005;Atonement:2007;A Star Is Born:2018;Call Me by Your Name:2017;The Fault in Our Stars:2014;~Bridgerton:2020;~Outlander:2014;Dear John:2010;The Vow:2012;Me Before You:2016",
"sci-fi": "Interstellar:2014;Blade Runner 2049:2017;Dune:2021;The Matrix:1999;Alien:1979;Star Wars:1977;2001: A Space Odyssey:1968;Arrival:2016;The Terminator:1984;Avatar:2009;Gravity:2013;The Martian:2015;District 9:2009;Minority Report:2002;Ex Machina:2015;Edge of Tomorrow:2014;~Stranger Things:2016;~The Mandalorian:2019;Moon:2009;Dune: Part Two:2024",
"fantasy": "The Lord of the Rings: The Return of the King:2003;Harry Potter and the Philosopher's Stone:2001;Harry Potter and the Prisoner of Azkaban:2004;The Hobbit: An Unexpected Journey:2012;Pan's Labyrinth:2006;The Chronicles of Narnia: The Lion, the Witch and the Wardrobe:2005;The Princess Bride:1987;Stardust:2007;Alice in Wonderland:2010;Fantastic Beasts and Where to Find Them:2016;The NeverEnding Story:1984;Wicked:2024;Maleficent:2014;~Game of Thrones:2011;~House of the Dragon:2022;~The Witcher:2019;~The Lord of the Rings: The Rings of Power:2022;The Lord of the Rings: The Two Towers:2002;Harry Potter and the Goblet of Fire:2005;Snow White and the Huntsman:2012",
"horror": "The Shining:1980;It:2017;The Exorcist:1973;Halloween:1978;A Nightmare on Elm Street:1984;Scream:1996;The Conjuring:2013;Hereditary:2018;A Quiet Place:2018;Saw:2004;The Ring:2002;Poltergeist:1982;The Thing:1982;28 Days Later:2002;Midsommar:2019;Insidious:2010;Sinners:2025;Nosferatu:2024;~The Haunting of Hill House:2018;The Babadook:2014;Sinister:2012;Talk to Me:2023",
"western": "The Good, the Bad and the Ugly:1966;Once Upon a Time in the West:1968;Django Unchained:2012;Unforgiven:1992;Dances with Wolves:1990;True Grit:2010;Tombstone:1993;3:10 to Yuma:2007;The Magnificent Seven:2016;The Magnificent Seven:1960;For a Few Dollars More:1965;A Fistful of Dollars:1964;The Searchers:1956;High Noon:1952;Butch Cassidy and the Sundance Kid:1969;The Hateful Eight:2015;The Wild Bunch:1969;~Yellowstone:2018;~1883:2021;Open Range:2003;Hostiles:2017;~Deadwood:2004",
"family": "Home Alone:1990;The Lion King:1994;Toy Story:1995;E.T. the Extra-Terrestrial:1982;Paddington 2:2017;Matilda:1996;Jumanji:1995;Mary Poppins:1964;The Wizard of Oz:1939;Finding Nemo:2003;Up:2009;Coco:2017;Frozen:2013;Shrek:2001;Harry Potter and the Chamber of Secrets:2002;Charlie and the Chocolate Factory:2005;Wonka:2023;Night at the Museum:2006;Hook:1991;Inside Out:2015",
"animation": "Spirited Away:2001;The Lion King:1994;Toy Story:1995;Shrek:2001;Finding Nemo:2003;Up:2009;WALL·E:2008;Coco:2017;Spider-Man: Into the Spider-Verse:2018;Ratatouille:2007;Monsters, Inc.:2001;The Incredibles:2004;Frozen:2013;How to Train Your Dragon:2010;Zootopia:2016;Inside Out:2015;Your Name.:2016;Aladdin:1992;Beauty and the Beast:1991;~Arcane:2021;~The Simpsons:1989",
"music": "Bohemian Rhapsody:2018;Michael:2026;Elvis:2022;Rocketman:2019;A Star Is Born:2018;Whiplash:2014;La La Land:2016;8 Mile:2002;The Greatest Showman:2017;Walk the Line:2005;Ray:2004;School of Rock:2003;Straight Outta Compton:2015;Grease:1978;Mamma Mia!:2008;Amadeus:1984;Purple Rain:1984;This Is Spinal Tap:1984;Almost Famous:2000;Sing Street:2016;A Complete Unknown:2024",
"nederlands": "Zwartboek:2006;Turks fruit:1973;Soldaat van Oranje:1977;Oorlogswinter:2008;De Tweeling:2002;Karakter:1997;Antonia:1995;Flodder:1986;Amsterdamned:1988;New Kids Turbo:2010;Gooische Vrouwen:2011;Michiel de Ruyter:2015;De Slag om de Schelde:2020;Alles is Liefde:2007;Abel:1986;Borgman:2013;Spoorloos:1988;De lift:1983;~Penoza:2010;~Undercover:2019;~Mocro Maffia:2018",
# thema's
"based-on-a-true-story": "Schindler's List:1993;The Wolf of Wall Street:2013;Catch Me If You Can:2002;Goodfellas:1990;The Revenant:2015;Spotlight:2015;12 Years a Slave:2013;Argo:2012;Apollo 13:1995;The Impossible:2012;Hacksaw Ridge:2016;Rush:2013;Ford v Ferrari:2019;The Blind Side:2009;Captain Phillips:2013;Sully:2016;127 Hours:2010;Lone Survivor:2013;Society of the Snow:2023;~Chernobyl:2019;~Narcos:2015",
"true-crime": "~Making a Murderer:2015;~The Jinx: The Life and Deaths of Robert Durst:2015;~Tiger King:2020;~Don't F**k with Cats: Hunting an Internet Killer:2019;~The Staircase:2004;~Conversations with a Killer: The Ted Bundy Tapes:2019;~The Keepers:2017;~Wild Wild Country:2018;~Evil Genius:2018;~American Murder: Gabby Petito:2025;American Murder: The Family Next Door:2020;The Tinder Swindler:2022;Amanda Knox:2016;The Thin Blue Line:1988;Abducted in Plain Sight:2017;Dear Zachary: A Letter to a Son About His Father:2008;~Night Stalker: The Hunt for a Serial Killer:2021;~Worst Roommate Ever:2022;~Murdaugh Murders: A Southern Scandal:2023;~The Puppet Master: Hunting the Ultimate Conman:2022;~I'll Be Gone in the Dark:2020;There's Something Wrong with Aunt Diane:2011",
"mindfuck": "Inception:2010;Fight Club:1999;Memento:2000;Shutter Island:2010;Mulholland Drive:2001;Donnie Darko:2001;The Matrix:1999;Black Swan:2010;The Prestige:2006;Tenet:2020;Coherence:2013;Predestination:2014;Enemy:2014;~Dark:2017;~Severance:2022",
"plot-twist": "The Sixth Sense:1999;The Usual Suspects:1995;Fight Club:1999;Se7en:1995;The Others:2001;Gone Girl:2014;The Prestige:2006;Shutter Island:2010;Primal Fear:1996;Psycho:1960;Planet of the Apes:1968;Saw:2004;The Village:2004;Arrival:2016;The Game:1997;Now You See Me:2013;Knives Out:2019;Unbreakable:2000;The Departed:2006;Memento:2000",
"serial-killer": "The Silence of the Lambs:1991;Se7en:1995;Zodiac:2007;American Psycho:2000;Psycho:1960;Monster:2003;Red Dragon:2002;Hannibal:2001;The Bone Collector:1999;Copycat:1995;Longlegs:2024;Halloween:1978;Scream:1996;Prisoners:2013;The House That Jack Built:2018;~Dexter:2006;~Mindhunter:2017;~Hannibal:2013;~You:2018;Kiss the Girls:1997",
"spy": "Skyfall:2012;Casino Royale:2006;Goldfinger:1964;Mission: Impossible:1996;Mission: Impossible - Ghost Protocol:2011;The Bourne Identity:2002;Tinker Tailor Soldier Spy:2011;Kingsman: The Secret Service:2015;Bridge of Spies:2015;Atomic Blonde:2017;Salt:2010;Spy Game:2001;Argo:2012;Munich:2005;True Lies:1994;North by Northwest:1959;GoldenEye:1995;~Homeland:2011;~Slow Horses:2022;~The Americans:2013;~The Night Agent:2023",
"whodunit": "Knives Out:2019;Glass Onion:2022;Murder on the Orient Express:2017;Murder on the Orient Express:1974;Death on the Nile:2022;Clue:1985;Gosford Park:2001;The Usual Suspects:1995;See How They Run:2022;A Haunting in Venice:2023;The Name of the Rose:1986;Identity:2003;The Hateful Eight:2015;Scream:1996;Wake Up Dead Man:2025;Death on the Nile:1978;~Only Murders in the Building:2021;~Broadchurch:2013;~The Residence:2025;~The White Lotus:2021",
"sports-documentary": "Senna:2010;Free Solo:2018;Icarus:2017;Hoop Dreams:1994;When We Were Kings:1996;Diego Maradona:2019;14 Peaks: Nothing Is Impossible:2021;The Dawn Wall:2017;~The Last Dance:2020;~Formula 1: Drive to Survive:2019;~Beckham:2023;~Sunderland 'Til I Die:2018;~Welcome to Wrexham:2022;~Break Point:2023",
"road-trip": "Thelma & Louise:1991;Little Miss Sunshine:2006;Rain Man:1988;Into the Wild:2007;Green Book:2018;Easy Rider:1969;Mad Max: Fury Road:2015;Dumb and Dumber:1994;We're the Millers:2013;Due Date:2010;Road Trip:2000;Planes, Trains and Automobiles:1987;Zombieland:2009;Logan:2017;The Motorcycle Diaries:2004;Nebraska:2013;Paris, Texas:1984;Almost Famous:2000;Tommy Boy:1995;RV:2006",
"nature-wildlife": "March of the Penguins:2005;My Octopus Teacher:2020;Oceans:2009;Earth:2007;African Cats:2011;Chimpanzee:2012;Bears:2014;Born in China:2016;The Elephant Queen:2019;Virunga:2014;Grizzly Man:2005;~Planet Earth:2006;~Planet Earth II:2016;~Planet Earth III:2023;~Blue Planet II:2017;~Our Planet:2019;~Frozen Planet:2011;~Dynasties:2018;~Africa:2013;~Prehistoric Planet:2022",
"time-loop": "Groundhog Day:1993;Edge of Tomorrow:2014;Source Code:2011;Palm Springs:2020;Happy Death Day:2017;Happy Death Day 2U:2019;Looper:2012;Triangle:2009;Run Lola Run:1998;Boss Level:2021;ARQ:2016;Before I Fall:2017;The Map of Tiny Perfect Things:2021;Predestination:2014;Tenet:2020;Timecrimes:2007;12 Monkeys:1995;Doctor Strange:2016;Naked:2017;~Russian Doll:2019;~Dark:2017",
"legal-drama": "12 Angry Men:1957;A Few Good Men:1992;To Kill a Mockingbird:1962;Erin Brockovich:2000;A Time to Kill:1996;Philadelphia:1993;The Lincoln Lawyer:2011;The Trial of the Chicago 7:2020;Primal Fear:1996;Anatomy of a Fall:2023;My Cousin Vinny:1992;~Better Call Saul:2015;~Suits:2011;~The Lincoln Lawyer:2022",
"maffia-gangster": "The Godfather:1972;The Godfather Part II:1974;Goodfellas:1990;Casino:1995;Scarface:1983;The Departed:2006;The Untouchables:1987;Donnie Brasco:1997;Once Upon a Time in America:1984;American Gangster:2007;Gangs of New York:2002;The Irishman:2019;Road to Perdition:2002;Public Enemies:2009;Legend:2015;Carlito's Way:1993;A Bronx Tale:1993;~The Sopranos:1999;~Peaky Blinders:2013;~Boardwalk Empire:2010;~Gomorrah:2014",
"holiday": "Home Alone:1990;National Lampoon's Vacation:1983;The Holiday:2006;Love Actually:2003;Mamma Mia!:2008;Mr. Bean's Holiday:2007;Forgetting Sarah Marshall:2008;Couples Retreat:2009;Just Go with It:2011;Blended:2014;Ticket to Paradise:2022;Planes, Trains and Automobiles:1987;Valentine's Day:2010;New Year's Eve:2011;Four Christmases:2008;Roman Holiday:1953;EuroTrip:2004;The Inbetweeners Movie:2011;Vacation:2015;Johnny English Reborn:2011",
"summer": "Jaws:1975;Dirty Dancing:1987;Grease:1978;Mamma Mia!:2008;Call Me by Your Name:2017;Stand by Me:1986;The Sandlot:1993;Superbad:2007;Adventureland:2009;The Way Way Back:2013;Dazed and Confused:1993;500 Days of Summer:2009;The Parent Trap:1998;Grown Ups:2010;Project X:2012;Spring Breakers:2013;The Beach:2000;I Know What You Did Last Summer:1997;~The Summer I Turned Pretty:2022;~Outer Banks:2020;American Pie 2:2001",
"artificial-intelligence": "Ex Machina:2015;Her:2013;Blade Runner:1982;Blade Runner 2049:2017;2001: A Space Odyssey:1968;The Terminator:1984;The Matrix:1999;A.I. Artificial Intelligence:2001;I, Robot:2004;M3GAN:2023;The Creator:2023;Transcendence:2014;WarGames:1983;Chappie:2015;Upgrade:2018;TRON: Legacy:2010;Mission: Impossible - Dead Reckoning Part One:2023;~Westworld:2016;~Black Mirror:2011;Automata:2014",
"satire-parody": "Dr. Strangelove:1964;The Truman Show:1998;Don't Look Up:2021;Jojo Rabbit:2019;Borat:2006;Tropic Thunder:2008;Airplane!:1980;The Naked Gun:1988;Hot Shots!:1991;Scary Movie:2000;Monty Python's Life of Brian:1979;Austin Powers: International Man of Mystery:1997;Idiocracy:2006;Thank You for Smoking:2005;Network:1976;The Menu:2022;Barbie:2023;Starship Troopers:1997;~The Boys:2019;~Veep:2012;In the Loop:2009",
"christmas": "Home Alone:1990;Home Alone 2: Lost in New York:1992;Love Actually:2003;Elf:2003;How the Grinch Stole Christmas:2000;The Santa Clause:1994;It's a Wonderful Life:1946;The Holiday:2006;Miracle on 34th Street:1994;National Lampoon's Christmas Vacation:1989;Jingle All the Way:1996;The Christmas Chronicles:2018;The Family Stone:2005;Christmas with the Kranks:2004;Deck the Halls:2006;Last Christmas:2019;Daddy's Home 2:2017;Scrooged:1988;Spirited:2022;Office Christmas Party:2016;Fred Claus:2007;The Night Before:2015",
"superhero": "The Dark Knight:2008;Avengers: Endgame:2019;The Avengers:2012;Iron Man:2008;Spider-Man:2002;Spider-Man: No Way Home:2021;Black Panther:2018;Logan:2017;Deadpool:2016;Guardians of the Galaxy:2014;Superman:2025;Superman:1978;Batman:1989;The Batman:2022;Wonder Woman:2017;X-Men:2000;Thor: Ragnarok:2017;Doctor Strange:2016;Joker:2019;~The Boys:2019;~Loki:2021",
"romcom": "Notting Hill:1999;Pretty Woman:1990;When Harry Met Sally...:1989;10 Things I Hate About You:1999;Crazy, Stupid, Love.:2011;The Proposal:2009;How to Lose a Guy in 10 Days:2003;Bridget Jones's Diary:2001;50 First Dates:2004;Hitch:2005;You've Got Mail:1998;Sleepless in Seattle:1993;The Holiday:2006;Crazy Rich Asians:2018;Anyone But You:2023;The Ugly Truth:2009;27 Dresses:2008;Friends with Benefits:2011;~Emily in Paris:2020;Set It Up:2018;The Wedding Planner:2001;What Women Want:2000;Maid in Manhattan:2002;Clueless:1995",
"social-issues": "Do the Right Thing:1989;American History X:1998;Crash:2005;The Help:2011;12 Years a Slave:2013;BlacKkKlansman:2018;Moonlight:2016;Philadelphia:1993;City of God:2002;Slumdog Millionaire:2008;Nomadland:2021;The Florida Project:2017;Milk:2008;Hidden Figures:2016;Just Mercy:2019;Green Book:2018;Joker:2019;~The Wire:2002;~Adolescence:2025;Precious:2009;Spotlight:2015",
"conspiracy": "JFK:1991;All the President's Men:1976;The Da Vinci Code:2006;Angels & Demons:2009;Enemy of the State:1998;Conspiracy Theory:1997;The Parallax View:1974;Three Days of the Condor:1975;The Manchurian Candidate:2004;Capricorn One:1977;Snowden:2016;Michael Clayton:2007;Shooter:2007;The Bourne Supremacy:2004;V for Vendetta:2006;Eyes Wide Shut:1999;They Live:1988;Bugonia:2025;~The X-Files:1993;~Mr. Robot:2015;~Paradise:2025",
"survival": "Cast Away:2000;The Revenant:2015;127 Hours:2010;Gravity:2013;The Martian:2015;Life of Pi:2012;Alive:1993;Society of the Snow:2023;The Grey:2012;Buried:2010;The Impossible:2012;Everest:2015;A Quiet Place:2018;The Shallows:2016;All Is Lost:2013;I Am Legend:2007;The Hunger Games:2012;Fall:2022;~The Last of Us:2023;~Yellowjackets:2021",
"loner": "Taxi Driver:1976;Joker:2019;Drive:2011;Cast Away:2000;I Am Legend:2007;Nightcrawler:2014;Léon: The Professional:1994;Lost in Translation:2003;Her:2013;Moon:2009;Into the Wild:2007;The Batman:2022;Le Samouraï:1967;Blade Runner 2049:2017",
"k-drama": "~Squid Game:2021;~Crash Landing on You:2019;~Guardian: The Lonely and Great God:2016;~Descendants of the Sun:2016;~The Glory:2022;~Vincenzo:2021;~Itaewon Class:2020;~Kingdom:2019;~Extraordinary Attorney Woo:2022;~All of Us Are Dead:2022;~Queen of Tears:2024;~Hotel del Luna:2019;~Goblin:2016;~My Mister:2018;~Signal:2016;~Reply 1988:2015;~Hometown Cha-Cha-Cha:2021;~Moving:2023;~Sweet Home:2020;~Mr. Sunshine:2018;~When Life Gives You Tangerines:2025;~Alchemy of Souls:2022",
"reality-tv": "~Survivor:2000;~Big Brother:2000;~The Traitors:2023;~De Verraders:2021;~Expeditie Robinson:2000;~Love Island:2015;~Too Hot to Handle:2020;~Love Is Blind:2020;~The Amazing Race:2001;~MasterChef:2010;~RuPaul's Drag Race:2009;~The Bachelor:2002;~Keeping Up with the Kardashians:2007;~Selling Sunset:2019;~Queer Eye:2018;~The Voice:2011;~Temptation Island:2001;~The Circle:2020;~Hell's Kitchen:2005;~Squid Game: The Challenge:2023",
# jaartallen
"2020s": "Oppenheimer:2023;Michael:2026;Barbie:2023;Top Gun: Maverick:2022;Dune:2021;Dune: Part Two:2024;Spider-Man: No Way Home:2021;Avatar: The Way of Water:2022;The Batman:2022;Elvis:2022;Sinners:2025;F1:2025;Wicked:2024;Deadpool & Wolverine:2024;No Time to Die:2021;Everything Everywhere All at Once:2022;Killers of the Flower Moon:2023;~House of the Dragon:2022;~Wednesday:2022;~The Last of Us:2023",
"2010s": "Inception:2010;Interstellar:2014;Mad Max: Fury Road:2015;Avengers: Endgame:2019;The Wolf of Wall Street:2013;Django Unchained:2012;La La Land:2016;Joker:2019;The Social Network:2010;Skyfall:2012;Bohemian Rhapsody:2018;Get Out:2017;Gone Girl:2014;Black Panther:2018;Star Wars: The Force Awakens:2015;The Revenant:2015;~Game of Thrones:2011;~Stranger Things:2016;~Peaky Blinders:2013;Whiplash:2014",
"2000s": "Gladiator:2000;The Dark Knight:2008;The Lord of the Rings: The Return of the King:2003;Avatar:2009;Pirates of the Caribbean: The Curse of the Black Pearl:2003;Harry Potter and the Philosopher's Stone:2001;The Departed:2006;No Country for Old Men:2007;Kill Bill: Vol. 1:2003;Spider-Man:2002;The Hangover:2009;Mean Girls:2004;Casino Royale:2006;Inglourious Basterds:2009;The Notebook:2004;Slumdog Millionaire:2008;~Lost:2004;~Prison Break:2005;~The Office:2005;Batman Begins:2005",
"1990s": "Pulp Fiction:1994;Forrest Gump:1994;Titanic:1997;Jurassic Park:1993;The Matrix:1999;The Shawshank Redemption:1994;Goodfellas:1990;Fight Club:1999;Home Alone:1990;Terminator 2: Judgment Day:1991;Se7en:1995;The Silence of the Lambs:1991;Braveheart:1995;Saving Private Ryan:1998;The Truman Show:1998;Independence Day:1996;~Friends:1994;~Twin Peaks:1990;~Baywatch:1989;Heat:1995",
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

# filters voor nieuwe titels: (film, serie); None = dat type niet
def g(m, t): return ({"with_genres": m} if m else None, {"with_genres": t} if t else None)
AUTO = {"comedy": g(35, 35), "action": g(28, 10759), "thriller": g(53, None), "crime": g(80, 80),
        "mystery": g(9648, 9648), "drama": g(18, 18), "documentary": g(99, 99), "historical": g(36, None),
        "war": g(10752, 10768), "adventure": g(12, 10759), "romance": g(10749, None),
        "sci-fi": g(878, 10765), "fantasy": g(14, 10765), "horror": g(27, None), "western": g(37, 37),
        "family": g(10751, 10751), "animation": g(16, 16), "music": g(10402, None),
        "nederlands": ({"with_original_language": "nl"},) * 2,
        "k-drama": (None, {"with_original_language": "ko", "with_genres": 18}),
        "reality-tv": g(None, 10764), "2020s": ({}, {}), "romcom": g("35,10749", None),
        "true-crime": g(99, 99), "sports-documentary": g(99, 99), "nature-wildlife": g(99, 99)}
WORDS = {"nordic-noir": ["nordic noir"], "biography": ["biography"], "sports": ["sports"],
         "based-on-a-true-story": ["based on true story"], "true-crime": ["true crime"],
         "mindfuck": ["mindfuck"], "plot-twist": ["plot twist"], "serial-killer": ["serial killer"],
         "spy": ["spy"], "whodunit": ["whodunit"], "sports-documentary": ["sports documentary"],
         "road-trip": ["road trip"], "nature-wildlife": ["wildlife"], "time-loop": ["time loop"],
         "legal-drama": ["legal drama", "courtroom"], "maffia-gangster": ["mafia", "gangster"],
         "holiday": ["holiday"], "summer": ["summer"], "artificial-intelligence": ["artificial intelligence"],
         "satire-parody": ["satire", "parody"], "christmas": ["christmas"], "superhero": ["superhero"],
         "romcom": ["romantic comedy", "romcom"], "social-issues": ["social issues"],
         "conspiracy": ["conspiracy"], "survival": ["survival"], "loner": ["loner"]}
ASIAN = {"ja", "ko", "zh", "cn", "th", "hi", "ta", "te", "ml", "kn", "bn", "id", "vi", "tl", "ms"}
# nieuwe titels: verplichte genres, en welke genres er verder bij mogen (verder niets)
STRICT = {"comedy": ({35}, set()), "action": ({28, 10759}, {53, 80, 12}),
          "thriller": ({53}, {80, 9648, 18}), "crime": ({80}, {18, 53}), "mystery": ({9648}, {53, 80, 18}),
          "drama": ({18}, set()), "documentary": ({99}, set()), "historical": ({36}, {18, 10752}),
          "war": ({10752, 10768}, {18, 36, 28}), "adventure": ({12, 10759}, {28}),
          "romance": ({10749}, {18}), "sci-fi": ({878, 10765}, {53, 12, 28, 18}),
          "fantasy": ({14, 10765}, {12, 18, 28, 10759}), "horror": ({27}, {53, 9648}),
          "western": ({37}, {18, 28}), "family": ({10751}, {16, 35, 12, 14}),
          "animation": ({16}, {10751, 35, 12, 14}), "music": ({10402}, {18}),
          "romcom": ({35, 10749}, set()), "true-crime": ({99}, {80}),
          "sports-documentary": ({99}, set()), "nature-wildlife": ({99}, {10751}),
          "reality-tv": ({10764}, set())}
# vage thema's: TMDB-trefwoorden zijn hier te onbetrouwbaar, dus alleen de vaste lijst
FIXED_ONLY = {"mindfuck", "plot-twist", "loner", "summer", "holiday", "social-issues",
              "road-trip", "conspiracy", "survival", "whodunit", "legal-drama", "based-on-a-true-story"}

def allowed(cat, x, auto=False):
    genres = set(x.get("genre_ids") or [g["id"] for g in x.get("genres", [])])
    lang = x.get("original_language")
    if 16 in genres and cat not in ("animation", "family"):
        return False
    if lang in ASIAN and cat != "k-drama" and not (cat in ("animation", "family") and 16 in genres):
        return False
    if cat == "k-drama" and lang != "ko":
        return False
    if auto and cat in STRICT:
        need, extra = STRICT[cat]
        have = need & genres
        if not have or (cat == "romcom" and have != need):
            return False
        return genres <= need | extra
    return True

LOW = {"documentary": 300, "nederlands": 30, "k-drama": 100, "reality-tv": 20,
       "sports-documentary": 50, "nature-wildlife": 50}

def get(path, **p):
    r = requests.get("https://api.themoviedb.org/3" + path,
                     params={"api_key": os.environ["TMDB_API_KEY"], **p}, timeout=30)
    r.raise_for_status()
    return r.json()

def newest(cat):
    """Nieuwe, veelbekeken titels van het afgelopen jaar."""
    if cat in FIXED_ONLY:
        return []
    filters = AUTO.get(cat, (None, None))
    if cat in WORDS:
        ids = [str(k["id"]) for w in WORDS[cat]
               for k in get("/search/keyword", query=w)["results"] if k["name"].lower() == w]
        if not ids:
            return []
        base = filters if cat in AUTO else ({}, {})
        filters = tuple(None if f is None else {**f, "with_keywords": "|".join(ids)} for f in base)
    found = []
    for kind, f, date, votes in (("movie", filters[0], "primary_release_date", 1000),
                                 ("tv", filters[1], "first_air_date", 400)):
        if f is None:
            continue
        p = {**f, date + ".gte": (TODAY - dt.timedelta(days=365)).isoformat(),
             date + ".lte": TODAY.isoformat(), "vote_count.gte": LOW.get(cat, votes),
             "vote_average.gte": 6, "sort_by": "popularity.desc", "include_adult": "false"}
        found += [f"{kind}:{x['id']}" for x in get(f"/discover/{kind}", **p)["results"]
                  if allowed(cat, x, auto=True)][:5]
    return found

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

def compose(img, label, font):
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
    for i, line in enumerate(lines):
        y = BASE - (len(lines) - 1 - i) * LINE
        draw.text((LEFT, y), line, font=font, fill="white", anchor="ls")
    return img

FONT_URL = "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf"

def load_font(path="/tmp/Montserrat.ttf"):
    if not os.path.exists(path):
        r = requests.get(FONT_URL, timeout=60)
        r.raise_for_status()
        open(path, "wb").write(r.content)
    font = ImageFont.truetype(path, SIZE)
    font.set_variation_by_name("Medium")
    return font

def main():
    font = load_font()
    state = json.load(open("state.json")) if os.path.exists("state.json") else {}
    os.makedirs("scenes", exist_ok=True)
    failed = []
    for cat, text in CURATED.items():
        s = state.setdefault(cat, {"used": {}, "count": {}, "new": []})
        if s.get("v") != 2:             # oude, te ruime keuzes wissen
            s.clear()
            s.update(v=2, used={}, count={}, new=[])
        try:
            s["new"] += [k for k in newest(cat) if k not in s["new"]]
        except Exception as e:
            print(cat, "nieuwe titels overslaan:", type(e).__name__)
        pool = text.split(";") + s["new"]
        if any(s["used"].get(k) == TODAY.isoformat() for k in pool) and os.path.exists(f"scenes/{cat}.jpg"):
            continue
        # langst niet getoond eerst, verder in vaste willekeurige volgorde
        pool.sort(key=lambda k: (s["used"].get(k, ""), hashlib.md5((cat + k).encode()).hexdigest()))
        recent = sorted(s["used"].items(), key=lambda x: x[1])[-10:]
        shown = {s.get("ids", {}).get(k) for k, _ in recent}
        for key in pool:
            try:
                hit = resolve(key)
                ident = hit and f"{hit[0]}:{hit[1]}"
                if not hit or ident in shown:      # zelfde titel via vaste én nieuwe lijst
                    continue
                if not allowed(cat, get(f"/{hit[0]}/{hit[1]}")):
                    continue
                img = scene(*hit, s["count"].get(key, 0))
                if img is None:
                    continue
                compose(img, LABELS.get(cat, cat.replace("-", " ").upper()), font).save(
                    f"scenes/{cat}.jpg", quality=90)
                s["used"][key] = s["date"] = TODAY.isoformat()
                s["count"][key] = s["count"].get(key, 0) + 1
                s.setdefault("ids", {})[key] = ident
                print(cat, "->", key)
                break
            except Exception as e:
                print(cat, key, "overslaan:", type(e).__name__)
        else:
            failed.append(cat)
    json.dump(state, open("state.json", "w"), indent=1)
    if failed:
        raise SystemExit("Mislukt: " + ", ".join(failed))

if __name__ == "__main__":
    main()
