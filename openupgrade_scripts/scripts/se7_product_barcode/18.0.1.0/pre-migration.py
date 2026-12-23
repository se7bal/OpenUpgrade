from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    if openupgrade.column_exists(
        env.cr, "res_company", "internal_barcode_prefix"
    ) and not openupgrade.column_exists(
        env.cr, "res_company", "product_barcode_prefix"
    ):
        openupgrade.rename_columns(
            env.cr,
            {"res_company": [("internal_barcode_prefix", "product_barcode_prefix")]},
        )
