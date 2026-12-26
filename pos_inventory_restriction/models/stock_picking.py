from odoo import models, api

class StockPicking(models.Model):
    _inherit = 'stock.picking'

    @api.model
    def _create_picking_from_pos_order_lines(self, location_dest_id, lines, picking_type, partner=False):
        config = lines.order_id.config_id[:1]
        picking_model = self.with_context(inventory_restriction_level=config.inventory_restriction_level)
        return super(StockPicking, picking_model)._create_picking_from_pos_order_lines(location_dest_id, lines, picking_type, partner=partner)

    def _action_done(self):
        if self.env.context.get('inventory_restriction_level') == 'deny_validate':
            self.move_ids.picked = False
            self.do_unreserve()
            return True
        return super()._action_done()