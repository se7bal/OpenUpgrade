from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    openupgrade.update_module_names(
        env.cr,
        [("se7_sale_report_hide_tax", "sale_order_report_hide_tax")],
    )
    if openupgrade.column_exists(env.cr, "sale_order", "hide_tax"):
        openupgrade.rename_columns(
            env.cr,
            {"sale_order": [("hide_tax", openupgrade.get_legacy_name("hide_tax"))]},
        )
