app_name = "banking_integration"
app_title = "Banking Integration"
app_publisher = "Nathan Wagacha"
app_description = "Manages banking integrations"
app_email = "nathan@upande.com"
app_license = "mit"

doctype_js = {
    "Payment Entry": "public/js/payment_entry.js",
    "Bank Account": "public/js/bank_account.js",
    "Account Statement": "public/js/account_statement_list.js",
    "User": "public/js/user.js",
}

doctype_list_js = {
    "Bank Transaction": "public/js/bank_transaction_list.js",
    "Bank Transfer": "public/js/bank_transfer_list.js",
}

extend_doctype_class = {
    "Payment Entry": "banking_integration.overrides.payment_entry.PaymentEntryMixin",
}

# Auto Reconcile also matches Payment Entries by Bank Reference (the bank's FT), not only Reference No.
get_matching_queries = ["banking_integration.services.reconciliation_matching.get_matching_queries"]

doc_events = {
    "Payment Entry": {
        "on_submit": (
            "banking_integration.services.payment_entry"
            ".create_bank_transfer_from_payment_entry"
        ),
        "on_cancel": (
            "banking_integration.services.payment_entry"
            ".on_payment_entry_cancel"
        ),
    }
}
override_doctype_dashboards = {
    "Payment Entry": ["banking_integration.overrides.payment_entry_dashboard.get_data"]
}

fixtures = [
    {
        "dt": "Custom Field",
        "filters": [
            ["dt", "in", ["Payment Entry", "Bank Account"]]
        ],
    },
    {"dt": "Role", "filters": [["name", "in", ["Bank Transfer Approver", "Banking Integration User"]]]},
    {"dt": "Custom HTML Block", "filters": [["name", "=", "Banking Integration Navigation"]]},
]

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "banking_integration",
# 		"logo": "/assets/banking_integration/logo.png",
# 		"title": "Banking Integration",
# 		"route": "/banking_integration",
# 		"has_permission": "banking_integration.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/banking_integration/css/banking_integration.css"
# app_include_js = "/assets/banking_integration/js/banking_integration.js"

# include js, css files in header of web template
# web_include_css = "/assets/banking_integration/css/banking_integration.css"
# web_include_js = "/assets/banking_integration/js/banking_integration.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "banking_integration/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "banking_integration/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "banking_integration.utils.jinja_methods",
# 	"filters": "banking_integration.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "banking_integration.install.before_install"
# after_install = "banking_integration.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "banking_integration.uninstall.before_uninstall"
# after_uninstall = "banking_integration.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "banking_integration.utils.before_app_install"
# after_app_install = "banking_integration.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "banking_integration.utils.before_app_uninstall"
# after_app_uninstall = "banking_integration.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "banking_integration.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "banking_integration.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"banking_integration.tasks.all"
# 	],
# 	"daily": [
# 		"banking_integration.tasks.daily"
# 	],
# 	"hourly": [
# 		"banking_integration.tasks.hourly"
# 	],
# 	"weekly": [
# 		"banking_integration.tasks.weekly"
# 	],
# 	"monthly": [
# 		"banking_integration.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "banking_integration.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "banking_integration.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "banking_integration.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "banking_integration.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["banking_integration.utils.before_request"]
# after_request = ["banking_integration.utils.after_request"]

# Job Events
# ----------
# before_job = ["banking_integration.utils.before_job"]
# after_job = ["banking_integration.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"banking_integration.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
export_python_type_annotations = True

# Require all whitelisted methods to have type annotations
require_type_annotated_api_methods = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

