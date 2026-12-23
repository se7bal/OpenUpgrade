from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    openupgrade.update_module_names(
        env.cr,
        [("se7_sale_order_invoicing_finished_task", "sale_order_invoicing_finished_task")],
    )
