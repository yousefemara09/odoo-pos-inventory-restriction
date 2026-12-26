from odoo import models

class PosOrderLine(models.Model):
    _inherit = 'pos.order.line'

    def _launch_stock_rule_from_pos_order_lines(self):
        lines = self.filtered(lambda line: line.order_id.session_id.config_id.inventory_restriction_level != 'deny_picking')
        return super(PosOrderLine, lines)._launch_stock_rule_from_pos_order_lines()