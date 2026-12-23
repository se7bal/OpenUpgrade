from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    openupgrade.update_module_names(
        env.cr,
        [("se7_rma_batch", "rma_batch")],
    )
    if openupgrade.column_exists(
        env.cr, "rma", "rma_batch_id"
    ) and not openupgrade.column_exists(env.cr, "rma", "batch_id"):
        openupgrade.rename_columns(
            env.cr,
            {"rma": [("rma_batch_id", "batch_id")]},
        )
