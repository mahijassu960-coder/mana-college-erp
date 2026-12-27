from flask import Flask, render_template, request, redirect

app = Flask(__name__)
college_name = "Mana College of Engineering"
branches = ["CSE", "ECE", "EEE", "MECH", "CIVIL", "AI&ML", "DS", "CS"]
sections = ["A", "B"]

team = [
    {"role": "Chairman", "name": "Dr. Ramesh Babu Garu", "branch": "All"},
    {"role": "Vice Chairman", "name": "Sri Suresh Kumar Garu", "branch": "All"},
    {"role": "Principal", "name": "Dr. Anitha Reddy Garu", "branch": "All"},
    {"role": "Vice Principal", "name": "Dr. Venkatesh Rao Garu", "branch": "All"},
    {"role": "HOD", "name": "Dr. Kavitha Sharma", "branch": "CSE"},
    {"role": "HOD", "name": "Dr. Srinivas Rao", "branch": "ECE"},
    {"role": "HOD", "name": "Dr. Padma Sri", "branch": "EEE"},
    {"role": "HOD", "name": "Dr. Ravi Teja", "branch": "MECH"},
    {"role": "HOD", "name": "Dr. Sunitha Devi", "branch": "CIVIL"},
    {"role": "HOD", "name": "Dr. Arjun Varma", "branch": "AI&ML"},
    {"role": "HOD", "name": "Dr. Meena Kumari", "branch": "DS"},
    {"role": "HOD", "name": "Dr. Karthik Reddy", "branch": "CS"},
]
subjects = {
"CSE": ["Python", "Data Structures", "DBMS", "Operating Systems", "Computer Networks", "Java"],
"ECE": ["Analog Circuits", "Digital Electronics", "Signals and Systems", "Microprocessors", "Communication Systems", "VLSI"],
"EEE": ["Electrical Machines", "Power Systems", "Control Systems", "Power Electronics", "Measurements", "Circuit Theory"],
"MECH": ["Thermodynamics", "Fluid Mechanics", "Manufacturing", "Machine Design", "CAD/CAM", "Heat Transfer"],
"CIVIL": ["Surveying", "Structural Analysis", "Concrete Technology", "Geotechnical", "Transportation", "Hydraulics"],
"AI&ML": ["Machine Learning", "Deep Learning", "Python", "Statistics", "NLP", "Computer Vision"],
"DS": ["Python", "Statistics", "Machine Learning", "Big Data", "Data Visualization", "SQL"],
"CS": ["Cyber Security", "Networks", "Cryptography", "Ethical Hacking", "Cloud Computing", "Operating Systems"],
}
teacher_names = ["Priya Sharma","Rahul Verma","Sneha Reddy","Arun Kumar","Divya Nair","Kiran Rao","Anitha Das","Vikram Singh","Meera Joshi","Rohit Gupta","Kavya Menon","Sanjay Patel","Lakshmi Iyer","Nikhil Bose","Pooja Kulkarni","Amit Shah","Rekha Pillai","Varun Chandra","Shalini Rao","Deepak Yadav","Nandini Rao","Harish Kumar","Swathi Reddy","Manoj Tiwari","Keerthi Naidu","Rajesh Khanna","Bhavya Sri","Surya Prakash","Anjali Gupta","Karthik Nair","Manasa Devi","Pavan Kumar","Shruti Joshi","Vijay Anand","Ramya Krishna","Ashok Kumar","Tejaswi Rao","Naveen Chandra","Harini Priya","Suresh Babu","Mounika Reddy","Pranav Shah","Sravani Das","Ajay Kumar","Deepika Rao","Ramesh Chandra","Vaishnavi Sri","Lokesh Kumar","Chaitanya Rao","Sravya Reddy","Dinesh Kumar","Alekhya Sri","Bhargav Rao","Sowmya Das","Gopi Krishna","Lavanya Sri","Yashwanth Rao","Sruthi Menon","Abhilash Kumar","Meghana Rao","Charan Tej","Nikitha Sri","Sandeep Rao","Aishwarya Das"]
staff = []
n = 0
for branch in branches:
    for subject in subjects[branch]:
        staff.append({"name": teacher_names[n], "branch": branch, "subject": subject, "role": "Subject Teacher", "salary": 60000})
        n += 1
for branch in branches:
    for section in sections:
        staff.append({"name": teacher_names[n], "branch": branch, "subject": section, "role": "Class Teacher", "salary": 65000})
        n += 1
boy_names = ["Mahendra","Rahul","Arun","Kiran","Nikhil","Vamsi","Teja","Sai","Harsha","Pavan","Rohit","Varun","Ajay","Vijay","Charan"]
girl_names = ["Ananya","Priya","Sneha","Divya","Keerthi","Lakshmi","Mounika","Pooja","Roshini","Sravani","Tejaswi","Vaishnavi","Akhila","Bhavya","Chandana"]

students = []
for branch in branches:
    for section in sections:
        for i in range(60):
            if i < 30:
                name = boy_names[i % 15] + " " + chr(65 + i // 15) + "."
                hostel = "Boys" if i < 20 else "None"
            else:
                j = i - 30
                name = girl_names[j % 15] + " " + chr(65 + j // 15) + "."
                hostel = "Girls" if i < 50 else "None"
            type_ = "Management" if i % 4 == 0 else "EAMCET"
            fees = 95000 if type_ == "Management" else 45000
            if hostel != "None":
                fees += 60000
            students.append({"name": name, "branch": branch, "section": section, "type": type_, "hostel": hostel, "fees": fees})
@app.context_processor
def inject_college():
    return {"college_name": college_name}   

@app.route("/")
def dashboard():
    branch_stats = []
    for b in branches:
        a = len([s for s in students if s["branch"] == b and s["section"] == "A"])
        bb = len([s for s in students if s["branch"] == b and s["section"] == "B"])
        branch_stats.append({"branch": b, "a": a, "b": bb, "total": a + bb})
    boys = len([s for s in students if s["hostel"] == "Boys"])
    girls = len([s for s in students if s["hostel"] == "Girls"])                                              
    return render_template("dashboard.html", total=len(students), boys=boys, girls=girls, branch_stats=branch_stats)

@app.route("/management")
def management():
    return render_template("management.html", team=team)

@app.route("/students", methods=["GET", "POST"])
def students_page():
    if request.method == "POST":
        students.append({"name": request.form["name"], "branch": request.form["branch"], "section": request.form["section"], "type": request.form["type"], "hostel": request.form["hostel"], "fees": int(request.form["fees"])})
        return redirect("/students")
    return render_template("student.html", students=students, branches=branches)

@app.route("/hostel")
def hostel():
    boys = [s for s in students if s["hostel"] == "Boys"]
    girls = [s for s in students if s["hostel"] == "Girls"]
    return render_template("hostel.html", boys=boys, girls=girls)

@app.route("/fees")
def fees():
    total = sum(s["fees"] for s in students)
    return render_template("fees.html", total=total, students=students)

@app.route("/delete/<int:i>")
def delete_student(i):
    if 0 <= i < len(students):
        students.pop(i)
    return redirect("/students")

@app.route("/edit/<int:i>", methods=["GET", "POST"])
def edit_student(i):
    if request.method == "POST":
        students[i] = {"name": request.form["name"], "branch": request.form["branch"], "section": request.form["section"], "type": request.form["type"], "hostel": request.form["hostel"], "fees": int(request.form["fees"])}
        return redirect("/students")
    return render_template("edit.html", s=students[i], i=i, branches=branches)
@app.route('/attendance', methods=['GET', 'POST'])
def attendance():
    records = globals().setdefault('attendance_records', [])
    if request.method == 'POST':
        date = request.form.get('date')
        for i, s in enumerate(students):
            status = request.form.get(f'status_{i}', 'Absent')
            records.append({'date': date, 'name': s['name'], 'status': status})
        return redirect('/attendance')
    return render_template('attendance.html', students=students, records=records)
@app.route('/teachers', methods=['GET', 'POST'])
def teachers():
    records = globals().setdefault('staff_records', [])
    if request.method == 'POST':
        date = request.form.get('date')
        for i, t in enumerate(staff):
            status = request.form.get(f'staff_{i}', 'Absent')
            records.append({'date': date, 'name': t['name'], 'status': status})
        return redirect('/teachers')
    for t in staff:
        t['present'] = sum(1 for r in records if r['name'] == t['name'] and r['status'] == 'Present')
        t['payable'] = round(t['salary'] / 30 * t['present']) if records else t['salary']
    return render_template('teachers.html', staff=staff, branches=branches)

if __name__ == "__main__":
    app.run(debug=True)