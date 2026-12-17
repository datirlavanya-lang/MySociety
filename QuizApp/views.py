from django.http import JsonResponse
from django.shortcuts import render


QUIZ_SETS = [
    {
        'id': 'general-knowledge',
        'title': 'General knowledge',
        'description': 'History, geography, and world facts',
        'questions': [
            {'id': 1, 'question': 'What is the capital of India?', 'options': ['Mumbai', 'New Delhi', 'Kolkata', 'Chennai'], 'answer': 'New Delhi'},
            {'id': 2, 'question': 'Which planet is known as the Red Planet?', 'options': ['Earth', 'Mars', 'Jupiter', 'Venus'], 'answer': 'Mars'},
            {'id': 3, 'question': 'Which country has the most Olympic medals?', 'options': ['USA', 'Germany', 'China', 'UK'], 'answer': 'USA'},
            {'id': 4, 'question': "Which one of the following is the world's oldest civilization?", 'options': ['China', 'Egypt', 'India', 'Japan'], 'answer': 'Egypt'},
            {'id': 5, 'question': 'Which continent has the most countries?', 'options': ['Asia', 'Africa', 'Europe', 'South America'], 'answer': 'Africa'},
        ],
    },
    {
        'id': 'science-nature',
        'title': 'Science & nature',
        'description': 'The living world and the universe around us',
        'questions': [
            {'id': 1, 'question': 'What gas do plants absorb from the atmosphere?', 'options': ['Oxygen', 'Nitrogen', 'Carbon dioxide', 'Hydrogen'], 'answer': 'Carbon dioxide'},
            {'id': 2, 'question': 'How many bones are in the adult human body?', 'options': ['186', '206', '226', '246'], 'answer': '206'},
            {'id': 3, 'question': 'What is the hardest natural substance on Earth?', 'options': ['Quartz', 'Iron', 'Diamond', 'Granite'], 'answer': 'Diamond'},
            {'id': 4, 'question': 'Which force keeps planets in orbit around the Sun?', 'options': ['Magnetism', 'Gravity', 'Friction', 'Pressure'], 'answer': 'Gravity'},
            {'id': 5, 'question': 'What is the largest mammal in the world?', 'options': ['Elephant', 'Giraffe', 'Blue whale', 'Hippopotamus'], 'answer': 'Blue whale'},
        ],
    },
    {
        'id': 'tech-essentials',
        'title': 'Tech essentials',
        'description': 'Web, software, and digital foundations',
        'questions': [
            {'id': 1, 'question': 'What does HTML stand for?', 'options': ['HyperText Markup Language', 'HighText Machine Language', 'Hyperlink Text Module Language', 'Home Tool Markup Language'], 'answer': 'HyperText Markup Language'},
            {'id': 2, 'question': 'Which technology is React primarily used to build?', 'options': ['Databases', 'User interfaces', 'Operating systems', 'Network cables'], 'answer': 'User interfaces'},
            {'id': 3, 'question': 'What does API stand for?', 'options': ['Application Programming Interface', 'Applied Program Internet', 'Application Process Index', 'Automated Programming Instruction'], 'answer': 'Application Programming Interface'},
            {'id': 4, 'question': 'Which HTTP status code means “Not Found”?', 'options': ['200', '301', '404', '500'], 'answer': '404'},
            {'id': 5, 'question': 'Which language adds interactivity to web pages?', 'options': ['CSS', 'SQL', 'JavaScript', 'Markdown'], 'answer': 'JavaScript'},
        ],
    },
    {
        'id': 'world-history',
        'title': 'World history',
        'description': 'Civilizations, leaders, and turning points',
        'questions': [
            {'id': 1, 'question': 'Who was the first president of the United States?', 'options': ['Abraham Lincoln', 'George Washington', 'Thomas Jefferson', 'John Adams'], 'answer': 'George Washington'},
            {'id': 2, 'question': 'The pyramids of Giza were built in which country?', 'options': ['Greece', 'Mexico', 'Egypt', 'Peru'], 'answer': 'Egypt'},
            {'id': 3, 'question': 'Which ancient city was buried by Mount Vesuvius?', 'options': ['Pompeii', 'Athens', 'Sparta', 'Carthage'], 'answer': 'Pompeii'},
            {'id': 4, 'question': 'The Renaissance began in which country?', 'options': ['France', 'Italy', 'Spain', 'Germany'], 'answer': 'Italy'},
            {'id': 5, 'question': 'Which wall fell in 1989, symbolizing the end of the Cold War?', 'options': ['Great Wall', 'Berlin Wall', 'Hadrian’s Wall', 'Western Wall'], 'answer': 'Berlin Wall'},
        ],
    },
    {
        'id': 'world-geography',
        'title': 'World geography',
        'description': 'Landmarks, landscapes, and global places',
        'questions': [
            {'id': 1, 'question': 'What is the longest river in South America?', 'options': ['Amazon River', 'Nile River', 'Yangtze River', 'Mississippi River'], 'answer': 'Amazon River'},
            {'id': 2, 'question': 'Which is the smallest continent by land area?', 'options': ['Europe', 'Australia', 'South America', 'Antarctica'], 'answer': 'Australia'},
            {'id': 3, 'question': 'Mount Everest is part of which mountain range?', 'options': ['Andes', 'Alps', 'Himalayas', 'Rockies'], 'answer': 'Himalayas'},
            {'id': 4, 'question': 'Which ocean is the largest?', 'options': ['Atlantic Ocean', 'Indian Ocean', 'Pacific Ocean', 'Arctic Ocean'], 'answer': 'Pacific Ocean'},
            {'id': 5, 'question': 'Which country is shaped like a boot?', 'options': ['Portugal', 'Italy', 'Chile', 'Thailand'], 'answer': 'Italy'},
        ],
    },
    {
        'id': 'movies-culture',
        'title': 'Movies & culture',
        'description': 'Cinema, music, and the stories we share',
        'questions': [
            {'id': 1, 'question': 'Which film features the song “Let It Go”?', 'options': ['Moana', 'Frozen', 'Tangled', 'Brave'], 'answer': 'Frozen'},
            {'id': 2, 'question': 'Who painted the Mona Lisa?', 'options': ['Vincent van Gogh', 'Pablo Picasso', 'Leonardo da Vinci', 'Claude Monet'], 'answer': 'Leonardo da Vinci'},
            {'id': 3, 'question': 'Which instrument has black and white keys?', 'options': ['Violin', 'Piano', 'Flute', 'Trumpet'], 'answer': 'Piano'},
            {'id': 4, 'question': 'The Oscars celebrate achievements in which field?', 'options': ['Film', 'Science', 'Architecture', 'Journalism'], 'answer': 'Film'},
            {'id': 5, 'question': 'Which fictional detective lives at 221B Baker Street?', 'options': ['Hercule Poirot', 'Sherlock Holmes', 'Miss Marple', 'Philip Marlowe'], 'answer': 'Sherlock Holmes'},
        ],
    },
    {
        'id': 'sports-arena',
        'title': 'Sports arena',
        'description': 'Records, rules, and legendary competition',
        'questions': [
            {'id': 1, 'question': 'How many players are on the field for one soccer team?', 'options': ['9', '10', '11', '12'], 'answer': '11'},
            {'id': 2, 'question': 'In which sport would you perform a slam dunk?', 'options': ['Volleyball', 'Basketball', 'Tennis', 'Handball'], 'answer': 'Basketball'},
            {'id': 3, 'question': 'How often are the Summer Olympic Games held?', 'options': ['Every 2 years', 'Every 3 years', 'Every 4 years', 'Every 5 years'], 'answer': 'Every 4 years'},
            {'id': 4, 'question': 'Which sport uses a shuttlecock?', 'options': ['Badminton', 'Cricket', 'Hockey', 'Rugby'], 'answer': 'Badminton'},
            {'id': 5, 'question': 'What color jersey does the Tour de France leader wear?', 'options': ['Green', 'Yellow', 'Blue', 'Red'], 'answer': 'Yellow'},
        ],
    },
    {
        'id': 'literature-lounge',
        'title': 'Literature lounge',
        'description': 'Characters, classics, and unforgettable words',
        'questions': [
            {'id': 1, 'question': 'Who wrote Romeo and Juliet?', 'options': ['William Shakespeare', 'Charles Dickens', 'Jane Austen', 'Mark Twain'], 'answer': 'William Shakespeare'},
            {'id': 2, 'question': 'What is the name of the whale in Moby-Dick?', 'options': ['Moby-Dick', 'Captain Ahab', 'Ishmael', 'Queequeg'], 'answer': 'Moby-Dick'},
            {'id': 3, 'question': 'Which book begins with “Call me Ishmael”?', 'options': ['The Great Gatsby', 'Moby-Dick', 'The Odyssey', 'Treasure Island'], 'answer': 'Moby-Dick'},
            {'id': 4, 'question': 'Who wrote the Harry Potter series?', 'options': ['J.K. Rowling', 'Suzanne Collins', 'C.S. Lewis', 'J.R.R. Tolkien'], 'answer': 'J.K. Rowling'},
            {'id': 5, 'question': 'A haiku traditionally has how many syllables?', 'options': ['12', '17', '20', '24'], 'answer': '17'},
        ],
    },
    {
        'id': 'math-workshop',
        'title': 'Math workshop',
        'description': 'Patterns, numbers, and satisfying logic',
        'questions': [
            {'id': 1, 'question': 'What is 12 multiplied by 8?', 'options': ['86', '96', '108', '112'], 'answer': '96'},
            {'id': 2, 'question': 'How many degrees are in a right angle?', 'options': ['45', '90', '180', '360'], 'answer': '90'},
            {'id': 3, 'question': 'What is the square root of 144?', 'options': ['10', '12', '14', '16'], 'answer': '12'},
            {'id': 4, 'question': 'Which number is prime?', 'options': ['21', '27', '29', '33'], 'answer': '29'},
            {'id': 5, 'question': 'What is the perimeter of a square with sides of 5 cm?', 'options': ['10 cm', '15 cm', '20 cm', '25 cm'], 'answer': '20 cm'},
        ],
    },
    {
        'id': 'art-studio',
        'title': 'Art studio',
        'description': 'Color, form, and creative movements',
        'questions': [
            {'id': 1, 'question': 'Which three colors are primary colors in traditional painting?', 'options': ['Red, yellow, blue', 'Green, orange, purple', 'Black, white, gray', 'Pink, brown, gold'], 'answer': 'Red, yellow, blue'},
            {'id': 2, 'question': 'Which art movement is associated with Claude Monet?', 'options': ['Cubism', 'Impressionism', 'Surrealism', 'Pop art'], 'answer': 'Impressionism'},
            {'id': 3, 'question': 'What is a sculpture made by carving called?', 'options': ['Relief', 'Modeling', 'Subtractive sculpture', 'Collage'], 'answer': 'Subtractive sculpture'},
            {'id': 4, 'question': 'Which material is commonly used in watercolor painting?', 'options': ['Water-based pigment', 'Wet cement', 'Oil clay', 'Charcoal dust'], 'answer': 'Water-based pigment'},
            {'id': 5, 'question': 'What do we call the lightness or darkness of a color?', 'options': ['Texture', 'Value', 'Shape', 'Perspective'], 'answer': 'Value'},
        ],
    },
    {
        'id': 'food-table',
        'title': 'Food & table',
        'description': 'Ingredients, flavors, and world kitchens',
        'questions': [
            {'id': 1, 'question': 'Which ingredient is traditionally used to make guacamole?', 'options': ['Avocado', 'Potato', 'Cucumber', 'Spinach'], 'answer': 'Avocado'},
            {'id': 2, 'question': 'Sushi is most closely associated with which country?', 'options': ['Japan', 'Brazil', 'Morocco', 'Norway'], 'answer': 'Japan'},
            {'id': 3, 'question': 'What is the main ingredient in hummus?', 'options': ['Lentils', 'Chickpeas', 'Rice', 'Corn'], 'answer': 'Chickpeas'},
            {'id': 4, 'question': 'Which spice gives many curries their yellow color?', 'options': ['Cinnamon', 'Turmeric', 'Cardamom', 'Clove'], 'answer': 'Turmeric'},
            {'id': 5, 'question': 'What type of pasta is shaped like small rice grains?', 'options': ['Orzo', 'Penne', 'Fusilli', 'Ravioli'], 'answer': 'Orzo'},
        ],
    },
    {
        'id': 'india-insights',
        'title': 'India insights',
        'description': 'Landmarks, culture, and Indian heritage',
        'questions': [
            {'id': 1, 'question': 'Which monument is known as a symbol of love in Agra?', 'options': ['Red Fort', 'Taj Mahal', 'Gateway of India', 'Charminar'], 'answer': 'Taj Mahal'},
            {'id': 2, 'question': 'What is the national animal of India?', 'options': ['Lion', 'Elephant', 'Bengal tiger', 'Peacock'], 'answer': 'Bengal tiger'},
            {'id': 3, 'question': 'Which festival is widely known as the festival of lights?', 'options': ['Holi', 'Diwali', 'Onam', 'Pongal'], 'answer': 'Diwali'},
            {'id': 4, 'question': 'Which classical dance form comes from Kerala?', 'options': ['Kathakali', 'Kathak', 'Bharatanatyam', 'Kuchipudi'], 'answer': 'Kathakali'},
            {'id': 5, 'question': 'Which Indian city is known as the Pink City?', 'options': ['Jaipur', 'Mumbai', 'Mysuru', 'Lucknow'], 'answer': 'Jaipur'},
        ],
    },
]


def public_questions(question_set):
    return [
        {
            'id': question['id'],
            'question': question['question'],
            'options': question['options'],
            'answer': question['answer'],
        }
        for question in question_set
    ]

def quiz_view(request):
    return render(request, 'QuizApp/quiz.html')


def quiz_questions_api(request):
    sets = [
        {
            'id': quiz_set['id'],
            'title': quiz_set['title'],
            'description': quiz_set['description'],
            'questions': public_questions(quiz_set['questions']),
        }
        for quiz_set in QUIZ_SETS
    ]
    return JsonResponse({'sets': sets, 'questions': sets[0]['questions']})


