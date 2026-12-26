from odoo import fields, models
class ResConfigSettings(models.TransientModel):
    _inherit  = 'res.config.settings'

    pos_inventory_restriction_level = fields.Selection(related='pos_config_id.inventory_restriction_level', readonly=False)