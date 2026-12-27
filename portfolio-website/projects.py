#======LISTS AND DICTIONARIES=====
projects = [
    {
      "title": "Tank Wars", 
      "summary":"A game like Wii Play's Tanks!", 
      "description": 
      [
          "Tank Wars is a top-down tank battle arena where you pick your tank and go head-to-head with other players on a shared server, all fighting for the highest score. Scattered around the arena are power-ups that charge up a high-powered laser shot, which can turn a match around fast.",
          "My partner and I built it over a semester for Software Practice (CS 3500), completely from scratch using .NET and Windows Forms. Under the hood, the game runs on a client/server setup: the server keeps track of the whole game world, and each player's client sends and receives updates as standard JSON messages.",
          "To keep everything organized, we structured the project around the MVC (Model-View-Controller) pattern, keeping the game's data and rules separate from what's drawn on screen and from the code that handles player input. That separation made it much easier to work on one part of the game without breaking another."
      ],
      "tags": [".NET", "Windows Forms", "JSON", "C#", "Visual Studio"],
      "slug": "tank-wars",
    },
    {
      "title": "Population Simulator", 
      "summary":"A simple project to mimic fox and rabbit populations", 
      "tags": ["C++", "gcc"],
      "slug": "population-simulator",
    },
    {
      "title": "ShowSpotter", 
      "summary":"A website to show local shows happening in your area", 
      "tags": ["JavaScript", "React", "CSS", "AWS"],
      "slug": "showspotter",
    },
]
