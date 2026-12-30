from flask import Flask, request
import json

app = Flask(__name__)

# naam, role, city, stipend, link
data = [
("Google","Software Intern","Bangalore","50000","https://careers.google.com"),
("Microsoft","Data Intern","Hyderabad","40000","https://careers.microsoft.com"),
("Amazon","SDE Intern","Bangalore","45000","https://www.amazon.jobs"),
("Meta","Engineering Intern","Remote","60000","https://www.metacareers.com"),
("Apple","Software Intern","Hyderabad","50000","https://www.apple.com/careers"),
("Netflix","Engineering Intern","Remote","60000","https://jobs.netflix.com"),
("Adobe","Software Intern","Noida","40000","https://careers.adobe.com"),
("Salesforce","Tech Intern","Hyderabad","35000","https://www.salesforce.com/company/careers"),
("Uber","Engineering Intern","Bangalore","50000","https://www.uber.com/careers"),
("Oracle","Software Intern","Bangalore","30000","https://www.oracle.com/careers"),
("IBM","Tech Intern","Pune","25000","https://www.ibm.com/careers"),
("Intel","Hardware Intern","Bangalore","35000","https://www.intel.com/content/www/us/en/jobs/jobs-at-intel.html"),
("Nvidia","AI Intern","Pune","50000","https://www.nvidia.com/en-us/about-nvidia/careers"),
("Samsung","Software Intern","Noida","30000","https://www.samsung.com/in/about-us/careers"),
("Flipkart","Design Intern","Remote","25000","https://www.flipkartcareers.com"),
("Zomato","Marketing Intern","Gurgaon","20000","https://www.zomato.com/careers"),
("Swiggy","Product Intern","Remote","25000","https://careers.swiggy.com"),
("Razorpay","Frontend Intern","Bangalore","30000","https://razorpay.com/jobs"),
("Zerodha","Backend Intern","Bangalore","30000","https://zerodha.com/careers"),
("CRED","Design Intern","Bangalore","35000","https://careers.cred.club"),
("PhonePe","Data Intern","Pune","30000","https://www.phonepe.com/careers"),
("Paytm","Software Intern","Noida","20000","https://paytm.com/careers"),
("Meesho","Product Intern","Remote","25000","https://www.meesho.io/careers"),
("Ola","Tech Intern","Bangalore","20000","https://www.olacabs.com/careers"),
("Dream11","Engineering Intern","Mumbai","40000","https://www.dream11.com/careers"),
("Groww","Software Intern","Bangalore","35000","https://groww.in/careers"),
("Zepto","Operations Intern","Mumbai","20000","https://www.zeptonow.com/careers"),
("Blinkit","Data Intern","Gurgaon","25000","https://blinkit.com/careers"),
("Nykaa","Marketing Intern","Mumbai","18000","https://www.nykaa.com/careers"),
("Myntra","Design Intern","Bangalore","25000","https://careers.myntra.com"),
("TCS","IT Intern","Mumbai","15000","https://www.tcs.com/careers"),
("Infosys","Systems Intern","Pune","15000","https://www.infosys.com/careers"),
("Wipro","Tech Intern","Chennai","12000","https://careers.wipro.com"),
("HCLTech","Software Intern","Noida","15000","https://www.hcltech.com/careers"),
("Tech Mahindra","IT Intern","Pune","12000","https://careers.techmahindra.com"),
("Accenture","Analyst Intern","Bangalore","20000","https://www.accenture.com/in-en/careers"),
("Cognizant","Programmer Intern","Chennai","15000","https://careers.cognizant.com"),
("Capgemini","Software Intern","Pune","15000","https://www.capgemini.com/careers"),
("Deloitte","Consulting Intern","Hyderabad","25000","https://www2.deloitte.com/in/en/careers.html"),
("EY","Audit Intern","Mumbai","20000","https://www.ey.com/en_in/careers"),
("KPMG","Finance Intern","Delhi","20000","https://kpmg.com/in/en/careers.html"),
("PwC","Consulting Intern","Bangalore","22000","https://www.pwc.in/careers.html"),
("HDFC Bank","Finance Intern","Mumbai","18000","https://www.hdfcbank.com/personal/about-us/careers"),
("ICICI Bank","Banking Intern","Mumbai","18000","https://www.icicicareers.com"),
("SBI","Banking Intern","Delhi","15000","https://sbi.co.in/web/careers"),
("Reliance Jio","Tech Intern","Mumbai","20000","https://careers.jio.com"),
("Airtel","Marketing Intern","Gurgaon","20000","https://www.airtel.in/careers"),
("Tata Motors","Engineering Intern","Pune","18000","https://www.tatamotors.com/careers"),
("Mahindra","Engineering Intern","Mumbai","18000","https://www.mahindra.com/careers"),
("ISRO","Research Intern","Bangalore","10000","https://www.isro.gov.in/Careers.html"),
("DRDO","Research Intern","Delhi","10000","https://www.drdo.gov.in/careers"),
("Unacademy","Content Intern","Remote","15000","https://unacademy.com/careers"),
("Byjus","Sales Intern","Bangalore","15000","https://byjus.com/careers-at-byjus"),
("Physics Wallah","Content Intern","Noida","15000","https://www.pw.live/careers"),
("Internshala","Marketing Intern","Remote","12000","https://internshala.com/internships"),
("LinkedIn","Software Intern","Bangalore","45000","https://careers.linkedin.com"),
("Spotify","Engineering Intern","Remote","45000","https://www.lifeatspotify.com/jobs"),
("Airbnb","Data Intern","Remote","45000","https://careers.airbnb.com"),
("Atlassian","Software Intern","Remote","50000","https://www.atlassian.com/company/careers"),
("Zoho","Software Intern","Chennai","20000","https://www.zoho.com/careers"),
]
internships = [{"company":a,"role":b,"city":c,"stipend":d,"link":e} for a,b,c,d,e in data]
reports = []

@app.route("/")
def home():
    search = request.args.get("search", "").lower()
    cards = ""
    for i, job in enumerate(internships):
        if search in job["company"].lower() or search in job["role"].lower():
            cards += f"<div class='card' onclick='showPopup({i})'><h3>{job['company']} ✅</h3><p>{job['role']}</p><p>{job['city']} | Rs {job['stipend']}/month</p><button>Details Dekho</button></div>"
    return f"""
    <html><head><title>TrustIntern</title><style>
    body {{ font-family: Arial; color: white; text-align: center; margin: 0; padding: 20px; background: linear-gradient(135deg, #1a0033, #000000, #4b0082); min-height: 100vh; }}
    .grid {{ display: flex; flex-wrap: wrap; justify-content: center; gap: 15px; }}
    .card {{ background: rgba(128,0,255,0.18); border: 1px solid #9d4edd; width: 230px; padding: 15px; border-radius: 15px; cursor: pointer; transition: 0.3s; }}
    .card:hover {{ transform: translateY(-6px) scale(1.03); background: rgba(157,78,221,0.35); }}
    button {{ background: #9d4edd; color: white; border: none; padding: 9px 16px; border-radius: 20px; cursor: pointer; }}
    input {{ padding: 10px; border-radius: 20px; border: none; width: 260px; }}
    #popup {{ display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.8); justify-content: center; align-items: center; }}
    .popup-box {{ background: linear-gradient(160deg, #3c096c, #10002b); padding: 30px; border-radius: 20px; width: 300px; animation: pop 0.35s ease; }}
    @keyframes pop {{ from {{ transform: scale(0.6); opacity: 0; }} to {{ transform: scale(1); opacity: 1; }} }}
    </style></head><body>
    <h1>TrustIntern 🎓</h1>
    <p>Sirf verified internships. Total: {len(internships)} | Paisa maangne wali internship = fraud.</p>
    <form><input name='search' placeholder='Company ya role search karo'> <button>Search</button></form><br>
    <div class='grid'>{cards}</div>
    <div id='popup' onclick='hidePopup()'><div class='popup-box' onclick='event.stopPropagation()'>
    <h2 id='p-company'></h2><p id='p-role'></p><p id='p-city'></p><p id='p-stipend'></p>
    <a id='p-link' target='_blank'><button>Apply Karo</button></a><br><br>
    <button onclick='hidePopup()'>Band Karo</button></div></div>
    <h2>Fraud Report Karo 🚨</h2>
    <form action='/report' method='post'><input name='company' placeholder='Company ka naam'> <button>Report</button></form>
    <p>Total reports: {len(reports)}</p>
    <script>
    let jobs = {json.dumps(internships)};
    function showPopup(i) {{
        document.getElementById('p-company').innerText = jobs[i].company + " ✅ Verified";
        document.getElementById('p-role').innerText = "Role: " + jobs[i].role;
        document.getElementById('p-city').innerText = "City: " + jobs[i].city;
        document.getElementById('p-stipend').innerText = "Stipend: Rs " + jobs[i].stipend + "/month";
        document.getElementById('p-link').href = jobs[i].link;
        document.getElementById('popup').style.display = "flex";
    }}
    function hidePopup() {{ document.getElementById('popup').style.display = "none"; }}
    </script></body></html>
    """

@app.route("/report", methods=["POST"])
def report():
    reports.append(request.form["company"])
    return "<h2>Report mil gayi, dhanyavaad!</h2><a href='/'>Wapas jao</a>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)