# Marketing Announcement

Odoo 19.0 addon for maintaining a shared marketing announcement, selecting
recipient contacts, and opening the Odoo WhatsApp composer for those contacts.

## Requirements

- Odoo 19.0
- `base`
- `contacts`
- `whatsapp`
- WhatsApp configured in Odoo
- An approved WhatsApp template with a name containing `Announcement`

## Installation

1. Place `contact_marketing` in a custom addons directory.
2. Restart Odoo and update the Apps list.
3. Install **Marketing Announcement**.
4. Configure WhatsApp and the approved Announcement template.
5. Test in a staging database before production use.

## Usage

Open the Marketing menu, edit the central announcement, select recipients,
and click **Send via WhatsApp**. Review the message in the WhatsApp composer
before sending. Use **Clear All** to clear the selected recipients.

## Publisher

USA Software Technologies  
Support: usasoftwaretechnologies@gmail.com

## License

LGPL-3
