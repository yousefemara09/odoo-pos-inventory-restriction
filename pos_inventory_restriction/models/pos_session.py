from odoo import models
class PosSession(models.Model):
    _inherit = 'pos.session'

    def _create_picking_at_end_of_session(self):
        self.ensure_one()
        if self.config_id.inventory_restriction_level == 'deny_picking':
            return
        return super()._create_picking_at_end_of_session()
            