#======LISTS AND DICTIONARIES=====
projects = [
    {
      "title": "Tank Wars",
      "summary": "A multiplayer tank battle game, inspired by Wii Play's Tanks!, built in C# for a university course.",
      "description":
      [
          "Tank Wars is a top-down tank battle arena where you pick your tank and go head-to-head with other players on a shared server, all fighting for the highest score. Scattered around the arena are power-ups that charge up a high-powered laser shot, which can turn a match around fast.",
          "My partner and I built it over a semester for Software Practice (CS 3500), completely from scratch using .NET and Windows Forms. Under the hood, the game runs on a client/server setup: the server keeps track of the whole game world, and each player's client sends and receives updates as standard JSON messages.",
          "To keep everything organized, we structured the project around the MVC (Model-View-Controller) pattern, keeping the game's data and rules separate from what's drawn on screen and from the code that handles player input. That separation made it much easier to work on one part of the game without breaking another."
      ],
      "tags": [".NET", "Windows Forms", "JSON", "C#", "Visual Studio"],
      "slug": "tank-wars",
      "repo": "https://github.com/Obsydian-Falcon/Tank-Wars/tree/main",
    },
    {
      "title": "Population Simulator",
      "summary": "A C++ program that simulates how fox and rabbit populations rise and fall over time.",
      "description":
      [
          "The Population Simulator is a C++ program, compiled with gcc, that simulates how populations of foxes and rabbits change over time. When you run it, you enter a starting number of rabbits and foxes, and the simulation takes it from there.",
          "As the program runs, it prints the results right in the terminal: an 'X' stands for a fox and an 'O' stands for a rabbit. The X's and O's are laid out as a graph, so you can watch each population rise and decline as time goes on."
      ],
      "tags": ["C++", "gcc"],
      "slug": "population-simulator",
    },
    {
      "title": "ShowSpotter",
      "summary": "My university capstone: a website for finding and buying tickets to smaller local shows in Utah.",
      "description":
      [
          "ShowSpotter was my capstone project for Software Development at the University of Utah. The idea was to scrape local venues in Utah to find smaller artists and their shows, then give users one front-end where they could buy tickets to those shows instead of having to visit multiple sites for information.",
          "Here's how the project came together. First, the team scraped local venues for shows and artists, then used the APIs from sites like Last.fm and Spotify to fuel a recommendation algorithm that compared each user's music taste to the scraped artists and shows. Next, the shows and venues were displayed using JavaScript and React, along with some CSS for styling. Finally, information about users, venues, shows, and the like was stored in a PostgreSQL database, and the whole website was hosted on AWS.",
          "Of course, I didn't do the project alone. It was a group effort, and I worked with three other amazing students to bring ShowSpotter to life. It was a wonderful time from start to finish.",
          "My contributions included setting up the SQLite database for our development environment, and later helping migrate the whole thing to PostgreSQL for production. I also dabbled in the React and CSS side of the site to better understand those technologies, and in the end, one of my teammates and I styled the site to the group's liking in time for the end of the semester.",
          "Along the way, I learned how a site goes from the earliest stages of ideation all the way to production on a server. It was a learning experience for sure, and one that I cherish deeply."
      ],
      "tags": ["JavaScript", "React", "CSS", "AWS", "PostgreSQL", "SQLite"],
      "slug": "showspotter",
    },
    {
      "title": "Portfolio Website",
      "summary": "This site: a fast, secure portfolio I built by hand with FastAPI, Jinja2, HTML, and CSS.",
      "description":
      [
          "Since I started university, I have wanted to have my own website. Sometimes I dreamed it would be for my own personal musings. Other times I thought of treating it as a personal vault of information. In the end, I decided I wanted a site to act as my portfolio and showcase my skills. So that is what you see before you today.",
          "I built the site to be as responsive and efficient as possible with the data it loads, while still looking good. I started with some basic HTML and a little CSS to make things appear in the right place. Next came templating. I had used Django in school before but didn't particularly like it, and I wanted to use FastAPI, so I went with Jinja2. With a shared base template, I could avoid recreating each page's HTML from scratch. After templating, I used FastAPI to actually serve the pages, with Python defining the routes and functions that handle the data. Throughout the process, I referenced the MDN, Jinja2, and FastAPI documentation to browse examples and get an idea of where I was going.",
          "Speed and security were priorities from day one. There are no frameworks and no JavaScript, the font is self-hosted, and the images are compressed, which earned the site a perfect 100 in every Lighthouse category. The contact form validates everything on the server, catches spam bots with a honeypot field, and stores messages in a SQLite database through SQLModel. Every page is also sent with security headers, including a strict Content Security Policy.",
          "In the end, I finished with what I consider to be a very nice site that matches the look and feel I was hoping for while following best security practices and being quick as all get-out. I hope to keep adding to the site as my projects grow, and I hope you'll keep visiting to see what's new!"
      ],
      "tags": ["HTML", "CSS", "Python", "FastAPI", "Jinja2", "SQLite", "SQLModel"],
      "slug": "portfolio-website",
      "repo": "https://github.com/Obsydian-Falcon/Personal_Website",
    },
]
