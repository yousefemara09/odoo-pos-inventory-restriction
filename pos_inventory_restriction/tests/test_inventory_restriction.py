from unittest.mock import patch
from odoo.tests import tagged
from  odoo.tests.common import TransactionCase

@tagged('post_install', '-at_install')
class TestPosInventoryRestriction(TransactionCase):

    def setUp(self):
        super().setUp()
        self.pos_config = self.env['pos.config'].create({
            'name': 'Test POS',
            'inventory_restriction_level': 'deny_picking',
        })

#########################
#########################

    def test_deny_picking_creation(self):
        session = self.env['pos.session'].create({
            'config_id': self.pos_config.id,
        })
        with patch('odoo.addons.point_of_sale.models.pos_session.PosSession._create_picking_at_end_of_session',autospec=True) as original_method:
            session._create_picking_at_end_of_session()
            original_method.assert_not_called()
#########################
    def test_default_session_calls_original(self):
        self.pos_config.inventory_restriction_level = False
        session = self.env['pos.session'].create({
            'config_id': self.pos_config.id,
        })
        with patch('odoo.addons.point_of_sale.models.pos_session.PosSession._create_picking_at_end_of_session',autospec=True) as original_method:
            session._create_picking_at_end_of_session()
            original_method.assert_called_once()
##################################################
    def test_deny_validate(self):
        picking_model = self.env['stock.picking'].with_context(inventory_restriction_level='deny_validate')
        with patch('odoo.addons.stock.models.stock_picking.Picking._action_done', autospec=True) as original_method:
            result = picking_model._action_done()
            original_method.assert_not_called()
            self.assertTrue(result)
##########################
    def test_default_validate_calls_original(self):
        picking_model = self.env['stock.picking']
        with patch('odoo.addons.stock.models.stock_picking.Picking._action_done', autospec=True) as original_method:
            picking_model._action_done()
            original_method.assert_called_once()
####################################################
    def _make_out_move(self):
        product = self.env['product.product'].create({
            'name': 'Test Product',
            'detailed_type': 'product',
            'standard_price': 10,
        })
        move = self.env['stock.move'].create({
            'name': 'Test Move',
            'product_id': product.id,
            'product_uom_qty': 1,
            'product_uom': product.uom_id.id,
            'location_id': self.env.ref('stock.stock_location_stock').id,
            'location_dest_id': self.env.ref('stock.stock_location_customers').id,
        })
        move._action_confirm()
        move.quantity = 1
        move.picked = True
        return move

    def test_deny_cost_layer(self):
        move = self._make_out_move()
        move.with_context(inventory_restriction_level='deny_cost_layer')._action_done()
        self.assertEqual(move.state, 'done')
        self.assertFalse(move.stock_valuation_layer_ids)

    def test_default_creates_cost_layer(self):
        move = self._make_out_move()
        move._action_done()
        self.assertTrue(move.stock_valuation_layer_ids)
############################################################################
