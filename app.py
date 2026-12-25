from flask import Flask, render_template, send_from_directory

app = Flask(__name__, template_folder="public", static_folder="public/static")
app.config.update(
    GITHUB_URL="https://github.com/abdullahr-2",
    LINKEDIN_URL="https://www.linkedin.com/in/abdullahr2/",
    CONTACT_EMAIL="abdullahr2.ca@gmail.com",
)

PROJECTS = (
    {
        "name": "WellSimple",
        "repository": "https://github.com/abdullahr-2/wellsimple",
        "stack": ("Python", "FastAPI", "scikit-learn", "Databricks", "JavaScript", "Cloudflare Pages"),
        "about": (
            "For the DSMLC Canary x Chirality 2026 Datathon, my team built a tool that helps "
            "oil field managers decide which wells to repair next and shows crews what worked "
            "on similar jobs. We were finalists for the Strathcona Resources case. I took it "
            "from a local prototype to a hosted app backed by Databricks."
        ),
        "context": "Datathon finalist, team of three",
        "date": "November 2026",
        "video": "https://youtu.be/rk2eHiXGtqk",
        "overview": (
            "Heavy oil wells often need another repair soon after the last one: in the data we "
            "were given, 61% of repair jobs came within 90 days of the previous repair on the "
            "same well. WellSimple ranks wells by their chance of needing a repair in the next 30 "
            "days, using sensor readings and repair history. On later data the model hadn’t seen, "
            "it scored an AUC of 0.818, against 0.716 for a well’s repair history alone. Managers "
            "assign jobs from one portal, and crews use a mobile one to look up similar past "
            "repairs and record what they did."
        ),
        "work_heading": "What I worked on",
        "work": (
            (
                "Deployed the app on Cloudflare Pages and connected it to private Databricks tables, "
                "so a job assigned on one device shows up on another."
            ),
            (
                "Moved fleet scoring behind an authenticated API that ranks 1,336 producing wells "
                "while the model and its inputs stay on the server."
            ),
            (
                "Fixed a bug where duplicate readings on the latest day could count a well twice, and "
                "added a regression test for it."
            ),
            (
                "Wrote checks for the hosted workflow, from ranking wells and assigning a crew to "
                "recording the finished job."
            ),
            (
                "Edited and submitted the team’s demo video."
            ),
        ),
    },
    {
        "name": "Signal",
        "repository": "https://github.com/alijaffary603/HTC-1",
        "stack": ("Python", "React", "TypeScript", "Gemini API", "Google Maps"),
        "about": (
            "At Hack the Change YYC, my team built Signal to help Albertans explore how "
            "planned energy projects could affect demand for their occupation. I built the "
            "regional project map and a career advisor that turns a user’s goals, budget, "
            "and available study time into a step-by-step plan."
        ),
        "context": "Hack the Change YYC, team of four",
        "date": "November 2026",
        "overview": (
            "Power projects are planned years before anyone hires for them. Signal reads the list "
            "of projects waiting to connect to Alberta’s grid, estimates which ones will be "
            "built, and shows what that could mean for 162 occupations across 7 regions. You "
            "enter your job and town, or upload a resume, to see your outlook, related roles, and "
            "a plan for moving into one. The scores are rankings, not hiring forecasts, and our "
            "validation notes cover the tests that didn’t work out."
        ),
        "work_heading": "What I worked on",
        "work": (
            (
                "Integrated Gemini into a Python API that bases career plans on our occupation scores "
                "and checks every suggested resource against a curated catalog."
            ),
            (
                "Built the React screens for the advisor’s follow-up questions and resource links, "
                "plus saved plans where users can tick off steps across visits."
            ),
            (
                "Built a Google Maps explorer for 282 energy project records, with region and project "
                "type filters and a list to fall back on when the map isn’t available."
            ),
            (
                "Wrote 9 unit tests for the advisor and Playwright scenarios for saved plans and API "
                "failures."
            ),
        ),
    },
    {
        "name": "Spring Store",
        "repository": "https://github.com/abdullahr-2/spring-store",
        "stack": ("Java", "Spring Boot", "Spring Data JPA", "MySQL"),
        "about": (
            "I’m developing a store backend as part of a Spring Boot course. I’ve worked "
            "on the relationships between products and categories, queried inventory with "
            "pagination, and built user lookups that return just an ID, name, and email."
        ),
        "context": "Course project, in progress",
        "date": "May 2026 to present",
        "overview": (
            "I’m building this backend while working through Code with Mosh’s Spring Boot course, "
            "to practise data modelling, database migrations, and REST endpoints. The first part "
            "covered persistence with Spring Data JPA. I’m now on the second part, building the "
            "API. The project structure and exercises follow the course."
        ),
        "work_heading": "What I’ve worked on",
        "work": (
            (
                "Modelled users, addresses, profiles, products, categories, and wishlists, with "
                "Flyway migrations to version the schema."
            ),
            (
                "Wrote dynamic product queries with optional name and price filters, plus sorting and "
                "pagination."
            ),
            (
                "Used entity graphs to avoid running an extra query for every related record."
            ),
            (
                "Built endpoints to list users or find one by ID, returning a 404 when the user "
                "doesn’t exist and leaving passwords out of the response."
            ),
        ),
    },
    {
        "name": "Vehicle Dealership",
        "repository": "https://github.com/abdullahr-2/vehicle-dealership",
        "stack": ("Java", "JavaFX", "FXML", "JUnit"),
        "about": (
            "My team built a desktop app for managing a simulated dealership’s inventory, "
            "from motorcycles to planes. I implemented the side-by-side comparison of price, "
            "mileage, horsepower, and model year, along with views for finding the newest "
            "and oldest vehicles on the lot."
        ),
        "context": "University of Calgary course project, team of three",
        "date": "January to April 2026",
        "overview": (
            "A desktop app for keeping track of a dealership’s cars, trucks, motorcycles, and "
            "planes. Users can add, edit, delete, and filter vehicles, pull up statistics such as "
            "the top three by price or mileage, and load or save the inventory as a CSV file."
        ),
        "work_heading": "What I worked on",
        "work": (
            (
                "Built the window that compares two vehicles, including the readable dropdown labels "
                "and a check that both have been selected."
            ),
            (
                "Added the views for the three newest and three oldest vehicles."
            ),
            (
                "Wrote the original inventory backend, which handled vehicle IDs, storage, and "
                "adding, editing, and deleting records."
            ),
            (
                "Implemented the first versions of the four vehicle classes and expanded the team’s "
                "JUnit tests."
            ),
            (
                "Designed the interface and drew the UML diagrams."
            ),
        ),
    },
    {
        "name": "Finding X",
        "repository": "https://github.com/abdullahr-2/finding-x",
        "stack": ("Python", "Flask", "Jinja", "SQLite"),
        "about": (
            "For my CS50x final project, I built a pre-algebra practice app. Students choose "
            "a quiz length, solve randomly generated equations and word problems, then review "
            "their answers alongside the correct ones to see where they went wrong."
        ),
        "context": "CS50x final project, solo",
        "date": "December 2023",
        "video": "https://youtu.be/BfebiavFtPA",
        "overview": (
            "Finding X gives students quick practice solving for an unknown. They pick how many "
            "questions they want, then answer or skip each one. At the end they get a score and a "
            "table of every question with their answer next to the correct one."
        ),
        "work_heading": "How it works",
        "work": (
            (
                "Generates equations for all four operations with random values, and words some of "
                "the addition and subtraction ones as problems."
            ),
            (
                "Picks the answer first and builds the equation around it, so the solution is always "
                "a whole number."
            ),
            (
                "Stores each question and response in SQLite, then uses them to work out the score "
                "and build the review table."
            ),
        ),
    },
)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/projects")
def projects():
    return render_template("projects.html", projects=PROJECTS)


@app.route("/resume")
def resume():
    return render_template("resume.html")


@app.route("/resume-download.pdf")
def download_resume():
    return send_from_directory(app.static_folder, "Abdullah_Rashid_Resume.pdf", as_attachment=True)
