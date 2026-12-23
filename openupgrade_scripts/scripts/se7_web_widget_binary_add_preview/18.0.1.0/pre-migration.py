from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    openupgrade.update_module_names(
        env.cr,
        [("se7_binary_preview_widget", "se7_web_widget_binary_add_preview")],
    )
