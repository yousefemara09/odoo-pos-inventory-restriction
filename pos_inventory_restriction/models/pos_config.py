from odoo import fields, models
class PosConfig(models.Model):
    _inherit = 'pos.config'

    inventory_restriction_level = fields.Selection([
        ('deny_picking', 'Deny Picking Creation'),
        ('deny_validate', 'Deny Validate Picking'),
        ('deny_cost_layer', 'Deny Create Cost Layers'),
    ], string='Inventory Restriction Level')



