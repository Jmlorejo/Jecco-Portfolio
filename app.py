from flask import Flask, abort, render_template, send_from_directory
import os

app = Flask(__name__, static_folder='static', static_url_path='/static')

PORTFOLIO_DATA = {
    'name': 'Jecco Reyes',
    'title': 'Technical Support Representative',
    'page_title': 'Jecco Reyes | Technical Support & Customer Experience',
    'email': 'jeccoreyes00@gmail.com',
    'phone': '09068516617',
    'location': 'Taytay, Rizal, Philippines',
    'hero_eyebrow': 'CUSTOMER SUPPORT · TECHNICAL SUPPORT · OPERATIONS',
    'hero_roles': [
        'Technical Support Representative',
        'Customer Experience Professional',
        'Thoughtful Problem Solver',
    ],
    'hero_description': (
        'I turn questions into clear next steps through patient technical support, '
        'practical problem-solving, and thoughtful follow-through.'
    ),
    'portfolio_work': [
        {
            'number': '01',
            'category': 'TECHNICAL SUPPORT',
            'period': '2025 — NOW',
            'role': 'Technical Support Representative',
            'company': 'Transcom',
            'title': 'Making technical problems easier to navigate.',
            'description': (
                'Listen to the issue, troubleshoot by phone, then guide customers '
                'through a clear solution—or connect complex cases to the right team.'
            ),
            'skills': ['Phone support', 'Troubleshooting', 'Clear documentation'],
            'visual': 'support',
        },
        {
            'number': '02',
            'category': 'CUSTOMER EXPERIENCE',
            'period': '2023 — 2025',
            'role': 'Customer Service Representative',
            'company': 'Foundever',
            'title': 'Keeping requests and conversations moving.',
            'description': (
                'Handle customer inquiries across phone and email, process requests, '
                'and coordinate driver schedules around customer needs.'
            ),
            'skills': ['Customer care', 'Request processing', 'Dispatch coordination'],
            'visual': 'service',
        },
        {
            'number': '03',
            'category': 'CONTENT SAFETY',
            'period': '2022 — 2023',
            'role': 'Content Moderator',
            'company': 'CallHounds Global',
            'title': 'Creating safer spaces through consistent review.',
            'description': (
                'Review content against guidelines, take action on policy violations, '
                'and maintain accurate moderation records as policies evolve.'
            ),
            'skills': ['Content review', 'Policy application', 'Record keeping'],
            'visual': 'moderation',
        },
        {
            'number': '04',
            'category': 'PRODUCTION & QUALITY',
            'period': '2021',
            'role': 'Production Helper',
            'company': 'Panasonic Manufacturing PH',
            'title': 'Paying attention to the details that matter.',
            'description': (
                'Follow production directions, work with manufacturing equipment, '
                'and inspect finished products for defects.'
            ),
            'skills': ['Quality inspection', 'Equipment operation', 'Attention to detail'],
            'visual': 'quality',
        },
    ],
    'about': {
        'summary': (
            'I’m Jecco, a customer-focused professional with experience in '
            'technical support, customer service, content moderation, and production.'
        ),
        'detail': (
            'My work has ranged from troubleshooting customer issues and explaining '
            'solutions over the phone, to keeping accurate records and applying '
            'moderation guidelines consistently. I bring a steady, detail-oriented '
            'approach to every interaction.'
        ),
        'principles': [
            {
                'number': '01',
                'title': 'Listen first',
                'description': 'Understand the issue before jumping to a solution.',
            },
            {
                'number': '02',
                'title': 'Make it clear',
                'description': 'Guide people through practical steps in plain language.',
            },
            {
                'number': '03',
                'title': 'Follow through',
                'description': 'Keep accurate notes and escalate when an issue needs more help.',
            },
        ],
    },
    'experience': [
        {
            'role': 'Technical Support Representative',
            'company': 'Transcom',
            'period': 'September 2025 – Present',
            'highlights': [
                'Respond to customer inquiries and provide technical support by phone.',
                'Troubleshoot reported issues, work toward timely resolutions, and escalate complex cases to the appropriate team.',
                'Guide clients through solutions step by step, helping them understand the process.',
                'Keep accurate records of customer interactions, concerns, and actions taken.',
            ],
        },
        {
            'role': 'Customer Service Representative',
            'company': 'Foundever',
            'period': 'November 2023 – April 2025',
            'highlights': [
                'Processed orders, forms, applications, and customer requests.',
                'Handled customer inquiries by phone and email, researching issues and providing solutions.',
                'Scheduled and dispatched drivers based on schedules, customer requests, and immediate needs.',
                'Managed a high volume of incoming calls while following communication procedures and policies.',
            ],
        },
        {
            'role': 'Content Moderator',
            'company': 'CallHounds Global',
            'period': 'March 2022 – July 2023',
            'highlights': [
                'Reviewed, removed, or edited content that violated moderation standards.',
                'Applied company guidelines consistently and took action on accounts that broke the terms of service.',
                'Documented review and moderation activity and kept up to date with policy changes.',
            ],
        },
        {
            'role': 'Production Helper',
            'company': 'Panasonic Manufacturing PH',
            'period': 'February 2021 – August 2021',
            'highlights': [
                'Operated manufacturing equipment and followed assigned production directions.',
                'Inspected finished products for defects to help meet quality standards.',
            ],
        },
    ],
    'skills': [
        {
            'category': 'Customer & technical support',
            'items': [
                'Customer service',
                'Technical support',
                'Phone and email inquiries',
                'Issue troubleshooting',
                'Escalation',
                'Order and request processing',
                'Scheduling and dispatch',
            ],
        },
        {
            'category': 'Content & operations',
            'items': [
                'Content moderation',
                'Policy and guideline compliance',
                'Interaction documentation',
                'Manufacturing equipment',
                'Product quality inspection',
            ],
        },
        {
            'category': 'Digital & professional strengths',
            'items': [
                'Microsoft Excel',
                'HTML',
                'VB.NET',
                'Problem-solving',
                'Attention to detail',
                'Handling pressure',
                'Time management',
                'Adaptability',
                'Continuous learning',
                'Work ethic',
            ],
        },
    ],
    'education': {
        'degree': 'Bachelor of Science in Information Technology',
        'school': 'ICCT College',
        'period': '2016 – 2020',
    },
}


@app.route('/')
def index():
    return render_template('index.html', data=PORTFOLIO_DATA)


@app.route('/section/<section>')
def get_section(section):
    sections = {'work', 'about', 'experience', 'skills', 'education'}
    if section not in sections:
        abort(404)
    return render_template(f'sections/{section}.html', data=PORTFOLIO_DATA)


@app.route('/resume')
def resume():
    return send_from_directory(app.static_folder, 'Jecco_Reyes_Resume.pdf')


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    app.run(debug=False, host='0.0.0.0', port=port)
