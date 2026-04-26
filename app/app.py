from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    products = [
        {
            "title": "MySQL AI",
            "desc": "Build intelligent data applications with integrated AI-ready database capabilities."
        },
        {
            "title": "Enterprise Edition",
            "desc": "Advanced security, management, monitoring, and support for business-critical workloads."
        },
        {
            "title": "OEM / ISV",
            "desc": "Embed MySQL into commercial products with flexible distribution and support options."
        },
        {
            "title": "Cluster CGE",
            "desc": "High-availability architecture for telecom and mission-critical distributed systems."
        }
    ]

    webinars = [
        {
            "title": "Introducing MySQL 9.7 LTS",
            "meta": "Tuesday, May 12, 2026",
            "desc": "A look at new developer-focused features, performance updates, and security improvements."
        },
        {
            "title": "MySQL Global Forum",
            "meta": "On-Demand",
            "desc": "Highlights from the MySQL ecosystem and innovation roadmap."
        },
        {
            "title": "Enterprise Edition Onboarding",
            "meta": "On-Demand",
            "desc": "Overview of onboarding, support, and the latest enterprise capabilities."
        }
    ]

    return render_template("index.html.j2", products=products, webinars=webinars)

@app.route("/downloads")
def downloads():
     
     return render_template("downloads.html.j2")