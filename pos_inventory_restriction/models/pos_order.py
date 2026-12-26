from odoo import models
class PosOrder(models.Model):
    _inherit = 'pos.order'


    def _create_order_picking(self):
        self.ensure_one()
        if self.config_id.inventory_restriction_level == 'deny_picking':
            return
        return super()._create_order_picking()

