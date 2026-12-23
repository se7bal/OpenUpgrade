from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    legacy_col = openupgrade.get_legacy_name("hide_tax")
    if openupgrade.column_exists(
        env.cr, "sale_order", legacy_col
    ) and openupgrade.column_exists(
        env.cr, "sale_order", "show_tax_column_in_report"
    ):
        openupgrade.logged_query(
            env.cr,
            f"""
            UPDATE sale_order
            SET show_tax_column_in_report = NOT COALESCE("{legacy_col}", FALSE)
            WHERE "{legacy_col}" IS NOT NULL
            """,
        )
