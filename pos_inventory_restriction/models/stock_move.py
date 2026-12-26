from odoo import models

class StockMove(models.Model):
    _inherit = 'stock.move'

    def _is_pos_svl_denied(self):
        self.ensure_one()
        if self.env.context.get('inventory_restriction_level') == 'deny_cost_layer':
            return True
        session = (self.picking_id.pos_session_id
                   or self.picking_id.pos_order_id.session_id
                   or self.group_id.pos_order_id.session_id)
        if not session:
            return False
        return session.config_id.inventory_restriction_level == 'deny_cost_layer'

    def _create_in_svl(self, forced_quantity=None):
        moves = self.filtered(lambda m: not m._is_pos_svl_denied())
        if not moves:
            return self.env['stock.valuation.layer']
        return super(StockMove, moves)._create_in_svl(forced_quantity=forced_quantity)

    def _create_out_svl(self, forced_quantity=None):
        moves = self.filtered(lambda m: not m._is_pos_svl_denied())
        if not moves:
            return self.env['stock.valuation.layer']
        return super(StockMove, moves)._create_out_svl(forced_quantity=forced_quantity)

