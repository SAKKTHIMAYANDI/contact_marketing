# -*- coding: utf-8 -*-
import re

from odoo import Command, api, fields, models, _
from odoo.exceptions import UserError

MARKETING_PARTNER_XMLID = 'contact_marketing.partner_marketing_announcement'


class ResPartner(models.Model):
    _inherit = 'res.partner'

    # Technical field: contains the REAL value, editable only
    # via the dedicated form on the technical partner.
    announced_source = fields.Text(
        string="Announcement (source)",
        help="Source text of the marketing announcement, modified only here.",
    )

    # Field displayed/used on ALL contacts (read-only, computed, NOT stored).
    # This is the field used in the WhatsApp template ({{2}}).
    # It is not stored on purpose: it always reads the current source text,
    # so it can never be stale / empty for a recipient.
    announced = fields.Text(
        string="Announcement",
        help="Marketing announcement text (identical for all contacts), "
             "cleaned so that WhatsApp/Meta accepts it as a template parameter.",
        compute='_compute_announced',
    )

    # NEW: recipients selection, only relevant on the technical partner
    marketing_recipient_ids = fields.Many2many(
        'res.partner',
        'partner_marketing_announcement_recipient_rel',
        'source_partner_id',
        'recipient_partner_id',
        string="Recipients",
        help="Contacts to whom the marketing announcement will be sent via WhatsApp.",
    )

    def action_clear_recipients(self):
        self.marketing_recipient_ids = [Command.clear()]
        return {
            'type': 'ir.actions.client',
            'tag': 'reload',
        }

    @api.model
    def _marketing_clean_whatsapp_param(self, text):
        """Meta rejects template parameters (error #132018) that contain
        new-lines, tabs or more than 4 consecutive spaces.
        Collapse every whitespace run into a single space."""
        return re.sub(r'\s+', ' ', text or '').strip()

    @api.depends_context('uid')
    def _compute_announced(self):
        source = self.env.ref(MARKETING_PARTNER_XMLID, raise_if_not_found=False)
        raw = source.sudo().announced_source if source else ''
        value = self._marketing_clean_whatsapp_param(raw)
        for partner in self:
            partner.announced = value

    # NEW: bouton d'envoi WhatsApp en masse
    def action_send_marketing_whatsapp(self):
        self.ensure_one()
        if not self.marketing_recipient_ids:
            raise UserError(_("Please select at least one contact to send the announcement to."))

        recipient_ids = self.marketing_recipient_ids.ids
        
        template = self.env['whatsapp.template'].search([
            ('model', '=', 'res.partner'),
            ('name', 'ilike', 'Announcement'),
            ('status', '=', 'approved'),
        ], limit=1)

        return {
            'name': _('Send Marketing Announcement via WhatsApp'),
            'type': 'ir.actions.act_window',
            'res_model': 'whatsapp.composer',
            'view_mode': 'form',
            'views': [[False, 'form']],
            'target': 'new',
            'context': {
                'active_model': 'res.partner',
                'active_ids': recipient_ids,
                'active_id': recipient_ids[0],
                'default_wa_template_id': template.id if template else False,
            },
        }
