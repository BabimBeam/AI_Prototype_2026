from flask import Flask,  flash, redirect, request, render_template, make_response, url_for
import json
import sys
import os

app = Flask(__name__)


@app.route("/")  #บอกว่าเรียกใช้ web ไหน
def helloworld():
    return "Hello, World! Chayada"

@app.route("/aiprototype")  #บอกว่าเรียกใช้ web ไหน
def helloKKU():
    return """<h1>AI Prototype</h1> <h2>Department of Statistics, Khon Kaen University</h2>"""


# ---------------------------------------------------------------
# ข้อมูล CV ของ Chayada  (แก้ไขข้อมูลทั้งหมดได้ที่นี่ที่เดียว)
# หน้าเว็บจะดึงข้อมูลจาก dictionary นี้ไปแสดงผลอัตโนมัติ
# ---------------------------------------------------------------
CV_DATA = {
    "name": "Chayada",                      # ใส่นามสกุลเพิ่มได้ เช่น "Chayada Xxxxx"
    "pronouns": "She/Her",
    "headline": "Statistics Student | Data Science & AI Prototype Enthusiast | Python · Flask · Machine Learning",
    "location": "Khon Kaen, Thailand",
    "current_org": "Department of Statistics, Khon Kaen University",
    "school": "Khon Kaen University",
    "connections": "500+",
    "followers": 612,
    "profile_views": 128,
    "post_impressions": 1045,

    "about": (
        "I am a Statistics student at the Department of Statistics, Faculty of Science, "
        "Khon Kaen University, with a strong interest in turning data into practical AI applications. "
        "In the AI Prototype course I build end-to-end prototypes: from cleaning and analysing data, "
        "training machine learning models, to deploying them as web applications with Flask, HTML, CSS and JavaScript.\n\n"
        "I enjoy statistical modelling, data visualisation and building small tools that help people make better decisions. "
        "I am looking for opportunities in data analytics, data science and AI development where I can keep learning and create real impact."
    ),

    "open_to": "Internships & entry-level roles in Data Analyst, Data Scientist, AI/ML Engineer",

    "experience": [
        {
            "title": "AI Prototype Developer (Course Project)",
            "org": "Department of Statistics, Khon Kaen University",
            "type": "Project-based",
            "period": "2026 – Present",
            "location": "Khon Kaen, Thailand · On-site",
            "logo": "KKU",
            "bullets": [
                "Developed web applications with Flask that expose AI/statistical models through simple web pages and APIs.",
                "Designed front-end pages using HTML, CSS and JavaScript, including this LinkedIn-style CV website.",
                "Deployed the app on a local server (host 0.0.0.0, port 5001) for classmates to test on the same network.",
            ],
            "skills": ["Flask", "Python", "HTML/CSS", "JavaScript"],
        },
        {
            "title": "Data Analysis Projects",
            "org": "Department of Statistics, Khon Kaen University",
            "type": "Coursework",
            "period": "2024 – Present",
            "location": "Khon Kaen, Thailand",
            "logo": "STAT",
            "bullets": [
                "Applied descriptive and inferential statistics, regression and hypothesis testing to real-world datasets.",
                "Created visual reports and dashboards to communicate findings clearly to non-technical audiences.",
            ],
            "skills": ["Statistics", "R", "Data Visualization"],
        },
    ],

    "education": [
        {
            "school": "Khon Kaen University",
            "degree": "Bachelor of Science – B.Sc., Statistics",
            "period": "2023 – 2027",
            "logo": "KKU",
            "detail": "Faculty of Science, Department of Statistics",
            "activities": "AI Prototype · Machine Learning · Statistical Computing · Data Mining",
        },
    ],

    "skills": [
        {"name": "Python", "endorse": 24, "note": "AI Prototype course"},
        {"name": "Flask", "endorse": 18, "note": "AI Prototype Developer (Course Project)"},
        {"name": "Statistical Analysis", "endorse": 31, "note": "Department of Statistics, KKU"},
        {"name": "Machine Learning", "endorse": 15, "note": "AI Prototype course"},
        {"name": "HTML / CSS / JavaScript", "endorse": 12, "note": "CV Website project"},
        {"name": "R Programming", "endorse": 20, "note": "Data Analysis Projects"},
        {"name": "SQL", "endorse": 9, "note": "Coursework"},
        {"name": "Data Visualization", "endorse": 14, "note": "Data Analysis Projects"},
    ],

    "projects": [
        {
            "name": "LinkedIn-style CV Website",
            "period": "Dec 2026",
            "desc": "Personal CV website built with Flask, Jinja2 templates, HTML, CSS and JavaScript. Data is stored in Python and rendered dynamically.",
            "tags": ["Flask", "HTML", "CSS", "JavaScript"],
            "link": "/ChayadaCV",
        },
        {
            "name": "AI Prototype Web App",
            "period": "2026",
            "desc": "First Flask application for the AI Prototype course with multiple routes, serving pages for the Department of Statistics, KKU.",
            "tags": ["Python", "Flask"],
            "link": "/aiprototype",
        },
    ],

    "certifications": [
        {"name": "AI Prototype (Course)", "issuer": "Khon Kaen University", "date": "2026"},
        {"name": "Python for Data Science", "issuer": "Online course", "date": "2025"},
    ],

    "languages": [
        {"name": "Thai", "level": "Native or bilingual proficiency"},
        {"name": "English", "level": "Professional working proficiency"},
    ],

    "contact": {
        "email": "chayada@example.com",                     # เปลี่ยนเป็นอีเมลจริง
        "phone": "",                                        # ใส่เบอร์ (ถ้าต้องการแสดง)
        "github": "https://github.com/your-username",       # เปลี่ยนเป็น GitHub จริง
        "website": "http://localhost:5001/ChayadaCV",
    },
}


@app.route("/ChayadaCV")  # หน้า CV สไตล์ LinkedIn
def chayada_cv():
    # ถ้ามีรูป static/images/profile.jpg จะใช้รูปนั้น ถ้าไม่มีจะแสดงตัวอักษรย่อแทน
    has_photo = os.path.exists(os.path.join(app.static_folder, "images", "profile.jpg"))
    return render_template("ChayadaCV.html", cv=CV_DATA, has_photo=has_photo)


@app.route("/api/ChayadaCV")  # ส่งข้อมูล CV เป็น JSON (เผื่อใช้กับ JavaScript หรือแอปอื่น)
def chayada_cv_api():
    return app.response_class(json.dumps(CV_DATA, ensure_ascii=False, indent=2),
                              mimetype="application/json")
@app.route('/receive_get', methods=['GET'])
def web_service_API_GET():
    msg = request.args.get('msg')
    name = request.args.get('name')
    print(f'the input message from GET is {msg} from {name}.')
    return f'{msg} from {name} received !'

@app.route('/receive_post',methods=['POST']) 
def web_service_API_POST():

    payload = request.data.decode("utf-8")
    inmessage = json.loads(payload) # ทำ json

    print(inmessage)
    
    
    json_data = json.dumps({'y': 'received!'}) # ส่งกลับไปว่าได้รับเเล้ววว
    return json_data

if __name__ == "__main__":   # run code
    app.run(host='0.0.0.0',debug=True,port=5001) #host='0.0.0.0' = run on internet ,port=5001
    


