# -*- coding: utf-8 -*-
{
    'name': 'Marketing Announcement',
    'version': '19.0.1.0.0',
    'category': 'Marketing',
    'summary': 'Manage a shared announcement and send it to selected contacts through WhatsApp',
    'description': """
Marketing Announcement
======================

Maintain a central marketing announcement, select contacts, and open
the Odoo WhatsApp composer with the selected recipients.

Features:
- Central announcement text
- Multiple recipient selection
- WhatsApp composer integration
- Whitespace normalization for template parameters
- Clear selected recipients
    """,
    'author': 'USA Software Technologies',
    'website': 'https://usa-software-technologies.odoo.com/',
    'support': 'usasoftwaretechnologies@gmail.com',
    'license': 'LGPL-3',
    'icon': '/contact_marketing/static/description/icon.png',
    'depends': ['contacts', 'whatsapp'],
    'data': [
        'data/marketing_partner_data.xml',
        'views/res_partner_views.xml',
    ],
    'images': [
        'images/main_screenshot.png',
        'static/description/1.png',
        'static/description/2.png',
        'static/description/3.png',
    ],
    'installable': True,
    'post_init_hook': 'post_init_hook',
    'application': False,
    'auto_install': False,
}
