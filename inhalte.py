# Faltsatz: Schablonen und Wortlisten (DE/EN). Quelle fuer Prototyp und Konzept-Tab.
TYPES = ['person', 'verb', 'adv', 'place', 'time', 'adj', 'excl']

SHORT = {
 'de': {'person': 'Person', 'verb': 'Tunwort', 'adv': 'Wie', 'place': 'Wo', 'time': 'Wann', 'adj': 'Eigenschaft', 'excl': 'Ausruf'},
 'en': {'person': 'Person', 'verb': 'Verb', 'adv': 'How', 'place': 'Where', 'time': 'When', 'adj': 'Adjective', 'excl': 'Exclamation'},
}
LABEL = {
 'de': {'person': 'Person oder Name', 'verb': 'Tunwort in er/sie-Form', 'adv': 'Wie? (Adverb)', 'place': 'Wo? Mit in, im, auf …', 'time': 'Wann?', 'adj': 'Eigenschaft in Grundform', 'excl': 'Ausruf'},
 'en': {'person': 'Person or name', 'verb': 'Doing word, he/she form', 'adv': 'How? (adverb)', 'place': 'Where? With in, at, on …', 'time': 'When?', 'adj': 'Describing word', 'excl': 'Exclamation'},
}
# Beispiele fuer die Doku-Saetze (1. Vorkommen = festes App-Beispiel)
EX = {
 'de': {'person': ['Oma Erna', 'Onkel Klaus', 'der Pfarrer'], 'verb': ['tanzt', 'singt'], 'adv': ['heimlich', 'laut'], 'place': ['im Keller', 'im Zoo'], 'time': ['am Montag'], 'adj': ['müde', 'grün'], 'excl': ['Hurra!']},
 'en': {'person': ['Grandma Edna', 'Uncle Klaus', 'the vicar'], 'verb': ['dances', 'sings'], 'adv': ['secretly', 'loudly'], 'place': ['in the cellar', 'at the zoo'], 'time': ['on Monday'], 'adj': ['sleepy', 'green'], 'excl': ['Hooray!']},
}
# {n} = Baustein n, {nc} = Baustein n mit grossem Anfangsbuchstaben
TPL = {
 'de': [
  (['time', 'verb', 'person', 'adv', 'place'], '{0} {1} {2} {3} {4}.'),
  (['person', 'verb', 'place', 'time', 'adj'], '{0} {1} {2}, denn {3} ist alles {4}.'),
  (['person', 'verb', 'adv', 'person', 'excl'], '{0} {1} {2}, bis {3} „{4}“ ruft.'),
  (['time', 'verb', 'person', 'place', 'excl'], '{0} {1} {2} {3} und ruft: „{4}“'),
  (['person', 'adj', 'adj', 'verb', 'time', 'place'], '{0} ist {1}, {2} und {3} {4} {5}.'),
  (['person', 'verb', 'adv', 'place', 'person', 'adj'], '{0} {1} {2} {3}, weil {4} {5} ist.'),
  (['person', 'verb', 'place', 'person', 'adv', 'verb'], '{0} {1} {2}, während {3} {4} {5}.'),
  (['place', 'verb', 'person', 'adv', 'person', 'adj'], '{0} {1} {2} {3}, denn {4} ist {5}.'),
  (['person', 'person', 'adj', 'verb', 'person', 'place'], '{0} und {1} sind {2}, also {3} {4} {5}.'),
  (['excl', 'person', 'place', 'person', 'adv', 'verb'], '„{0}“, ruft {1} {2}, als {3} {4} {5}.'),
  (['time', 'person', 'adj', 'verb', 'adv', 'place'], '{0} ist {1} {2} und {3} {4} {5}.'),
  (['excl', 'verb', 'person', 'place', 'verb', 'person', 'adv'], '{0} Erst {1} {2} {3}, dann {4} {5} {6}.'),
  (['excl', 'time', 'verb', 'person', 'place', 'person', 'verb', 'adv'], '{0} {1c} {2} {3} {4} und {5} {6} {7}.'),
  (['person', 'verb', 'adv', 'place', 'time', 'verb', 'person', 'place'], '{0} {1} {2} {3}, und {4} {5} {6} {7}.'),
  (['time', 'verb', 'person', 'place', 'person', 'adv', 'place', 'verb'], '{0} {1} {2} {3}, weil {4} {5} {6} {7}.'),
  (['person', 'adj', 'person', 'adj', 'person', 'verb', 'adv', 'place'], '{0} ist {1}, {2} ist {3}, und {4} {5} {6} {7}.'),
 ],
 'en': [
  (['time', 'person', 'verb', 'adv', 'place'], '{0} {1} {2} {3} {4}.'),
  (['person', 'verb', 'place', 'time', 'adj'], '{0} {1} {2}, for {3} everything is {4}.'),
  (['person', 'verb', 'adv', 'person', 'excl'], '{0} {1} {2} until {3} shouts “{4}”'),
  (['time', 'person', 'verb', 'place', 'excl'], '{0} {1} {2} {3} and shouts: “{4}”'),
  (['person', 'adj', 'adj', 'verb', 'time', 'place'], '{0} is {1}, {2} and {3} {4} {5}.'),
  (['person', 'verb', 'adv', 'place', 'person', 'adj'], '{0} {1} {2} {3} because {4} is {5}.'),
  (['person', 'verb', 'place', 'person', 'verb', 'adv'], '{0} {1} {2} while {3} {4} {5}.'),
  (['place', 'person', 'verb', 'adv', 'person', 'adj'], '{0} {1} {2} {3}, for {4} is {5}.'),
  (['person', 'person', 'adj', 'person', 'verb', 'place'], '{0} and {1} are {2}, so {3} {4} {5}.'),
  (['excl', 'person', 'place', 'person', 'verb', 'adv'], '“{0}” shouts {1} {2} as {3} {4} {5}.'),
  (['time', 'person', 'adj', 'verb', 'adv', 'place'], '{0} {1} is {2} and {3} {4} {5}.'),
  (['excl', 'person', 'verb', 'place', 'person', 'verb', 'adv'], '{0} First {1} {2} {3}, then {4} {5} {6}.'),
  (['excl', 'time', 'person', 'verb', 'place', 'person', 'verb', 'adv'], '{0} {1c} {2} {3} {4} and {5} {6} {7}.'),
  (['person', 'verb', 'adv', 'place', 'time', 'person', 'verb', 'place'], '{0} {1} {2} {3}, and {4} {5} {6} {7}.'),
  (['time', 'person', 'verb', 'place', 'person', 'verb', 'adv', 'place'], '{0} {1} {2} {3} because {4} {5} {6} {7}.'),
  (['person', 'adj', 'person', 'adj', 'person', 'verb', 'adv', 'place'], '{0} is {1}, {2} is {3}, and {4} {5} {6} {7}.'),
 ],
}

KID = {
 'de': {
  'person': ['Oma Erna', 'Opa Fritz', 'Tante Trude', 'Onkel Klaus', 'Kapitän Keks', 'der Weihnachtsmann', 'die Zahnfee', 'der Osterhase', 'ein Pinguin', 'ein Dino', 'eine Hexe', 'ein Roboter', 'ein Pirat', 'eine Prinzessin', 'ein Ritter', 'ein Einhorn', 'ein Drache', 'eine Kuh', 'ein Känguru', 'ein Schneemann', 'ein Astronaut', 'eine Giraffe', 'der Hausmeister', 'die Lehrerin', 'ein Gespenst', 'ein Zauberer', 'ein Faultier', 'eine Ente', 'ein Feuerwehrmann', 'eine Meerjungfrau'],
  'verb': ['tanzt', 'singt', 'schläft', 'rennt', 'hüpft', 'kichert', 'niest', 'jongliert', 'schnarcht', 'pfeift', 'gähnt', 'schwimmt', 'fliegt', 'krabbelt', 'zaubert', 'turnt', 'kocht', 'lacht', 'flüstert', 'brüllt', 'quiekt', 'watschelt', 'galoppiert', 'wackelt', 'rappt', 'strickt', 'rülpst', 'trommelt', 'zittert', 'kuschelt'],
  'adv': ['heimlich', 'laut', 'leise', 'langsam', 'schnell', 'rückwärts', 'fröhlich', 'im Kreis', 'auf einem Bein', 'mit Sonnenbrille', 'verkehrt herum', 'ganz vorsichtig', 'wie verrückt', 'im Schlafanzug', 'mit Gummistiefeln', 'schief', 'kopfüber', 'mit Musik', 'im Takt', 'ohne Pause', 'mit Begeisterung', 'wie ein Huhn', 'nur ein bisschen', 'unheimlich schnell', 'mit geschlossenen Augen'],
  'place': ['im Keller', 'auf dem Mond', 'unter dem Bett', 'im Supermarkt', 'auf dem Dach', 'im Zoo', 'im Schwimmbad', 'in der Badewanne', 'auf dem Spielplatz', 'im Kühlschrank', 'auf einer Torte', 'im Wald', 'auf dem Bauernhof', 'in der Schule', 'im Bus', 'auf dem Sofa', 'im Schnee', 'am Strand', 'im Weltall', 'in einer Höhle', 'auf einem Baum', 'im Garten', 'in der Küche', 'auf dem Klo', 'im Kino', 'auf dem Marktplatz', 'in einer Seifenblase', 'im Turnbeutel', 'auf einer Wolke', 'im Fahrstuhl'],
  'time': ['am Montag', 'um Mitternacht', 'an Weihnachten', 'beim Frühstück', 'im Urlaub', 'gestern', 'heute früh', 'am Wochenende', 'an Ostern', 'im Winter', 'im Sommer', 'beim Zähneputzen', 'in der Pause', 'um drei Uhr nachts', 'an Silvester', 'nach dem Mittagessen', 'jeden Dienstag', 'am Geburtstag', 'beim Abendessen', 'im Morgengrauen', 'kurz vor dem Schlafengehen', 'nach der Schule', 'bei Vollmond', 'am Sonntagmorgen'],
  'adj': ['müde', 'grün', 'kitzelig', 'riesig', 'winzig', 'klebrig', 'fröhlich', 'wackelig', 'frech', 'mutig', 'hungrig', 'verliebt', 'glitzernd', 'matschig', 'schläfrig', 'quietschbunt', 'flauschig', 'stinkig', 'kugelrund', 'zappelig', 'neugierig', 'schüchtern', 'durstig', 'verrückt', 'nass', 'eiskalt', 'gestreift', 'kariert', 'unsichtbar', 'schwindelig'],
  'excl': ['Hurra!', 'Hatschi!', 'Oje!', 'Juhu!', 'Hilfe!', 'Lecker!', 'Huch!', 'Igitt!', 'Wow!', 'Autsch!', 'Hoppla!', 'Bravo!', 'Prost!', 'Tschüss!', 'Abrakadabra!', 'Kikeriki!', 'Pssst!', 'Ätsch!', 'Na sowas!', 'Ahoi!'],
 },
 'en': {
  'person': ['Grandma Edna', 'Grandpa Fred', 'Aunt Trudy', 'Uncle Klaus', 'Captain Cookie', 'Santa', 'the tooth fairy', 'the Easter bunny', 'a penguin', 'a dinosaur', 'a witch', 'a robot', 'a pirate', 'a princess', 'a knight', 'a unicorn', 'a dragon', 'a cow', 'a kangaroo', 'a snowman', 'an astronaut', 'a giraffe', 'the caretaker', 'the teacher', 'a ghost', 'a wizard', 'a sloth', 'a duck', 'a firefighter', 'a mermaid'],
  'verb': ['dances', 'sings', 'sleeps', 'runs', 'hops', 'giggles', 'sneezes', 'juggles', 'snores', 'whistles', 'yawns', 'swims', 'flies', 'crawls', 'does magic', 'does cartwheels', 'cooks', 'laughs', 'whispers', 'roars', 'squeaks', 'waddles', 'gallops', 'wobbles', 'raps', 'knits', 'burps', 'drums', 'shivers', 'cuddles'],
  'adv': ['secretly', 'loudly', 'quietly', 'slowly', 'quickly', 'backwards', 'happily', 'in circles', 'on one leg', 'in sunglasses', 'upside down', 'very carefully', 'like crazy', 'in pyjamas', 'in rubber boots', 'crookedly', 'head first', 'to music', 'in time', 'without a break', 'with great enthusiasm', 'like a chicken', 'just a little', 'incredibly fast', 'with closed eyes'],
  'place': ['in the cellar', 'on the moon', 'under the bed', 'at the supermarket', 'on the roof', 'at the zoo', 'at the pool', 'in the bathtub', 'at the playground', 'in the fridge', 'on a cake', 'in the forest', 'on the farm', 'at school', 'on the bus', 'on the sofa', 'in the snow', 'on the beach', 'in space', 'in a cave', 'up a tree', 'in the garden', 'in the kitchen', 'on the toilet', 'at the cinema', 'in the market square', 'in a soap bubble', 'in a gym bag', 'on a cloud', 'in the lift'],
  'time': ['on Monday', 'at midnight', 'at Christmas', 'at breakfast', 'on holiday', 'yesterday', 'early this morning', 'at the weekend', 'at Easter', 'in winter', 'in summer', 'while brushing teeth', 'at break time', 'at three in the morning', "on New Year's Eve", 'after lunch', 'every Tuesday', 'on a birthday', 'at dinner', 'at dawn', 'just before bedtime', 'after school', 'at full moon', 'on Sunday morning'],
  'adj': ['sleepy', 'green', 'ticklish', 'huge', 'tiny', 'sticky', 'cheerful', 'wobbly', 'cheeky', 'brave', 'hungry', 'in love', 'sparkly', 'muddy', 'drowsy', 'colourful', 'fluffy', 'smelly', 'round as a ball', 'fidgety', 'curious', 'shy', 'thirsty', 'crazy', 'wet', 'ice cold', 'striped', 'checked', 'invisible', 'dizzy'],
  'excl': ['Hooray!', 'Achoo!', 'Oh dear!', 'Yippee!', 'Help!', 'Yummy!', 'Whoops!', 'Yuck!', 'Wow!', 'Ouch!', 'Oopsie!', 'Bravo!', 'Cheers!', 'Bye!', 'Abracadabra!', 'Cock-a-doodle-doo!', 'Shhh!', 'Nah-nah!', 'Well I never!', 'Ahoy!'],
 },
}

WWW = {
 'de': [
  KID['de']['person'],
  ['Opa Fritz', 'Tante Trude', 'Onkel Klaus', 'Kapitän Keks', 'den Weihnachtsmann', 'die Zahnfee', 'den Osterhasen', 'einen Pinguin', 'einen Dino', 'eine Hexe', 'einen Roboter', 'einen Piraten', 'eine Prinzessin', 'einen Ritter', 'ein Einhorn', 'einen Drachen', 'eine Kuh', 'ein Känguru', 'einen Schneemann', 'einen Astronauten', 'eine Giraffe', 'den Hausmeister', 'die Lehrerin', 'ein Gespenst'],
  KID['de']['place'],
  ['einen Topf als Hut', 'Gummistiefel', 'einen Schlafanzug', 'eine Krone', 'Taucherflossen', 'einen Umhang', 'eine Taucherbrille', 'Socken an den Händen', 'ein Tutu', 'einen Bademantel', 'eine Clownsnase', 'Hasenohren', 'einen Ritterhelm', 'ein Bananenkostüm', 'eine Lichterkette', 'Skischuhe', 'einen Regenmantel', 'eine Sonnenbrille', 'einen Zylinder', 'eine Schwimmweste'],
  ['Hallo, Banane!', 'Ich kann fliegen!', 'Wo ist mein Keks?', 'Hatschi!', 'Ich bin der König!', 'Wer hat gepupst?', 'Ich habe Hunger!', 'Mir ist langweilig.', 'Wo ist das Klo?', 'Ich will Pizza!', 'Kannst du tanzen?', 'Ich habe einen Plan.', 'Hast du meine Socke gesehen?', 'Ich bin unsichtbar!', 'Lass uns Eis essen!', 'Mein Hamster kann sprechen.', 'Ich bin müde.', 'Achtung, Dino!', 'Das ist mein Platz!', 'Komm, wir hüpfen!'],
  ['Ich auch!', 'Nein, danke.', 'Wie bitte?', 'Super Idee!', 'Das war ich nicht!', 'Pssst!', 'Na klar!', 'Niemals!', 'Vielleicht morgen.', 'Ich frag meine Mama.', 'Juhu!', 'Bist du sicher?', 'Ich hab keine Zeit.', 'Nur wenn ich mitdarf.', 'Oje, oje!', 'Das ist ja lustig!', 'Später vielleicht.', 'Okay, aber leise.', 'Ich bin dabei!', 'Gähn.'],
  ['sie tanzten Polka', 'sie aßen Eis', 'alles wurde rosa', 'sie flogen weg', 'sie bauten eine Burg', 'sie schliefen ein', 'sie gründeten eine Band', 'sie fuhren Achterbahn', 'sie backten einen Riesenkuchen', 'sie spielten Verstecken', 'sie wurden beste Freunde', 'sie sangen ein Lied', 'sie zogen auf den Mond', 'sie lachten drei Tage lang', 'sie bekamen Schluckauf', 'sie fingen einen Fisch', 'sie machten eine Kissenschlacht', 'sie fanden einen Schatz', 'sie malten das Haus bunt an', 'sie hüpften auf dem Trampolin'],
  ['Bravo!', 'Typisch!', 'Wie bitte?', 'Nochmal!', 'Das gibt es doch nicht!', 'Endlich!', 'Juhu!', 'Oje!', 'Na so was!', 'Wie schön!', 'Zugabe!', 'Ach du Schreck!', 'Toll!', 'Das will ich auch!', 'Unglaublich!', 'Hihi!', 'Wahnsinn!', 'Pfui!', 'Gute Nacht!', 'Hurra!'],
 ],
 'en': [
  KID['en']['person'],
  KID['en']['person'],
  KID['en']['place'],
  ['a pot as a hat', 'rubber boots', 'pyjamas', 'a crown', 'flippers', 'a cape', 'swimming goggles', 'socks on their hands', 'a tutu', 'a bathrobe', 'a clown nose', 'bunny ears', "a knight's helmet", 'a banana costume', 'fairy lights', 'ski boots', 'a raincoat', 'sunglasses', 'a top hat', 'a life jacket'],
  ['Hello, banana!', 'I can fly!', 'Where is my cookie?', 'Achoo!', 'I am the king!', 'Who tooted?', 'I am hungry!', 'I am bored.', 'Where is the loo?', 'I want pizza!', 'Can you dance?', 'I have a plan.', 'Have you seen my sock?', 'I am invisible!', "Let's eat ice cream!", 'My hamster can talk.', 'I am tired.', 'Watch out, dinosaur!', 'That is my seat!', "Come on, let's hop!"],
  ['Me too!', 'No, thanks.', 'Pardon?', 'Great idea!', 'It was not me!', 'Shhh!', 'Of course!', 'Never!', 'Maybe tomorrow.', "I'll ask my mum.", 'Yippee!', 'Are you sure?', 'I have no time.', 'Only if I can come.', 'Oh dear, oh dear!', "That's funny!", 'Maybe later.', 'Okay, but quietly.', 'Count me in!', 'Yawn.'],
  ['they danced a polka', 'they ate ice cream', 'everything turned pink', 'they flew away', 'they built a castle', 'they fell asleep', 'they started a band', 'they rode a roller coaster', 'they baked a giant cake', 'they played hide and seek', 'they became best friends', 'they sang a song', 'they moved to the moon', 'they laughed for three days', 'they got hiccups', 'they caught a fish', 'they had a pillow fight', 'they found a treasure', 'they painted the house in bright colours', 'they bounced on a trampoline'],
  ['Bravo!', 'Typical!', 'Pardon?', 'Again!', 'No way!', 'Finally!', 'Yippee!', 'Oh dear!', 'Well I never!', 'How lovely!', 'Encore!', 'Goodness me!', 'Great!', 'I want that too!', 'Unbelievable!', 'Hee hee!', 'Amazing!', 'Yuck!', 'Good night!', 'Hooray!'],
 ],
}

CHAIN = {
 'de': ['Dann kam ein Drache vorbei.', 'Plötzlich regnete es Spaghetti.', 'Alle mussten laut lachen.', 'Der Hund konnte auf einmal sprechen.', 'Danach gingen alle schlafen.', 'Ein Ufo landete im Garten.', 'Die Oma fuhr Skateboard.', 'Zum Glück gab es Pfannkuchen.', 'Auf einmal ging das Licht aus.', 'Ein Pinguin klingelte an der Tür.', 'Der Kühlschrank fing an zu singen.', 'Alle bekamen grüne Haare.', 'Dann fiel der Mond ins Wasser.', 'Ein Zauberer verwandelte alles in Wackelpudding.', 'Die Katze bestellte eine Pizza.', 'Niemand fand die Schuhe wieder.', 'Der Bus fuhr plötzlich rückwärts.', 'Es schneite mitten im Sommer.', 'Ein Riesenkeks rollte die Straße hinunter.', 'Am Ende tanzten alle im Kreis.'],
 'en': ['Then a dragon walked by.', 'Suddenly it rained spaghetti.', 'Everyone laughed out loud.', 'The dog could suddenly talk.', 'After that, everyone went to bed.', 'A UFO landed in the garden.', 'Grandma rode a skateboard.', 'Luckily there were pancakes.', 'Suddenly the lights went out.', 'A penguin rang the doorbell.', 'The fridge started to sing.', 'Everyone got green hair.', 'Then the moon fell into the water.', 'A wizard turned everything into jelly.', 'The cat ordered a pizza.', 'Nobody ever found the shoes again.', 'The bus suddenly drove backwards.', 'It snowed in the middle of summer.', 'A giant cookie rolled down the street.', 'In the end everyone danced in a circle.'],
}
