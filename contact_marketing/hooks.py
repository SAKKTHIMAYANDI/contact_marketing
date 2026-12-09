# -*- coding: utf-8 -*-
from odoo import api, SUPERUSER_ID


def post_init_hook(env):
    """Force la mise à jour du nom du partner technique,
    car le record est en noupdate et n'est donc pas
    rafraîchi automatiquement lors d'un -u du module."""
    partner = env.ref('contact_marketing.partner_marketing_announcement', raise_if_not_found=False)
    if partner and partner.name != 'Announcement':
        partner.write({'name': 'Announcement'})