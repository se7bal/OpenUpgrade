from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    openupgrade.update_module_names(
        env.cr,
        [("se7_sale_picking_recreate", "se7_sale_stock_picking_recreate")],
    )
