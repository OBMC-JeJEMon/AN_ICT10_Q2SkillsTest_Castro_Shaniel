from pyscript import document

def display(event=None):

    clubdeets = {
    "club1": {
      "name": "Math Club", 
      "description": "Where numbers come alive! Solve problems, crack puzzles, and sharpen your logic—plus, survive every pop quiz with style",
      "time": "Monday, 3:00 PM - 5:00 PM",
      "location": "Room Cong TV",
      "teacher": "Angelina Magdangal",
      "numberofstudents": "21"
        },
    "club2": {
     "name": "English Club",
     "description": "For word lovers and grammar warriors! Speak, write, and debate your way to literary greatness… with a side of fun and creativity",
     "time": "Tuesday and Thursday, 2:00 PM - 4:30 PM",
     "location": "Room Alex G.",
     "teacher": "Maria Lourize Makiling",
     "numberofstudents": "36"
      },
    "club3": {
      "name": "Filipino Club",
      "description": "Samahan ng mga kabataang nagmamahal sa wikang Filipino, panitikan, at kultura ng ating bayan.",
      "time": "Wednesday and Friday, 1:00 PM - 2:00 PM",
      "location": "Room Toni. F",
      "teacher": "Winmhar Marquez",
      "numberofstudents": "25"
        },
    "club4": {
      "name": "Social Studies Club",
      "description": "Explore history, culture, and society… and maybe spill a little tea along the way. Travel through time without leaving your seat!",
      "time": "Friday, 3:30 PM - 5:00 PM",
      "location": "Room Toni G.",
      "teacher": "Sean Patrick Mendes",
      "numberofstudents": "29"
        },
    "club5": {
      "name": "TLE Club",
      "description": "Hands-on, practical, and full of creativity! Learn skills, make cool projects, and prove that teamwork + diskarte = success.",
      "time": "Monday, 1:00 PM - 3:00 PM",
      "location": "Room Mommy Pinty",
      "teacher": "Roselle Ann Santos ",
      "numberofstudents": "23"
        },
    "club6": {
      "name": "ICT Club",
      "description": "Tech, coding, and all things digital! Solve glitches, create apps, and surf the cyber world like a pro—fun included.",
      "time": "Friday, 12:00 - 2:00 PM",
      "location": "Tecktok Room",
      "teacher": "Luisito Manzano",
      "numberofstudents": "31"
        },

    }

    selection = document.querySelector("#clubavailable").value

    if selection in clubdeets:
        info = clubdeets[selection]

        details_list = [
            f"Description: {info['description']}",
            f"Meeting Time: {info['time']}",
            f"Location: {info['location']}",
            f"Club Moderator: {info['teacher']}",
            f"Number of Members: {info['numberofstudents']}"
        ]

        document.querySelector("#displayTitle").innerText = info["name"]
        document.querySelector("#displayContent").innerText = "\n".join(details_list)
        
        document.querySelector("#clubInfoDisplay").style.display = "block"