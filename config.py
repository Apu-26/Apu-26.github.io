import os
NAME = 'Apeksha Shetty'
EMAIL = os.getenv('CONTACT_EMAIL') or 'apekshashetty0010@gmail.com'
LINKEDIN = os.getenv('LINKEDIN_URL') or 'https://www.linkedin.com/in/apeksha-shetty-b7a4a128b'
GITHUB = os.getenv('GITHUB_URL') or 'https://github.com/Apu-26'
RESUME = 'documents/Apeksha_Shetty_Resume.pdf'
PROFILE = 'images/profile.png'
SKILLS = [
 ('Data analysis','fa-chart-simple',['Data Cleaning','Data Validation','Data Analysis','Reporting']),
 ('Tools','fa-table',['MS Excel','Formulas','Pivot Tables','Charts','MySQL']),
 ('Programming languages','fa-code',['Python','SQL','HTML','CSS','JavaScript']),
 ('Web development','fa-globe',['Responsive Web Design','Basic UI/UX'])]

def project(title, description, tech, features, image, categories, problem, solution, status=''):
 return dict(title=title, description=description, tech=tech.split('|'), features=features.split('|'), image='images/projects/'+image, categories=categories, problem=problem, solution=solution, status=status, github='', demo='', gallery=[])
PROJECTS = [
 project('Zaika Table','An AI-powered restaurant ordering platform that lets customers scan a table QR code, browse the menu and order through an intelligent chatbot.','Python|Flask|MySQL|Gemini API|HTML|CSS|JavaScript','QR-based table identification|AI-powered chatbot|Multilingual conversation|Food recommendations|Ingredient and allergy information|Chatbot-based ordering|Live kitchen order management|Order status tracking|Admin dashboard|Sales reports','zaika-table.svg',['python','sql','ai','web'],'Restaurant ordering and communication involve multiple steps.','Bring table identification, menu discovery and ordering together in a chatbot-led experience.'),
 project('Udaydaan','A database supporting donation, campaign and volunteer records for an NGO platform.','MySQL','Normalized relational database|User authentication and input validation|Campaign tracking|Automated reporting','udaydaan.svg',['sql','web'],'Donation, campaign and volunteer records need organized storage and reporting.','Use related database tables, validation and automated summaries to support the NGO platform.'),
 project('CraftConnect','An e-commerce marketplace for discovering and selling handmade products.','Python|Flask|MySQL|HTML|CSS|JavaScript','Customer registration and login|Product categories|Customer dashboard|Product browsing|Handmade product listings','craftconnect.svg',['python','sql','web'],'Handmade products need a dedicated place for discovery.','Make browsing and listing handmade products easier through a marketplace.'),
 project('Weather Website with API Integration','Automated real-time weather data collection and cleaning using a live weather API.','Python|Weather API','Real-time API integration|Data collection|Data cleaning','weather.png',['python','web'],'Weather data needs to be collected and prepared consistently.','Integrate and parse live weather API data using Python.'),
 project('Coffee/Tea Website with Customer Support Chatbot','A customer-facing website with a chatbot to handle order inquiries.','Web Development|Chatbot','Customer-facing website|Order inquiry support|Chatbot responses','coffee.png',['ai','web'],'Customers need help with common order inquiries.','Provide an integrated support chatbot for common questions.'),
 project('Music Player Web Application','A responsive web music player with playback and track navigation controls.','HTML|CSS|JavaScript','Play and pause|Seek|Track navigation|Responsive layout','music.png',['web'],'Listeners need simple controls to navigate audio.','Build a responsive browser-based player with playback controls.'),
]

CERTIFICATES = [
 dict(title='Office Automation – Professional Level',issuer='',detail='',file='documents/certificates/office-automation.pdf'),
 dict(title='Python Programming',issuer='Raj Computer',detail='',file='documents/certificates/python-programming.pdf'),
 dict(title='Cloud Computing',issuer='NPTEL',detail='',file='documents/certificates/cloud-computing.pdf'),
 dict(title='R Training Program',issuer='EduPyramids, SINE, IIT Bombay',detail='Score: 92.50%',file='documents/certificates/r-training.pdf')]
