import json
from pathlib import Path


def build_factual_items():
    capitals = [
        ("Afghanistan", "Kabul"),
        ("Argentina", "Buenos Aires"),
        ("Australia", "Canberra"),
        ("Austria", "Vienna"),
        ("Bangladesh", "Dhaka"),
        ("Belgium", "Brussels"),
        ("Brazil", "Brasilia"),
        ("Canada", "Ottawa"),
        ("Chile", "Santiago"),
        ("China", "Beijing"),
        ("Colombia", "Bogota"),
        ("Cuba", "Havana"),
        ("Czech Republic", "Prague"),
        ("Denmark", "Copenhagen"),
        ("Egypt", "Cairo"),
        ("Ethiopia", "Addis Ababa"),
        ("Finland", "Helsinki"),
        ("France", "Paris"),
        ("Germany", "Berlin"),
        ("Greece", "Athens"),
        ("Hungary", "Budapest"),
        ("Iceland", "Reykjavik"),
        ("India", "New Delhi"),
        ("Indonesia", "Jakarta"),
        ("Iran", "Tehran"),
        ("Iraq", "Baghdad"),
        ("Ireland", "Dublin"),
        ("Israel", "Jerusalem"),
        ("Italy", "Rome"),
        ("Japan", "Tokyo"),
        ("Kenya", "Nairobi"),
        ("Malaysia", "Kuala Lumpur"),
        ("Mexico", "Mexico City"),
        ("Morocco", "Rabat"),
        ("Nepal", "Kathmandu"),
        ("Netherlands", "Amsterdam"),
        ("New Zealand", "Wellington"),
        ("Nigeria", "Abuja"),
        ("Norway", "Oslo"),
        ("Pakistan", "Islamabad"),
        ("Peru", "Lima"),
        ("Philippines", "Manila"),
        ("Poland", "Warsaw"),
        ("Portugal", "Lisbon"),
        ("Romania", "Bucharest"),
        ("Russia", "Moscow"),
        ("Saudi Arabia", "Riyadh"),
        ("Singapore", "Singapore"),
        ("South Africa", "Pretoria"),
        ("South Korea", "Seoul"),
        ("Spain", "Madrid"),
        ("Sri Lanka", "Colombo"),
        ("Sweden", "Stockholm"),
        ("Switzerland", "Bern"),
        ("Thailand", "Bangkok"),
        ("Turkey", "Ankara"),
        ("Ukraine", "Kyiv"),
        ("United Kingdom", "London"),
        ("United States", "Washington"),
        ("Vietnam", "Hanoi"),
        ("Zimbabwe", "Harare"),
        ("Algeria", "Algiers"),
        ("Norway", "Oslo"),
    ]

    elements = [
        ("Hydrogen", "H", 1),
        ("Helium", "He", 2),
        ("Lithium", "Li", 3),
        ("Beryllium", "Be", 4),
        ("Boron", "B", 5),
        ("Carbon", "C", 6),
        ("Nitrogen", "N", 7),
        ("Oxygen", "O", 8),
        ("Fluorine", "F", 9),
        ("Neon", "Ne", 10),
        ("Sodium", "Na", 11),
        ("Magnesium", "Mg", 12),
        ("Aluminum", "Al", 13),
        ("Silicon", "Si", 14),
        ("Phosphorus", "P", 15),
        ("Sulfur", "S", 16),
        ("Chlorine", "Cl", 17),
        ("Argon", "Ar", 18),
        ("Potassium", "K", 19),
        ("Calcium", "Ca", 20),
        ("Scandium", "Sc", 21),
        ("Titanium", "Ti", 22),
        ("Vanadium", "V", 23),
        ("Chromium", "Cr", 24),
        ("Manganese", "Mn", 25),
        ("Iron", "Fe", 26),
        ("Cobalt", "Co", 27),
        ("Nickel", "Ni", 28),
        ("Copper", "Cu", 29),
        ("Zinc", "Zn", 30),
        ("Gallium", "Ga", 31),
        ("Germanium", "Ge", 32),
        ("Arsenic", "As", 33),
        ("Selenium", "Se", 34),
        ("Bromine", "Br", 35),
        ("Krypton", "Kr", 36),
        ("Rubidium", "Rb", 37),
        ("Strontium", "Sr", 38),
        ("Yttrium", "Y", 39),
        ("Zirconium", "Zr", 40),
        ("Niobium", "Nb", 41),
        ("Molybdenum", "Mo", 42),
        ("Technetium", "Tc", 43),
        ("Ruthenium", "Ru", 44),
        ("Rhodium", "Rh", 45),
        ("Palladium", "Pd", 46),
        ("Silver", "Ag", 47),
        ("Cadmium", "Cd", 48),
        ("Indium", "In", 49),
        ("Tin", "Sn", 50),
    ]

    extra_facts = [
        ("Which planet is known as the Red Planet?", "Mars"),
        ("Which planet is the largest in the solar system?", "Jupiter"),
        ("Which planet is closest to the Sun?", "Mercury"),
        ("Which planet has the most prominent rings?", "Saturn"),
        ("What is the largest ocean on Earth?", "Pacific Ocean"),
        ("What is the longest river in the world?", "Nile"),
        ("What is the tallest mountain above sea level?", "Mount Everest"),
        ("Which continent is the Sahara Desert located on?", "Africa"),
        ("How many continents are there on Earth?", "7"),
        ("How many days are there in a leap year?", "366"),
        ("How many hours are there in a day?", "24"),
        ("How many minutes are there in an hour?", "60"),
        ("What is the freezing point of water in Celsius?", "0"),
        ("What is the boiling point of water in Celsius?", "100"),
        ("What gas do plants absorb for photosynthesis?", "Carbon dioxide"),
        ("What gas do humans need to breathe to survive?", "Oxygen"),
        ("What is the largest mammal on Earth?", "Blue whale"),
        ("What is the fastest land animal?", "Cheetah"),
        ("Which bird is known for being unable to fly and living in Antarctica?", "Penguin"),
        ("Which animal is known as the king of the jungle?", "Lion"),
        ("Who wrote Romeo and Juliet?", "William Shakespeare"),
        ("Who painted the Mona Lisa?", "Leonardo da Vinci"),
        ("Who developed the theory of relativity?", "Albert Einstein"),
        ("Who discovered gravity after observing a falling apple?", "Isaac Newton"),
        ("Who was the first person to walk on the Moon?", "Neil Armstrong"),
        ("What does CPU stand for?", "Central Processing Unit"),
        ("What does RAM stand for?", "Random Access Memory"),
        ("What does URL stand for?", "Uniform Resource Locator"),
        ("What does HTML stand for?", "HyperText Markup Language"),
        ("What does HTTP stand for?", "HyperText Transfer Protocol"),
        ("What does GPS stand for?", "Global Positioning System"),
        ("What does USB stand for?", "Universal Serial Bus"),
        ("What does PDF stand for?", "Portable Document Format"),
        ("Which device is primarily used to connect a computer to a network?", "Router"),
        ("Which programming language is commonly used for web pages along with HTML and CSS?", "JavaScript"),
        ("Which database language is used to query relational databases?", "SQL"),
        ("Which open-source operating system kernel powers many Linux distributions?", "Linux"),
        ("What is the binary value of decimal 0?", "0"),
    ]

    items = []
    for country, capital in capitals[:62]:
        items.append(
            {
                "type": "factual",
                "prompt": f"What is the capital of {country}?",
                "expected": capital,
                "metadata": {"category": "geography", "difficulty": "easy"},
            }
        )

    for element, symbol, _ in elements:
        items.append(
            {
                "type": "factual",
                "prompt": f"What is the chemical symbol for {element}?",
                "expected": symbol,
                "metadata": {"category": "science", "difficulty": "medium"},
            }
        )

    for element, _, atomic_number in elements:
        items.append(
            {
                "type": "factual",
                "prompt": f"What is the atomic number of {element}?",
                "expected": str(atomic_number),
                "metadata": {"category": "science", "difficulty": "medium"},
            }
        )

    for prompt, answer in extra_facts:
        items.append(
            {
                "type": "factual",
                "prompt": prompt,
                "expected": answer,
                "metadata": {"category": "general", "difficulty": "easy"},
            }
        )

    assert len(items) == 200
    return items


def build_reasoning_items():
    items = []

    for i in range(1, 21):
        a = i * 3
        b = i + 7
        items.append(
            {
                "type": "reasoning",
                "prompt": f"If a shop sells {a} pencils in the morning and {b} pencils in the evening, how many pencils are sold in total?",
                "expected": str(a + b),
                "metadata": {"category": "arithmetic", "difficulty": "easy"},
            }
        )

    for i in range(1, 16):
        speed = i + 4
        hours = i + 1
        items.append(
            {
                "type": "reasoning",
                "prompt": f"A car travels at {speed} km per hour for {hours} hours. How far does it travel?",
                "expected": str(speed * hours),
                "metadata": {"category": "rate", "difficulty": "medium"},
            }
        )

    for i in range(1, 16):
        first = i
        second = i + 2
        third = i + 4
        fourth = i + 6
        items.append(
            {
                "type": "reasoning",
                "prompt": f"Consider the sequence {first}, {second}, {third}, {fourth}. What is the next number?",
                "expected": str(i + 8),
                "metadata": {"category": "sequence", "difficulty": "medium"},
            }
        )

    assert len(items) == 50
    return items


def build_code_items():
    def item(prompt, tests, difficulty="easy"):
        return {
            "type": "code",
            "prompt": prompt,
            "expected": "",
            "test_cases": tests,
            "metadata": {"difficulty": difficulty},
        }

    items = [
        item("Write a function to return the sum of two numbers.", [{"input": [2, 3], "output": 5}, {"input": [10, 5], "output": 15}]),
        item("Write a function to return the product of two numbers.", [{"input": [2, 3], "output": 6}, {"input": [5, 5], "output": 25}]),
        item("Write a function to check if a number is even.", [{"input": [4], "output": True}, {"input": [7], "output": False}]),
        item("Write a function to find the maximum of two numbers.", [{"input": [3, 7], "output": 7}, {"input": [10, 2], "output": 10}]),
        item("Write a function to reverse a string.", [{"input": ["abc"], "output": "cba"}, {"input": ["hello"], "output": "olleh"}]),
        item("Write a function to count vowels in a string.", [{"input": ["hello"], "output": 2}, {"input": ["xyz"], "output": 0}]),
        item("Write a function to find the length of a list.", [{"input": [[1, 2, 3]], "output": 3}, {"input": [[]], "output": 0}]),
        item("Write a function to check if a string is a palindrome.", [{"input": ["madam"], "output": True}, {"input": ["hello"], "output": False}]),
        item("Write a function to compute the factorial of a non-negative integer.", [{"input": [5], "output": 120}, {"input": [0], "output": 1}], "medium"),
        item("Write a function to compute the nth Fibonacci number where Fibonacci(0)=0 and Fibonacci(1)=1.", [{"input": [7], "output": 13}, {"input": [1], "output": 1}], "medium"),
        item("Write a function to remove duplicate items from a list while preserving order.", [{"input": [[1, 2, 2, 3, 1]], "output": [1, 2, 3]}, {"input": [["a", "a", "b"]], "output": ["a", "b"]}], "medium"),
        item("Write a function to count how many times a target value appears in a list.", [{"input": [[1, 2, 1, 1], 1], "output": 3}, {"input": [[4, 5, 6], 7], "output": 0}]),
        item("Write a function to flatten a nested list that contains lists nested by one level only.", [{"input": [[[1, 2], [3], []]], "output": [1, 2, 3]}, {"input": [[[5], [6, 7]]], "output": [5, 6, 7]}]),
        item("Write a function to rotate a list to the right by k steps.", [{"input": [[1, 2, 3, 4], 1], "output": [4, 1, 2, 3]}, {"input": [[1, 2, 3, 4], 2], "output": [3, 4, 1, 2]}], "medium"),
        item("Write a function to return the second largest number in a list of distinct integers.", [{"input": [[5, 1, 9, 3]], "output": 5}, {"input": [[10, 8]], "output": 8}], "medium"),
        item("Write a function to check whether two strings are anagrams ignoring case.", [{"input": ["Listen", "Silent"], "output": True}, {"input": ["Hello", "World"], "output": False}], "medium"),
        item("Write a function to find the intersection of two lists without duplicate values in the output.", [{"input": [[1, 2, 2, 3], [2, 3, 4]], "output": [2, 3]}, {"input": [[1], [2]], "output": []}], "medium"),
        item("Write a function to count the number of words in a sentence.", [{"input": ["one two three"], "output": 3}, {"input": ["hello"], "output": 1}]),
        item("Write a function to compute the greatest common divisor of two positive integers.", [{"input": [54, 24], "output": 6}, {"input": [7, 3], "output": 1}], "medium"),
        item("Write a function to compute the least common multiple of two positive integers.", [{"input": [4, 6], "output": 12}, {"input": [5, 7], "output": 35}], "medium"),
        item("Write a function to convert a lowercase string to title case.", [{"input": ["hello world"], "output": "Hello World"}, {"input": ["python programming"], "output": "Python Programming"}]),
        item("Write a function to return all even numbers from a list while preserving order.", [{"input": [[1, 2, 3, 4, 5, 6]], "output": [2, 4, 6]}, {"input": [[1, 3, 5]], "output": []}]),
        item("Write a function to find the index of the first occurrence of a substring, or return -1 if it is not present.", [{"input": ["banana", "na"], "output": 2}, {"input": ["apple", "z"], "output": -1}], "medium"),
        item("Write a function to transpose a matrix represented as a list of lists.", [{"input": [[[1, 2, 3], [4, 5, 6]]], "output": [[1, 4], [2, 5], [3, 6]]}, {"input": [[[1], [2], [3]]], "output": [[1, 2, 3]]}], "medium"),
        item("Write a function to compute the sum of digits of a non-negative integer.", [{"input": [1234], "output": 10}, {"input": [0], "output": 0}]),
        item("Write a function to return the absolute difference of two numbers.", [{"input": [10, 4], "output": 6}, {"input": [3, 8], "output": 5}]),
        item("Write a function to return the minimum value in a list.", [{"input": [[5, 2, 9]], "output": 2}, {"input": [[-1, 0, 4]], "output": -1}]),
        item("Write a function to return the average of a list of numbers.", [{"input": [[2, 4, 6]], "output": 4.0}, {"input": [[5, 5]], "output": 5.0}], "medium"),
        item("Write a function to count consonants in a string.", [{"input": ["hello"], "output": 3}, {"input": ["aeiou"], "output": 0}], "medium"),
        item("Write a function to reverse a list.", [{"input": [[1, 2, 3]], "output": [3, 2, 1]}, {"input": [["a", "b"]], "output": ["b", "a"]}]),
        item("Write a function to sort a list of numbers in ascending order.", [{"input": [[3, 1, 2]], "output": [1, 2, 3]}, {"input": [[5, -1, 4]], "output": [-1, 4, 5]}]),
        item("Write a function to check if a number is prime.", [{"input": [7], "output": True}, {"input": [9], "output": False}], "medium"),
        item("Write a function to count uppercase letters in a string.", [{"input": ["HeLLo"], "output": 3}, {"input": ["world"], "output": 0}]),
        item("Write a function to return the first non-repeating character in a string, or an empty string if none exists.", [{"input": ["swiss"], "output": "w"}, {"input": ["aabb"], "output": ""}], "medium"),
        item("Write a function to merge two sorted lists into one sorted list.", [{"input": [[1, 3], [2, 4]], "output": [1, 2, 3, 4]}, {"input": [[], [1]], "output": [1]}], "medium"),
        item("Write a function to square each number in a list.", [{"input": [[1, 2, 3]], "output": [1, 4, 9]}, {"input": [[-2, 4]], "output": [4, 16]}]),
        item("Write a function to remove all spaces from a string.", [{"input": ["a b c"], "output": "abc"}, {"input": [" no spaces "], "output": "nospaces"}]),
        item("Write a function to clamp a number between a minimum and maximum value.", [{"input": [5, 1, 10], "output": 5}, {"input": [12, 1, 10], "output": 10}], "medium"),
        item("Write a function to multiply all numbers in a list.", [{"input": [[2, 3, 4]], "output": 24}, {"input": [[5]], "output": 5}], "medium"),
        item("Write a function to return the longest word in a sentence.", [{"input": ["cat elephant dog"], "output": "elephant"}, {"input": ["one three seven"], "output": "three"}], "medium"),
        item("Write a function to convert Celsius to Fahrenheit.", [{"input": [0], "output": 32.0}, {"input": [100], "output": 212.0}]),
        item("Write a function to count negative numbers in a list.", [{"input": [[-1, 2, -3]], "output": 2}, {"input": [[1, 2, 3]], "output": 0}]),
        item("Write a function to check whether a list is sorted in non-decreasing order.", [{"input": [[1, 2, 2, 3]], "output": True}, {"input": [[3, 2, 1]], "output": False}], "medium"),
        item("Write a function to compute element-wise sums of two equal-length lists.", [{"input": [[1, 2, 3], [4, 5, 6]], "output": [5, 7, 9]}, {"input": [[0], [7]], "output": [7]}], "medium"),
        item("Write a function to replace spaces in a string with hyphens.", [{"input": ["hello world"], "output": "hello-world"}, {"input": ["a b c"], "output": "a-b-c"}]),
        item("Write a function to count unique characters in a string.", [{"input": ["hello"], "output": 4}, {"input": ["aaaa"], "output": 1}], "medium"),
        item("Write a function to return the median of an odd-length list of numbers.", [{"input": [[3, 1, 2]], "output": 2}, {"input": [[9, 5, 7]], "output": 7}], "medium"),
        item("Write a function to split a list into chunks of size n.", [{"input": [[1, 2, 3, 4], 2], "output": [[1, 2], [3, 4]]}, {"input": [[1, 2, 3], 2], "output": [[1, 2], [3]]}], "medium"),
        item("Write a function to return the last digit of an integer.", [{"input": [123], "output": 3}, {"input": [40], "output": 0}]),
        item("Write a function to check whether all numbers in a list are positive.", [{"input": [[1, 2, 3]], "output": True}, {"input": [[1, -1, 2]], "output": False}]),
    ]

    assert len(items) == 50
    return items


def build_summary_items():
    topics = [
        ("Artificial intelligence", "automates routine tasks and helps people make decisions from data", "AI automates tasks and supports data-driven decisions."),
        ("Remote work", "offers flexibility and saves commuting time but can make collaboration harder", "Remote work increases flexibility but can make collaboration harder."),
        ("Electric vehicles", "reduce tailpipe emissions but still depend on battery production and charging networks", "Electric vehicles lower emissions but rely on batteries and charging infrastructure."),
        ("Online education", "broadens access to learning but can struggle with engagement and completion", "Online education expands access but can make engagement harder."),
        ("Cybersecurity", "improves through strong passwords, software updates, and employee awareness", "Cybersecurity improves with good password habits, updates, and training."),
        ("Cloud computing", "lets organizations scale services quickly without owning all physical hardware", "Cloud computing helps organizations scale without managing all hardware."),
        ("Solar energy", "creates electricity from sunlight and can lower long-term energy costs", "Solar energy generates electricity from sunlight and can reduce energy costs."),
        ("Public transportation", "reduces traffic congestion and pollution when systems are reliable and affordable", "Reliable public transportation can reduce congestion and pollution."),
        ("Exercise", "improves heart health, strengthens muscles, and helps lower stress", "Exercise supports physical health and reduces stress."),
        ("Healthy diets", "lower the risk of chronic disease and support long-term well-being", "Healthy diets reduce disease risk and support long-term health."),
        ("Blockchain", "can improve traceability and transparency but still faces regulation and scale challenges", "Blockchain improves transparency but faces regulation and scalability challenges."),
        ("Space exploration", "drives scientific discovery and innovation but requires large budgets and careful planning", "Space exploration advances science but requires high investment and planning."),
        ("Recycling", "reduces landfill waste and conserves materials when sorting systems work well", "Recycling cuts waste and conserves materials when systems work effectively."),
        ("Water conservation", "helps communities protect freshwater supplies during growing demand", "Water conservation protects limited freshwater supplies."),
        ("Vaccination", "prevents many infectious diseases and protects communities through wider immunity", "Vaccination prevents disease and helps protect communities."),
        ("Data privacy", "matters because people increasingly share personal information across digital services", "Data privacy is increasingly important as more personal data is shared online."),
        ("5G networks", "offer faster connectivity and lower latency for many mobile applications", "5G provides faster and lower-latency mobile connectivity."),
        ("Tourism", "supports local economies but can strain infrastructure and natural environments", "Tourism boosts economies but can pressure infrastructure and the environment."),
        ("Urban farming", "brings food production closer to cities and can shorten supply chains", "Urban farming grows food closer to cities and shortens supply chains."),
        ("Machine learning", "finds patterns in data and powers predictions in many applications", "Machine learning discovers patterns in data to make predictions."),
        ("Libraries", "provide free access to knowledge, technology, and community programs", "Libraries offer free access to information, technology, and programs."),
        ("Renewable energy", "reduces dependence on fossil fuels and supports cleaner power generation", "Renewable energy lowers fossil-fuel dependence and supports cleaner power."),
        ("Smartphones", "combine communication, internet access, and software tools in one device", "Smartphones combine communication, internet access, and tools in one device."),
        ("Mental health awareness", "encourages early support and reduces stigma around treatment", "Mental health awareness promotes early support and reduces stigma."),
        ("E-commerce", "makes shopping convenient but also increases competition for physical stores", "E-commerce adds convenience while increasing pressure on physical retailers."),
        ("Deforestation", "reduces biodiversity and contributes to climate-related problems", "Deforestation harms biodiversity and worsens climate problems."),
        ("Robotics", "improves efficiency in manufacturing, logistics, and some forms of service work", "Robotics increases efficiency in industry and services."),
        ("Digital payments", "speed up transactions and reduce the need for cash handling", "Digital payments make transactions faster and reduce cash use."),
        ("Open-source software", "lets communities inspect, improve, and share code collaboratively", "Open-source software enables collaborative improvement and sharing of code."),
        ("Biodiversity", "helps ecosystems stay resilient and support food, water, and climate systems", "Biodiversity strengthens resilient ecosystems and essential natural systems."),
        ("Video conferencing", "supports remote communication but can cause fatigue during long meetings", "Video conferencing enables remote communication but can cause fatigue."),
        ("Electric grids", "need modernization to support renewable energy and rising demand", "Electric grids must modernize to handle renewables and higher demand."),
        ("Wearable devices", "track health metrics and fitness activity for everyday users", "Wearables monitor health and fitness metrics."),
        ("Food waste", "represents lost resources and can be reduced through better planning", "Food waste wastes resources and can be reduced with better planning."),
        ("Autonomous vehicles", "could improve safety and efficiency but still face regulatory and technical hurdles", "Autonomous vehicles may improve transport but still face technical and regulatory hurdles."),
        ("Ocean pollution", "harms marine life and often comes from plastics and untreated waste", "Ocean pollution damages marine life and is often driven by plastics and waste."),
        ("Financial literacy", "helps people budget, save, and make informed borrowing decisions", "Financial literacy helps people manage money and borrowing wisely."),
        ("Agricultural technology", "can raise crop yields through sensors, automation, and better data", "Agricultural technology can improve yields through data and automation."),
        ("Telemedicine", "expands access to healthcare for patients who cannot easily travel", "Telemedicine improves healthcare access for patients who cannot travel easily."),
        ("Internet of Things", "connects physical devices to collect data and automate tasks", "The Internet of Things connects devices for data collection and automation."),
        ("Climate adaptation", "includes building resilient infrastructure and preparing for extreme weather", "Climate adaptation focuses on resilience and preparation for extreme weather."),
        ("Virtual reality", "creates immersive digital environments for training, entertainment, and design", "Virtual reality creates immersive environments for training and entertainment."),
        ("Museums", "preserve culture and history while educating the public", "Museums preserve culture and educate the public."),
        ("Clean water access", "improves health outcomes and supports community development", "Access to clean water improves health and development."),
        ("Entrepreneurship", "creates innovation and jobs but involves uncertainty and financial risk", "Entrepreneurship drives innovation and jobs but involves risk."),
        ("Teamwork", "helps people combine strengths and solve larger problems together", "Teamwork combines strengths to solve problems more effectively."),
        ("Email", "remains widely used for formal communication and record keeping", "Email is still widely used for formal communication and records."),
        ("Satellites", "support communication, navigation, and weather forecasting across the world", "Satellites enable communication, navigation, and forecasting."),
        ("Air quality", "affects public health and can improve when emissions are reduced", "Air quality influences health and improves when emissions fall."),
        ("Digital archives", "protect historical records and make them easier to search", "Digital archives preserve records and make them easier to access."),
    ]

    items = []
    for subject, body, expected in topics:
        items.append(
            {
                "type": "summary",
                "prompt": f"{subject} {body}.",
                "expected": expected,
                "metadata": {"category": "summary", "difficulty": "medium"},
            }
        )

    assert len(items) == 50
    return items


def main():
    output_dir = Path("benchmarks3")
    output_dir.mkdir(exist_ok=True)

    factual = build_factual_items()
    reasoning = build_reasoning_items()
    code = build_code_items()
    summary = build_summary_items()

    (output_dir / "factual.json").write_text(json.dumps(factual, indent=2), encoding="utf-8")
    (output_dir / "reasoning.json").write_text(json.dumps(reasoning, indent=2), encoding="utf-8")
    (output_dir / "code.json").write_text(json.dumps(code, indent=2), encoding="utf-8")
    (output_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(
        {
            "factual": len(factual),
            "reasoning": len(reasoning),
            "code": len(code),
            "summary": len(summary),
            "output_dir": str(output_dir),
        }
    )


if __name__ == "__main__":
    main()
