#!/usr/bin/env python3
"""Builds index.html and projects/*.html. Edit the content below, then run:  python tools/build.py
To add a real photo to a project, save it as assets/img/projects/<slug>.jpg and rebuild.
Extra photos: <slug>-2.jpg, <slug>-3.jpg ..."""
from pathlib import Path
from html import escape as e
import json

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://vineeth1075.github.io/"
EMAIL = "vineethputhran1@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/vineeth-puthran/"
CV = "assets/Vineeth_Puthran_CV.pdf"

PROJECTS = [
 dict(slug="jacquard", title="Digitally controlled Jacquard punch card reproduction",
  short="Jacquard punch card system", where="TU Chemnitz, M.Sc. team project", when="Final presentation April 2026",
  summary="A digital control prototype that lets a mechanical copying machine reproduce punch cards from data.",
  overview="An Applied Engineering Project at the Professorship of Forming Technology, TU Chemnitz, to add digital control to a mechanical punch card copying machine.",
  problem="The copying machine is purely mechanical. The task was to reproduce punch cards from digital data, which means linking mechanical motion to digital signal processing.",
  contribution="Member of the project team. Worked on the digital control prototype: a distributed CAN network with a Raspberry Pi as master, and STM32 and MOSFET driven solenoid arrays for actuation.",
  method=["Take the punch pattern as digital data","Raspberry Pi master distributes commands over CAN","STM32 nodes switch MOSFET driver stages","Solenoid arrays actuate the mechanism"],
  tools=["Raspberry Pi","STM32","CAN Bus","MOSFET drivers","Solenoid actuators"],
  outcomes=["Working on the project, the two copying machine groups each built a prototype.","Presented at TU Chemnitz on 8 April 2026, supervised by university staff and industry partners ATG Automations-Technik Gröditz and STW Sächsische Textilwerke."],
  link=("TU Chemnitz news report","https://www.tu-chemnitz.de/mb/UT/news.php"),
  main=("jq-bench.jpg",1344,756,"Jacquard prototype with rows of spring-loaded levers on a workbench beside a screen running a control program","The prototype on the bench, with its control electronics on top and the control program on screen."),
  alt="Jacquard prototype",
  photos=[("jq-pneumatics.jpg",756,900,"Valves on top of the prototype connected by blue tubing to cylinders on its side","Pneumatic side: valves on top, connected by blue tubing to the cylinders."),
          ("jq-springs.jpg",1344,756,"Close-up of three rows of levers and coil springs","Close-up of the rows of levers and return springs.")],
  photos_wide=True,
  clip=("jacquard-prototype.mp4","jq-poster.jpg",848,478,"The prototype running (about 1.5 minutes, no sound).")),
 dict(slug="tata-power-robot", title="Semi-automated switchyard surveillance and maintenance robot",
  short="Tata Power switchyard robot", where="Team Abhiyantra with Tata Power", when="August 2022 to February 2023",
  summary="A wheeled robot for cleaning, greasing and monitoring equipment in a 110 kV switchyard.",
  overview="A task-specific, semi-automatic wheeled robot developed jointly with Tata Power by the eight-person student team Abhiyantra.",
  problem="Maintenance in a 110 kV switchyard is hazardous. Tata Power asked for cleaning of insulator posts, greasing of isolator joints above them, and thermal scanning with wireless monitoring.",
  contribution="Mechanical designer of the team. Led the mechanical design of the wheeled platform and optimised actuator load distribution.",
  method=["Capture Tata Power's three maintenance tasks","Design a wheeled chassis with steering for uneven ground","Mount a SCARA arm with a combined cleaning and greasing end effector","Add a detachable thermal scanning assembly"],
  tools=["SolidWorks","AutoCAD","SCARA kinematics","Mechanical design","Actuator sizing"],
  outcomes=["Reduced critical maintenance time by over 60%.","Robot dispatched within seven months of the assignment.","Letter of appreciation from Tata Power."],
  video="zAK9guQwYPk",
  main=("tata-robot-finished.jpg",1200,1600,"The finished switchyard robot with its yellow control panel, beside a person holding the arm end effector","The finished robot, with panels for thermal scanning, arm system and locomotion, and the arm's end effector held up beside it."),
  alt="Switchyard robot"),
 dict(slug="wig-aircraft", title="Wing-in-ground effect aircraft",
  short="Wing-in-ground effect aircraft", where="Bachelor's project, University of Mumbai", when="June 2022 to March 2023",
  summary="A small ground effect craft with a NACA 4412 wing, gyroscopic stabilisation and radio control.",
  overview="My bachelor's project: design, analysis and manufacturing of a vehicle that flies close to a surface to use ground effect.",
  problem="Flying just above a surface changes the lift of a wing. The design had to make use of that effect while staying stable.",
  contribution="Designed the vehicle with gyroscopic stabilisation and carried out the aerodynamic analysis of the airfoil.",
  method=["Choose the NACA 4412 airfoil","CFD in Ansys Fluent at 4° and 6° angle of attack","Build with BLDC motor propulsion and a gyroscope sensor","Control by RF transmitter and test for lift"],
  tools=["Ansys Fluent","SolidWorks","BLDC motors","Gyroscope","RF control"],
  main=("wig-cad.jpg",1600,900,"CAD render of the wing-in-ground effect aircraft with twin propellers and T-tail","CAD model of the aircraft, with two motors on a front spar, short wings and a T-tail."),
  photos=[("wig-prototype.jpg",960,1280,"Finished prototype of the aircraft on a paved courtyard","The built prototype."),
          ("wig-prototype-weighing.jpg",1200,1600,"Prototype on a weighing scale with the battery and wiring visible","Weighing the prototype: 2.124 kg on the scale.")],
  outcomes=["Built a physical prototype from the CAD design, weighing about 2.1 kg.","CFD study of the airfoil's behaviour at 4° and 6° in ground effect.","Technical report on the NACA 4412 analysis, March 2023."]),
 dict(slug="fuel-cell-prognostics", title="PEM fuel cell degradation modelling and prognostics",
  short="Fuel cell prognostics", where="Academic project", when="",
  summary="MATLAB models that filter voltage signals and forecast how a fuel cell system degrades.",
  overview="Predictive degradation models for fuel cell systems, built in MATLAB.",
  main=("pem-fuel-cell.svg",1000,650,"Diagram of a proton exchange membrane fuel cell: hydrogen enters at the anode, oxygen at the cathode, electrons flow through a load and water leaves","Operating principle of a proton exchange membrane (PEM) fuel cell. At the anode, hydrogen splits into protons and electrons. Protons cross the electrolyte membrane, while electrons travel through the external circuit and power the load. At the cathode they meet oxygen and form water."),
  problem="A fuel cell loses performance over time. Planning for reliability needs a forecast of its voltage from noisy measurements.",
  contribution="Developed and validated a seven-state semi-empirical PEM fuel cell degradation model with an Extended Kalman Filter and a 500-particle Particle Filter.",
  method=["Process the measured voltage from the IEEE PHM 2014 dataset","Describe degradation with a seven-state semi-empirical model","Estimate its state with Extended Kalman and Particle Filters","Forecast from successive origins and validate over 155 h windows"],
  tools=["MATLAB","Simulink","Extended Kalman Filter","Particle Filter","Signal processing"],
  outcomes=["End-of-life error at the reference origin, against 576 h measured: 2.8% Particle Filter, 11.4% ensemble, 16.3% EKF.","Analysed errors caused by voltage recovery, and EKF divergence beyond about 880 h.","A nine-state extension using current did not improve the results."],
  figures_title="Results", figures_note="The dashed line in the forecast plots is the 3.25 V end of life threshold and the red line is when it was measured. Select a plot to enlarge it.",
  groups=[("Extended Kalman Filter","Early estimates of end of life scatter widely, and a few forecasts turn upwards.",2),
          ("Particle Filter","All forecasts head downwards. Remaining life estimates are steadier than with the EKF, mostly on the low side.",2),
          ("EKF and PF ensemble","Combining the filters removes the EKF's large spikes in remaining life, which exceed 400 h.",2),
          ("Ensemble with current","With current included, several forecasts from late origins fall much faster than the measured voltage.",1)], alt="MATLAB plot", cover=2,
  figures=[("fuel-ekf-forecasts.jpg",2026,1160,"Voltage forecasts",""),
           ("fuel-ekf-eol.jpg",2009,1163,"End of life and remaining life",""),
           ("fuel-pf-forecasts.jpg",1604,905,"Voltage forecasts",""),
           ("fuel-pf-rul.jpg",1593,452,"Remaining useful life",""),
           ("fuel-ensemble-forecasts.jpg",1596,902,"Voltage forecasts",""),
           ("fuel-ensemble-rul.jpg",1585,492,"Remaining life: all three compared",""),
           ("fuel-ekf-current-forecasts.jpg",1596,902,"Voltage forecasts with current","")]),
 dict(slug="lca-material-flow", title="Industrial material flow analysis and life cycle assessment",
  short="Material flow analysis and LCA", where="TU Chemnitz", when="",
  summary="Comparing water jet cutting, 3D printing and CNC milling as ways to make 25,000 aluminium parts.",
  overview="An IT-supported sustainability evaluation of three production routes for an aluminium product, the Nischel, at 25,000 units: water jet cutting, 3D printing and CNC milling, each followed by painting, quality check and packaging.",
  problem="Improving a process chain starts with seeing where material goes and what environmental impact it causes.",
  contribution="Carried out the environmental impact assessment and modelled the process chains.",
  method=["Map the three process chains and their inputs and waste flows","Model and visualise material flows in Umberto","Assess environmental impacts in OpenLCA","Interpret results for the process"],
  tools=["OpenLCA","Umberto","Life Cycle Assessment","Material flow analysis","Circular product design"],
  outcomes=["Umberto models of the three process chains and an environmental impact assessment."],
  figures_title="Process models in Umberto", figures_note="Each model covers 25,000 units. Select a diagram to see it full size.", alt="Umberto process model",
  figures=[("lca-water-jet.jpg",1233,555,"Water jet cutting route","Inputs are aluminium profile, abrasive granules and energy. Waste flows are aluminium, abrasive, energy and paint."),
           ("lca-3d-printing.jpg",1364,604,"3D printing route","Inputs are aluminium powder, argon and energy. Waste flows are energy, argon and paint."),
           ("lca-cnc-milling.jpg",1336,560,"CNC milling route","Inputs are aluminium profile and energy. Waste flows are aluminium profile, electricity and paint.")]),
 dict(slug="wireless-charging", title="Wireless charging demonstration unit",
  short="Wireless charging demo unit", where="KaviRise Technologies, internship", when="September 2023 to February 2024",
  summary="A demo rig that shows how wireless charging works at different heights and positions.",
  overview="A demo rig to show clients how a wireless charger performs as the pads move apart or off centre.",
  problem="Clients needed to see the effect of gap and alignment on charging.",
  contribution="Designed and built the rig, including its adjustable lift.",
  method=["Design the rig in SolidWorks","Add a lift with a 0 to 60 cm range","Check pad alignment in Ansys Maxwell","Check the lift strength in Ansys Workbench"],
  tools=["SolidWorks","Ansys Maxwell","Ansys Workbench"],
  main=("charging-rig.jpg",1600,1200,"Wireless charging rig with a transmitter coil on the table and the receiver on a height-adjustable crossbar","Alignment rig: the receiver moves up and down above the charging coil."),
  photos=[("charging-frame.jpg",1420,1200,"Aluminium profile frame with two lead screws linked by a chain drive","Lifting frame driven by two chain-linked screws and a hand crank."),
          ("charging-scissor-lift.jpg",1600,1200,"Small scissor lift with a lead screw, black printed base and top, and clear acrylic links","Small screw-driven scissor lift.")],
  photos_wide=True,
  outcomes=["Height adjustable from 0 to 60 cm.","Used in more than five client presentations."]),
 dict(slug="ev-battery-cooling", title="EV battery mounts and cooling system design",
  short="EV battery mounts and cooling", where="Astro Motors, internship", when="June to August 2023",
  summary="Battery mounts and cooling systems for electric vehicles, checked by structural and thermal analysis.",
  overview="Design of battery mounting and cooling components for electric vehicles.",
  problem="A battery pack has to be held securely and kept within its temperature range.",
  contribution="Designed the mounts and cooling systems, ran the analyses and wrote the technical reports.",
  method=["Model mounts and cooling parts in SolidWorks","Structural analysis in Ansys Workbench","Thermal analysis in the Ansys Thermal module","Report design viability for manufacturing"],
  tools=["SolidWorks","AutoCAD","Ansys Workbench","Ansys Thermal"],
  alt="EV battery mounts and dashboard",
  main=("ev-mount-deformation.png",788,501,"Ansys total deformation plot of three battery mount brackets, maximum 0.55 mm","Total deformation of the three mount brackets in Ansys for the 80 kg battery mount case: 0.55 mm maximum."),
  figures=[("ev-mount-brackets.png",875,559,'Mount brackets','The three brackets that carry the battery, with gussets at the lower corners.'),
    ("ev-mount-chassis.png",906,612,'Mounts on the chassis','The brackets hanging from the two side rails of the frame.'),
    ("ev-dash-front.jpg",1380,720,'Front','CAD render of the panel with its openings, switches and stop button.'),
    ("ev-dash-rear.jpg",1302,896,'Rear','CAD render of the back of the panel with covers and mounting tabs.')],
  figures_title="CAD and analysis", figures_note="Select an image to enlarge it.",
  groups=[("Battery mount model","Geometry used for the structural analysis.",2),("Dashboard panel","CAD renders of a vehicle dashboard panel.",2)],
  outcomes=["Maximum deformation of 0.55 mm in the 80 kg battery mount analysis.","Technical reports validating design viability for manufacturing."]),
]
PROJECTS[0]["outcomes"][0] = "Each of the two copying machine groups built a prototype."

# What a recruiter sees first. card = (image in assets/img/projects, "cover" or "contain")
CARD = {
 "tata-power-robot": dict(card=("card-tata.jpg","cover"),
  line="Semi-automated robot for hazardous maintenance in a 110 kV switchyard.",
  role="Led the mechanical design of the wheeled platform and balanced its actuator loads.",
  tools=["SolidWorks","AutoCAD","SCARA arm"],
  result="Cut critical maintenance time by over 60%"),
 "ev-battery-cooling": dict(card=("ev-mount-deformation.png","contain"),
  line="Battery mounts and cooling for electric vehicles, verified by simulation.",
  role="Designed the parts, ran structural and thermal analyses and wrote the reports.",
  tools=["SolidWorks","Ansys Workbench","Ansys Thermal"],
  result="0.55 mm maximum deformation, 80 kg mount case"),
 "wireless-charging": dict(card=("charging-rig.jpg","cover"),
  line="Demonstrator showing wireless charging at varying height and offset.",
  role="Designed and built the rig with its 0 to 60 cm lift; analysed it in Ansys.",
  tools=["SolidWorks","Ansys Maxwell","Ansys Workbench"],
  result="Used in more than five client presentations"),
 "fuel-cell-prognostics": dict(card=("card-fuel.jpg","cover"),
  line="Forecasting the end of life of a PEM fuel cell from voltage data.",
  role="Developed and validated a degradation model with Kalman and Particle Filters.",
  tools=["MATLAB","EKF","Particle Filter"],
  result="2.8% end-of-life error (Particle Filter, reference origin)"),
 "jacquard": dict(card=("jq-bench.jpg","cover"),
  line="Digital control for a mechanical punch card copying machine (team project).",
  tools=["CAN Bus","STM32","Raspberry Pi"],
  result="Working prototype, presented April 2026"),
 "wig-aircraft": dict(card=("wig-cad.jpg","cover"),
  line="Design, CFD and build of a wing-in-ground effect aircraft.",
  tools=["SolidWorks","Ansys Fluent"],
  result="Built a prototype of about 2.1 kg"),
 "lca-material-flow": dict(card=("lca-cnc-milling.jpg","contain"),
  line="Environmental comparison of three ways to make 25,000 aluminium parts.",
  tools=["OpenLCA","Umberto"],
  result="Process chain models and impact assessment"),
}
FEATURED = ["fuel-cell-prognostics","tata-power-robot","ev-battery-cooling","wireless-charging"]
ORDER = FEATURED + ["jacquard","wig-aircraft","lca-material-flow"]
PROJECTS.sort(key=lambda p: ORDER.index(p["slug"]))

def photos(slug):
    d = ROOT/"assets/img/projects"
    return sorted(p.name for p in d.glob("*") if p.stem == slug or p.stem.startswith(slug+"-")) if d.exists() else []

def flow(p):
    """Process diagram built from the project's method steps."""
    steps = "".join(f"<li>{e(s)}</li>" for s in p["method"])
    return f'<ol class="flow">{steps}</ol>'

def icon(slug):
    s = {
     "jacquard": '<rect x="40" y="35" width="240" height="110" rx="4"/>' + "".join(f'<circle class="{"f" if (i*7+j*3)%5<2 else ""}" cx="{62+i*22}" cy="{58+j*22}" r="6"/>' for i in range(10) for j in range(4)),
     "tata-power-robot": '<path d="M70 135h150"/><circle cx="90" cy="145" r="14"/><circle cx="200" cy="145" r="14"/><rect x="80" y="105" width="130" height="30"/><path d="M145 105V55h60l45 25"/><circle class="f" cx="145" cy="55" r="7"/><circle class="f" cx="205" cy="55" r="7"/><circle class="f" cx="250" cy="80" r="7"/>',
     "wig-aircraft": '<path d="M55 92C80 55 160 62 265 100C180 98 110 108 72 104C58 102 52 98 55 92Z"/><path d="M30 145h260"/><path class="d" d="M30 75c80-35 180-22 260 18M30 125c80 8 180 4 260-6"/>',
     "fuel-cell-prognostics": '<path d="M45 30v120h235"/><path d="M45 55l15 6 12-3 14 9 16-2 13 8 17 1 15 7 18 2"/><path class="d" d="M165 83c35 8 70 22 105 48M165 83c35 2 75 9 108 24"/><path class="d" d="M165 40v110"/>',
     "lca-material-flow": '<rect x="35" y="70" width="60" height="40"/><rect x="130" y="70" width="60" height="40"/><rect x="225" y="70" width="60" height="40"/><path d="M95 90h35m-8-6 8 6-8 6M190 90h35m-8-6 8 6-8 6"/><path class="d" d="M255 110v35H65v-35m-6 8 6-8 6 8"/>',
     "wireless-charging": '<path d="M70 150h180"/><rect x="105" y="128" width="110" height="12"/><rect x="105" y="42" width="110" height="12"/><path d="M125 128l70-58M195 128l-70-58M115 68h90"/><path class="d" d="M135 118q25-12 50 0M135 62q25 12 50 0"/>',
     "ev-battery-cooling": '<rect x="55" y="45" width="210" height="75"/>' + "".join(f'<rect x="{67+i*33}" y="55" width="24" height="55"/>' for i in range(6)) + '<path class="d" d="M35 138h60v-9h40v9h40v-9h40v9h70"/><path d="M70 120v30M250 120v30"/>',
    }[slug]
    return f'<svg viewBox="0 0 320 180" aria-hidden="true">{s}</svg>'

def main_figure(p, up):
    f, w, h, alt, cap = p["main"]
    return f'<figure class="model main-figure{' tall' if p['main'][2] > p['main'][1] else ''}"><a href="{up}assets/img/projects/{f}" target="_blank"><img src="{up}assets/img/projects/{f}" width="{w}" height="{h}" alt="{e(alt)}"></a><figcaption>{e(cap)}</figcaption></figure>'

def photo_grid(p, up):
    if "photos" not in p: return ""
    out = "".join(f'<figure class="model"><a href="{up}assets/img/projects/{f}" target="_blank"><img src="{up}assets/img/projects/{f}" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy"></a><figcaption>{e(cap)}</figcaption></figure>' for f, w, h, alt, cap in p["photos"])
    return f'<div class="models"><h2>Prototype</h2><p class="note">Select a photo to enlarge it.</p><div class="plots photos{' wide' if p.get('photos_wide') else ''}">{out}</div></div>'

def video(p):
    if "video" not in p: return ""
    v = p["video"]
    return f'<div class="models"><h2>Project video</h2><div class="video" data-youtube="{v}" data-title="{e(p["short"])} video"><button type="button" class="btn main">Play video</button><p>The video loads from YouTube when you press play.</p></div><p class="note"><a href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener">Watch on YouTube</a></p></div>'

def clip(p, up):
    if "clip" not in p: return ""
    f, poster, w, h, cap = p["clip"]
    return f'<div class="models"><h2>Prototype in operation</h2><figure class="clip"><video controls preload="metadata" playsinline width="{w}" height="{h}" poster="{up}assets/img/projects/{poster}"><source src="{up}assets/video/{f}" type="video/mp4"><a href="{up}assets/video/{f}">Download the video</a></video><figcaption>{cap}</figcaption></figure></div>'

def figures(p, up):
    if "figures" not in p: return ""
    def fig(f, w, h, t, c):
        cap = f"<strong>{e(t)}</strong>" + (f". {e(c)}" if c else "")
        return f'<figure class="model"><a href="{up}assets/img/projects/{f}" target="_blank"><img src="{up}assets/img/projects/{f}" width="{w}" height="{h}" alt="{p["alt"]}: {e(t)}" loading="lazy"></a><figcaption>{cap}</figcaption></figure>'
    if "groups" in p:
        out, i = "", 0
        for title, text, n in p["groups"]:
            out += f'<section class="group"><h3>{e(title)}</h3><p>{e(text)}</p><div class="plots">' + "".join(fig(*x) for x in p["figures"][i:i+n]) + "</div></section>"
            i += n
    else:
        out = "".join(fig(*x) for x in p["figures"])
    return f'<div class="models"><h2>{p["figures_title"]}</h2><p class="note">{p["figures_note"]}</p>{out}</div>'

def visual(p, up=""):
    if "main" in p:
        f, w, h, alt, _ = p["main"]
        return f'<div class="visual diagram"><img src="{up}assets/img/projects/{f}" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy"></div>'
    if "figures" in p:
        f, w, h, t, _ = p["figures"][p.get("cover", -1)]
        return f'<div class="visual diagram"><img src="{up}assets/img/projects/{f}" width="{w}" height="{h}" alt="{p["alt"]}: {e(t)}" loading="lazy"></div>'
    ph = photos(p["slug"])
    if ph:
        return f'<div class="visual photo"><img src="{up}assets/img/projects/{ph[0]}" alt="{e(p["short"])}" loading="lazy"></div>'
    return f'<div class="visual">{icon(p["slug"])}</div>'

def page(title, desc, body, up="", path="", extra=""):
    nav = "".join(f'<li><a href="{up}index.html#{i}">{n}</a></li>' for i, n in
        [("projects","Projects"),("experience","Experience"),("skills","Skills"),("about","About"),("contact","Contact")])
    nav += f'<li><a class="cv" href="{up}{CV}" download>Download CV</a></li>'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f7f8fa">
<script>/* set the theme before the page paints */
(function(){{var t;try{{t=localStorage.getItem('theme')}}catch(e){{}}
if(t!=='light'&&t!=='dark')t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';
document.documentElement.dataset.theme=t}})()</script>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}assets/img/portrait.jpg">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{up}assets/style.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="{up}index.html">Vineeth Puthran</a>
<button class="theme" type="button" aria-label="Switch to dark theme" hidden><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.500 4a8.500 8.500 0 1 0 10.500 10.500Z"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2.500M12 19.500V22M2 12h2.500M19.500 12H22M4.900 4.900l1.800 1.800M17.300 17.300l1.800 1.800M4.900 19.100l1.800-1.800M17.300 6.700l1.800-1.800"/></svg></button>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main"><ul>{nav}</ul></nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap"><p>© 2026 Vineeth Gangadhar Puthran, Chemnitz</p>
<p><a href="mailto:{EMAIL}">Email</a> <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a> <a href="{up}{CV}" download>Download CV</a></p></div></footer>
<script src="{up}assets/main.js"></script>
</body>
</html>
'''

def role(title, org, when, points, link=None, anchor=None):
    li = "".join(f"<li>{e(x)}</li>" for x in points)
    more = f'<a class="seework" href="projects/{link[0]}.html">{e(link[1])}</a>' if link else ""
    aid = f' id="{anchor}"' if anchor else ""
    return f'<article class="role"{aid}><p class="when">{e(when)}</p><div><h3>{e(title)}</h3><p class="org">{e(org)}</p><ul>{li}</ul>{more}</div></article>'

def card(p, featured):
    c = CARD[p["slug"]]
    img, fit = c["card"]
    tools = "".join(f"<li>{e(t)}</li>" for t in c["tools"])
    mine = f'<p class="mine"><strong>My role:</strong> {e(c["role"])}</p>' if featured else ""
    return f'''<li class="card"><div class="shot {fit}"><img src="assets/img/projects/{img}" alt="{e(p["short"])}"{"" if featured else ' loading="lazy"'}></div>
<div class="card-body"><h3><a href="projects/{p["slug"]}.html">{e(p["short"])}</a></h3><p>{e(c["line"])}</p>{mine}
<p class="result">{e(c["result"])}</p><ul class="tags" aria-label="Tools">{tools}</ul></div></li>'''

def home():
    featured = "".join(card(p, True) for p in PROJECTS if p["slug"] in FEATURED)
    others = "".join(card(p, False) for p in PROJECTS if p["slug"] not in FEATURED)
    def chip(n, s):
        if isinstance(s, list):
            links = "".join(f'<a class="inline" href="{a}">{e(t)}</a>' for t, a in s)
            return f'<li class="used"><span>{e(n)}, used in:</span>{links}</li>'
        if s and s.startswith("exp-"):
            return f'<li><a href="#{s}" title="See it in my experience">{e(n)}</a></li>'
        return f'<li><a href="projects/{s}.html" title="See it used in a project">{e(n)}</a></li>' if s else f"<li>{e(n)}</li>"
    def skills(name, items):
        return f'<div class="skill"><h3>{name}</h3><ul class="chips">' + "".join(chip(n, s) for n, s in items) + "</ul></div>"
    body = f'''
<section id="home" class="hero"><div class="wrap">
<img class="portrait" src="assets/img/portrait.jpg?v=2" width="600" height="600" alt="Portrait of Vineeth Puthran">
<div class="intro">
<h1><span class="name">Vineeth Puthran</span> PEM fuel cells and mechanical design</h1>
<p class="lead">I model fuel cell degradation in MATLAB, and design and analyse mechanical parts in CAD and Ansys. M.Sc. Advanced Manufacturing at TU Chemnitz. Open to internships, and to full-time roles after graduating in May 2027.</p>
<ul class="keyskills" aria-label="Key skills"><li>PEM fuel cell modelling</li><li>MATLAB</li><li>Kalman and Particle Filters</li><li>Ansys structural, thermal, CFD</li><li>SolidWorks (CSWP)</li></ul>
<p class="actions"><a class="btn main" href="#projects">View selected projects</a><a class="btn" href="{CV}" download>Download CV</a><a class="btn" href="#contact">Contact me</a></p>
</div></div></section>

<section id="projects"><div class="wrap"><h2>Selected projects</h2><ul class="grid featured">{featured}</ul>
<h2 class="more">More projects</h2><ul class="grid others">{others}</ul></div></section>

<section id="experience" class="alt"><div class="wrap split"><h2>Experience</h2><div>
{role("Student Research Assistant","Materials and Surface Engineering (WOT), TU Chemnitz","Oct 2026 to present",["Built MATLAB and convolutional neural network routines to measure grain size, phase fraction and carbide distribution in steel micrographs.","Prepare metallographic specimens and support laser scanning microscopy of surface topography (ISO 25178)."],anchor="exp-wot")}
{role("Mechanical Design Engineer","Shakti Textiles Pvt. Ltd., Mumbai","Mar to Jul 2024",["Designed large leather-processing machinery and its manufacturing drawings in AutoCAD and SolidWorks.","Standardised drafting processes, cutting lead time by 12%."],anchor="exp-shakti")}
{role("Mechanical Design Intern","KaviRise Technologies Pvt. Ltd., Mumbai","Sep 2023 to Feb 2024",["Ran stress and thermal analyses of electromechanical assemblies in Ansys Workbench.","Checked wireless charging pad alignment in Ansys Maxwell and the lifting assembly's strength."],("wireless-charging","See the charging demo unit"),"exp-kavirise")}
{role("Mechanical Design Intern","Astro Motors Pvt. Ltd., Mumbai","Jun to Aug 2023",["Designed EV battery mounts and cooling systems in SolidWorks.","Ran structural and thermal analyses and reported on manufacturing viability."],("ev-battery-cooling","See the battery mount analysis"),"exp-astro")}
{role("Design Engineer and Co-founder","Abhiyantra, student team","Aug 2022 to Jul 2023",["Led the mechanical design of a switchyard maintenance robot for Tata Power."],("tata-power-robot","See the robot"),"exp-abhiyantra")}
{role("Mechanical Design Engineer","Team RAW, Robocon student team","Oct 2020 to Sep 2022",["Concept design, calculations, simulation and prototyping of competition mechanisms."],anchor="exp-raw")}
</div></div></section>

<section id="skills"><div class="wrap split"><h2>Skills</h2><div>
<p class="note">Select an underlined link to see where I used a skill.</p>
{skills("Fuel cell modelling and data analysis",[("PEM fuel cell degradation","fuel-cell-prognostics"),("MATLAB","fuel-cell-prognostics"),("Simulink","fuel-cell-prognostics"),("Kalman and Particle Filters","fuel-cell-prognostics"),("Signal processing","fuel-cell-prognostics")])}
{skills("Mechanical design and CAD",[("SolidWorks","wireless-charging"),("AutoCAD","tata-power-robot"),("Prototyping","wig-aircraft"),("Manufacturing drawings",[("Shakti Textiles","#exp-shakti"),("KaviRise","#exp-kavirise"),("Astro Motors","#exp-astro"),("Abhiyantra","#exp-abhiyantra"),("Team RAW","#exp-raw")])])}
{skills("Engineering simulation",[("Ansys Workbench","ev-battery-cooling"),("Ansys Thermal","ev-battery-cooling"),("Ansys Maxwell","wireless-charging"),("Ansys Fluent","wig-aircraft")])}
{skills("Materials and manufacturing",[("Metallography","exp-wot"),("Laser scanning microscopy","exp-wot"),("ISO 25178 surface topography","exp-wot"),("Life Cycle Assessment","lca-material-flow"),("OpenLCA","lca-material-flow"),("Umberto","lca-material-flow")])}
{skills("Also: programming, electronics and AI",[("Convolutional neural networks",[("Student research assistant","#exp-wot"),("Fuel cell project","projects/fuel-cell-prognostics.html")]),("STM32","jacquard"),("Raspberry Pi","jacquard"),("CAN Bus","jacquard")])}
<figure class="renders"><img src="assets/img/cad-renders.jpg" width="797" height="197" alt="CAD renders of mechanical assemblies" loading="lazy"><figcaption>CAD renders of my mechanical assemblies</figcaption></figure>
<p class="facts"><strong>Certifications:</strong> Certified SolidWorks Professional (CSWP), CSWP Advanced Weldments</p>
<p class="facts"><strong>Languages:</strong> English (fluent), German (B1+), Hindi (native), Marathi (fluent)</p>
</div></div></section>

<section id="education" class="alt"><div class="wrap split"><h2>Education and publications</h2><div>
{role("M.Sc. Advanced Manufacturing","Technische Universität Chemnitz, Germany","Oct 2024 to May 2027 (expected)",["Digital manufacturing, sustainable production and life cycle engineering. Current grade 2.29 (German scale)."])}
{role("B.E. Mechanical Engineering","University of Mumbai, India","Aug 2019 to May 2023",["Grade 8.9 CGPA (1.5 on the German scale)."])}
{role("Smart Technologies for Monitoring Progress and Enhancing Athlete Training: A Comprehensive Review","Chemnitz University Press","Mar 2025",[])}
{role("Report on Patent Search: Shape Memory Polymer","Academic report","Jan 2025",[])}
</div></div></section>

<section id="about"><div class="wrap split"><h2>About me</h2><div class="prose">
<p>My background is mechanical engineering from Mumbai, followed by industrial design work on machinery, electric vehicle parts and electromechanical demonstrators.</p>
<p>In Chemnitz my main focus is PEM fuel cells: modelling how they degrade and forecasting their end of life. I also work on materials characterisation and sustainable manufacturing. Away from work I play guitar, walk long distances and cycle.</p>
</div></div></section>

<section id="contact" class="dark"><div class="wrap split"><h2>Contact</h2><div class="contact">
<div><p>Hiring for fuel cell, simulation or mechanical design work? Get in touch.</p>
<ul class="plain"><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="tel:+4915560712304">+49 155 60712304</a></li><li><a href="{LINKEDIN}" target="_blank" rel="noopener">linkedin.com/in/vineeth-puthran</a></li><li><a href="{CV}" download>Download CV (PDF)</a></li><li>Chemnitz, Germany</li></ul></div>
<form id="mailform" data-to="{EMAIL}">
<label>Your name<input name="name" autocomplete="name" required></label>
<label>Subject<input name="subject" required></label>
<label>Message<textarea name="message" rows="5" required></textarea></label>
<button class="btn main" type="submit">Write this email</button>
<p class="note">Opens your email app with the message filled in.</p>
</form></div></div></section>'''
    ld = json.dumps({"@context":"https://schema.org","@type":"Person","name":"Vineeth Gangadhar Puthran","jobTitle":"Mechanical Engineer","url":SITE,"sameAs":[LINKEDIN],"alumniOf":["Technische Universität Chemnitz","University of Mumbai"]}, ensure_ascii=False)
    return page("Vineeth Puthran | PEM Fuel Cells and Mechanical Design",
        "Mechanical engineer in Chemnitz focused on PEM fuel cell modelling, with CAD, Ansys and prototyping experience. Projects, CV and contact.",
        body, extra=f'<script type="application/ld+json">{ld}</script>\n')

def detail(i, p):
    prev, nxt = PROJECTS[i-1], PROJECTS[(i+1) % len(PROJECTS)]
    more = "".join(f'<img src="../assets/img/projects/{n}" alt="{e(p["short"])}" loading="lazy">' for n in photos(p["slug"])[1:])
    link = f'<p><a href="{p["link"][1]}" target="_blank" rel="noopener">{p["link"][0]}</a></p>' if "link" in p else ""
    meta = ", ".join(x for x in (p["where"], p["when"]) if x)
    c = CARD[p["slug"]]
    body = f'''<article class="project"><div class="wrap">
<p><a href="../index.html#projects">Back to all projects</a></p>
<h1>{e(p["title"])}</h1><p class="summary">{e(c["line"])}</p><p class="meta">{e(meta)}</p>
<div class="keyfacts">
<div><h2>My contribution</h2><p>{e(p["contribution"])}</p></div>
<div><h2>Tools and methods</h2><ul class="chips">{"".join(f"<li>{e(t)}</li>" for t in p["tools"])}</ul></div>
<div><h2>Outcome</h2><ul>{"".join(f"<li>{e(o)}</li>" for o in p["outcomes"])}</ul>{link}</div>
</div>
{main_figure(p, "../") if "main" in p else "" if "figures" in p else visual(p, "../")}
{photo_grid(p, "../")}
{video(p)}
{clip(p, "../")}
{figures(p, "../")}
<div class="split"><h2>The problem</h2><p>{e(p["problem"])}</p></div>
<div class="split"><h2>Method</h2>{flow(p)}</div>
<div class="gallery">{more}</div>
<nav class="pager" aria-label="Other projects"><a href="{prev["slug"]}.html">Previous: {e(prev["short"])}</a><a href="{nxt["slug"]}.html">Next: {e(nxt["short"])}</a></nav>
</div></article>'''
    return page(f'{p["short"]} | Vineeth Puthran', p["summary"], body, up="../", path=f'projects/{p["slug"]}.html')

(ROOT/"projects").mkdir(exist_ok=True)
(ROOT/"assets/img/projects").mkdir(parents=True, exist_ok=True)
(ROOT/"index.html").write_text(home(), encoding="utf-8")
for i, p in enumerate(PROJECTS):
    (ROOT/f'projects/{p["slug"]}.html').write_text(detail(i, p), encoding="utf-8")
urls = [""] + [f'projects/{p["slug"]}.html' for p in PROJECTS]
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
(ROOT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
print("built", len(urls), "pages")
