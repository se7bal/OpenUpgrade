""" Encode any known changes to the database here
to help the matching process
"""

# Renamed modules is a mapping from old module name to new module name
renamed_modules = {
    # odoo
    "l10n_es_pos_tbai": "l10n_es_edi_tbai_pos",
    "mrp_subonctracting_landed_costs": "mrp_subcontracting_landed_costs",
    "spreadsheet_dashboard_purchase": "spreadsheet_dashboard_purchase_oca",
    "spreadsheet_dashboard_purchase_stock": "spreadsheet_dashboard_purchase_stock_oca",
    "website_sale_picking": "website_sale_collect",
    "website_form_project": "website_project",
    # odoo/enterprise
    # OCA/account-invoicing
    "product_supplierinfo_for_customer_invoice": "product_customerinfo_invoice",
    # OCA/account-reconcile
    "account_reconciliation_widget_due_date": "account_reconcile_due_date",
    # OCA/commission
    "account_commission": "account_commission_oca",
    "commission": "commission_oca",
    "commission_formula": "commission_formula_oca",
    "hr_commission": "hr_commission_oca",
    "sale_commission_margin": "sale_commission_margin_oca",
    "sale_commission": "sale_commission_oca",
    "sale_commission_pricelist": "sale_commission_pricelist_oca",
    "sale_commission_product_criteria": "sale_commission_oca_product_criteria",
    "sale_commission_product_criteria_semaphore": "sale_commission_oca_product_criteria_semaphore",  # noqa: E501
    # OCA/edi
    "pdf_helper": "pdf_xml_attachment",
    # OCA/l10n-italy
    "account_vat_period_end_statement": "l10n_it_account_vat_period_end_settlement",
    "currency_rate_update_boi": "l10n_it_currency_rate_update_boi",
    "l10n_it_fatturapa_pec": "l10n_it_edi_pec",
    "l10n_it_sdi_channel": "l10n_it_edi_sdi",
    "l10n_it_vat_statement_communication": "l10n_it_vat_settlement_communication",
    # OCA/product-attribute
    "product_packaging_type_vendor": "product_packaging_level_vendor",
    "product_supplierinfo_for_customer": "product_customerinfo",
    "product_supplierinfo_import_by_barcode": "product_supplierinfo_import",
    "product_supplierinfo_import_by_barcode_margin": "product_supplierinfo_import_margin",  # noqa: E501
    "product_template_tags_code": "product_tags_code",
    "stock_packaging_calculator": "product_packaging_calculator",
    # OCA/project
    "project_stock": "project_task_stock",
    "project_stock_product_set": "project_task_stock_product_set",
    # OCA/sale-promotion
    "coupon_chatter": "loyalty_program_chatter",
    # OCA/sale-workflow
    "product_supplierinfo_for_customer_sale": "product_customerinfo_sale",
    "product_supplierinfo_for_customer_elaboration": "product_customerinfo_elaboration",
    "sale_product_set_sale_by_packaging": "product_set_sell_only_by_packaging",
    # OCA/stock-logistics-workflow
    "product_supplierinfo_for_customer_picking": "product_customerinfo_picking",
    "stock_picking_type_shipping_policy": "stock_picking_type_force_move_type",
    "stock_picking_batch_extended_account": "stock_picking_batch_account",
    "stock_picking_batch_extended_account_sale_type": "stock_picking_batch_account_sale_type",  # noqa: E501
    # OCA/web
    "web_widget_product_label_section_and_note": "web_widget_product_label_section_and_note_name_visibility",  # noqa: E501
    # OCA/...
    # SE7
    "se7_project_usability": "se7_sale_project_usability",
    # se7
    "se7_account_banking_sepa_direct_debit_fix_document": (
        "se7_account_banking_sepa_direct_debit_fix"
    ),
    "se7_account_move_report_draft_proforma": "se7_account_move_report_proforma",
    "se7_advanced_timesheet": "se7_hr_timesheet_systray",
    "se7_advanced_timesheet_helpdesk": "se7_hr_timesheet_systray_helpdesk",
    "se7_base_direct_print": "se7_direct_print",
    "se7_binary_preview_widget": "se7_web_widget_binary_add_preview",
    "se7_crm_computed_expected_revenue": "se7_crm_lead_computed_expected_revenue",
    "se7_duplicate_sale_lines": "se7_sale_order_line_duplicate",
    "se7_improved_signature_widget": "se7_web_widget_signature_extra_fields",
    "se7_login_with_rfid": "se7_auth_rfid",
    "se7_partner_alias_account": "se7_partner_search_alias_show_account",
    "se7_partner_alias_sale": "se7_partner_search_alias_show_sale",
    "se7_sale_picking_recreate": "se7_sale_stock_picking_recreate",
    "se7_split_sale_lines": "se7_sale_order_line_split",
    "se7_telegram_bot_base": "se7_telegram_bot",
    "se7_telegram_bot_glue_hr": "se7_telegram_bot_hr_attendance",
    "se7_telegram_login": "se7_telegram_bot_login",
    "se7_tree_prevent_order": "se7_list_prevent_order",
    "se7_whatsapp_integration": "se7_whatsapp_integration_base",
    # SE7 -> OCA 18.0
    "se7_geoengine_partner": "geoengine_partner",
    "se7_partner_alias": "partner_search_alias",
    "se7_partner_ref_unique": "partner_ref_unique",
    "se7_rma_batch": "rma_batch",
    "se7_sale_order_invoicing_finished_task": "sale_order_invoicing_finished_task",
    "se7_sale_report_hide_tax": "sale_order_report_hide_tax",
}

# Merged modules contain a mapping from old module names to other,
# preexisting module names
merged_modules = {
    # odoo
    "account_audit_trail": "account",
    "account_debit_note_sequence": "account_debit_note",
    "account_lock": "account",
    "account_payment_term": "account",
    "l10n_br_pix": "l10n_br",
    "l10n_de_audit_trail": "l10n_de",
    "l10n_dk_audit_trail": "l10n_dk",
    "l10n_dk_bookkeeping": "account",
    "l10n_es_edi_facturae_adm_centers": "l10n_es_edi_facturae",
    "l10n_es_edi_facturae_invoice_period": "l10n_es_edi_facturae",
    "l10n_es_edi_tbai_multi_refund": "l10n_es_edi_tbai",
    "l10n_fr_fec": "l10n_fr_account",
    "l10n_fr_invoice_addr": "l10n_fr_account",
    "l10n_ro_efactura": "l10n_ro_edi",
    "im_livechat_mail_bot": "mail_bot",
    "payment_ogone": "payment_worldline",
    "payment_sips": "payment_worldline",
    "pos_sale_product_configurator": "pos_sale",
    "sale_product_configurator": "sale",
    "stock_landed_costs_company": "stock_landed_costs",
    "website_sale_product_configurator": "website_sale",
    # odoo/enterprise
    # OCA/account-analytic
    "procurement_mto_analytic": "sale_purchase_stock",
    # OCA/account-invoicing
    "account_invoice_mass_sending": "account",
    "account_invoice_supplierinfo_update_discount": "account_invoice_supplierinfo_update",  # noqa: E501
    "account_invoice_view_payment": "account",
    # OCA/e-commerce
    "website_sale_product_attachment": "website_sale",
    "website_sale_product_attribute_filter_collapse": "website_sale",
    "website_sale_filter_product_brand": "website_sale_product_brand",
    # OCA/hr-attendance
    "hr_attendance_autoclose": "hr_attendance",
    # OCA/hr-expense
    "hr_expense_employee_analytic_default": "hr_expense",
    # OCA/knowledge
    "document_page_group": "document_page_access_group",
    # OCA/l10n-france
    "l10n_fr_pos_cert_update_draft_order_line": "l10n_fr_pos_cert",
    # OCA/l10n-spain
    "l10n_es_dua_igic": "l10n_es",
    "l10n_es_vat_book_igic": "l10n_es_vat_book",
    # OCA/sale-workflow
    "sale_order_qty_change_no_recompute": "sale",
    "sale_partner_shipping_invoice_domain": "sale_commercial_partner",
    "sale_product_configurator_widget_product_label": "sale",
    # OCA/server-brand
    "hr_expense_remove_mobile_link": "hr_expense",
    # OCA/stock-logistics-workflow
    "stock_move_line_auto_fill": "stock",
    # OCA/web
    "web_domain_field": "web",
    # OCA/...
    # SE7
    "se7_product_document": "product",
    "se7_product_price_policy_bom_glue_variable_quantity": "se7_product_price_policy_bom",  # noqa: E501
    "se7_stock_return_picking": "stock",
    # se7
    "se7_module_log": "se7_module_usability",
    "se7_module_to_upgrade": "se7_module_usability",
}

# only used here for upgrade_analysis
renamed_models = {
    # odoo
    "hr.applicant.skill": "hr.candidate.skill",
    "l10n_es_edi_facturae_adm_centers.ac_role_type": ""
    "l10n_es_edi_facturae.ac_role_type",
    "mail.notification.web.push": "mail.push",
    "mail.partner.device": "mail.push.device",
    "mail.shortcode": "mail.canned.response",
    "pos.combo": "product.combo",
    "pos.combo.line": "product.combo.item",
    # OCA/...
}

# only used here for upgrade_analysis
merged_models = {
    # odoo
    "google.calendar.credentials": "res.users.settings",
    "l10n_es_edi.certificate": "certificate.certificate",
    "l10n_es_edi_facturae.certificate": "certificate.certificate",
    "l10n_es_edi_verifactu.certificate": "certificate.certificate",
    "microsoft.calendar.credentials": "res.users.settings",
    "mrp.document": "product.document",
    # OCA/...

}
