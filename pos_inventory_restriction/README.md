# POS Inventory Restriction (Odoo 17)

Adds an **Inventory Restriction Level** to each Point of Sale, under *Settings → Point of Sale → Inventory*.

| Level | Picking created | Picking validated | Valuation layers |
|---|---|---|---|
| Not set (standard Odoo) | Yes | Standard behaviour | Yes |
| Deny Picking Creation | No | No | No |
| Deny Validate Picking | Yes | No (not automatically) | No |
| Deny Create Cost Layers | Yes | Standard behaviour | No |

Under *Deny Validate Picking*, validating the picking manually later creates valuation layers as in standard Odoo.

## Technical approach

Odoo creates POS stock operations through two flows:

- **Regular sale:** `_create_picking_from_pos_order_lines` (on order payment or at session closing).
- **Ship Later:** `_launch_stock_rule_from_pos_order_lines` (procurement rules; validated manually later).

The restriction is enforced on both. Every override uses `super()` for the unrestricted case.

| Model | Method | Why |
|---|---|---|
| `pos.session` | `_create_picking_at_end_of_session` | Stops early at session closing when picking creation is denied. |
| `pos.order` | `_create_order_picking` | Stops early for real-time and Ship Later orders when picking creation is denied. |
| `stock.picking` | `_create_picking_from_pos_order_lines` | Passes the restriction level down in the context. |
| `pos.order.line` | `_launch_stock_rule_from_pos_order_lines` | Ship Later does not use the method above, so restricted lines are filtered out here. |
| `stock.picking` | `_action_done` | Skips automatic validation and unreserves, so the move stays `confirmed`. |
| `stock.move` | `_create_in_svl`, `_create_out_svl` | The only change is which moves get a valuation layer; the stock movement itself is untouched. |

### Why both the context and the procurement group

For regular sales, the level travels in the context during validation. A Ship Later picking is validated later by a warehouse user, when that context no longer exists. The move is then traced through `group_id.pos_order_id.session_id.config_id`.

## Testing

Run on a clean database:

```bash
./odoo-bin -c odoo.conf -d pos_test -i pos_inventory_restriction \
    --test-enable --test-tags /pos_inventory_restriction --stop-after-init
```

The 6 unit tests check the overrides for the three levels and the default behaviour. They do not create a POS order, and they do not cover Ship Later.

## Known limitations

- Ship Later moves read the POS setting **at validation time**. Changing the level before validating applies the new value.
- *Deny Validate Picking* unreserves the picking, so lot/serial selections made in the POS are expected to be lost. Not tested.
- Not tested: Ship Later, returns, accounting entries for invoiced orders, and average-cost (AVCO) price updates.

## AI assistance

AI (Claude) was used during development. The prompts and the verification steps are listed in a separate disclosure document.
