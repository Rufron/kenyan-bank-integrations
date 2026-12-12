import re

import frappe
from frappe.query_builder.custom import ConstantColumn
from frappe.utils import cint

# Banks truncate and line-wrap the narration we send, so compare only this many leading characters.
DESCRIPTION_MATCH_CHARS = 20


def get_matching_queries(
	bank_account,
	company,
	transaction,
	document_types,
	exact_match,
	account_from_to,
	from_date,
	to_date,
	filter_by_reference_date,
	from_reference_date,
	to_reference_date,
	common_filters,
):
	"""`get_matching_queries` hook: extra Payment Entry matches for Auto Reconcile.

	1. Bank Reference: the bank's FT lives in custom_bank_reference, while ERPNext matches only Reference No.
	2. Description fallback, when no entry matches the FT: exactly one entry with the same amount and no
	   Bank Reference, whose Reference No or Bank Transfer description (the PaymentDetails we sent)
	   appears in the bank line's description.
	shortcut: auto reconcile only. The manual match list already shows these entries (ranked by amount
	and party), and adding them there would list them twice; rank them higher if users ask.
	"""
	if (
		not frappe.flags.auto_reconcile_vouchers
		or "payment_entry" not in (document_types or [])
		or not transaction.reference_number
	):
		return []

	pe = frappe.qb.DocType("Payment Entry")
	amount_field = pe.received_amount_after_tax if account_from_to == "paid_to" else pe.paid_amount_after_tax
	amount_equality = amount_field == transaction.unallocated_amount
	party_condition = (
		(pe.party_type == transaction.party_type) & (pe.party == transaction.party) & pe.party.isnotnull()
	)
	filter_by_date = pe.posting_date.between(from_date, to_date)
	if cint(filter_by_reference_date):
		filter_by_date = pe.reference_date.between(from_reference_date, to_reference_date)
	to_from = "to" if account_from_to == "paid_to" else "from"

	base = (
		frappe.qb.from_(pe)
		.select(
			(
				2
				+ frappe.qb.terms.Case().when(amount_equality, 1).else_(0)
				+ frappe.qb.terms.Case().when(party_condition, 1).else_(0)
			).as_("rank"),
			ConstantColumn("Payment Entry").as_("doctype"),
			pe.name,
			amount_field.as_("paid_amount"),
			pe.reference_no,
			pe.reference_date,
			pe.party,
			pe.party_type,
			pe.posting_date,
			getattr(pe, f"paid_{to_from}_account_currency").as_("currency"),
		)
		.where(pe.docstatus == 1)
		.where(pe.payment_type.isin(["Receive" if transaction.deposit > 0.0 else "Pay", "Internal Transfer"]))
		.where(pe.clearance_date.isnull())
		.where(getattr(pe, account_from_to) == common_filters.bank_account)
		.where(amount_equality if exact_match else amount_field > 0.0)
		.where(filter_by_date)
	)

	reference = transaction.reference_number
	if base.where((pe.reference_no == reference) | (pe.custom_bank_reference == reference)).run():
		# ERPNext's own query already returns entries whose Reference No matches; don't add them twice.
		return [
			base.where(pe.custom_bank_reference == reference).where(
				pe.reference_no.isnull() | (pe.reference_no != reference)
			)
		]

	# An entry that already has a different Bank Reference belongs to another bank line.
	no_bank_reference = pe.custom_bank_reference.isnull() | (pe.custom_bank_reference == "")
	match = _match_by_description(base.where(amount_equality).where(no_bank_reference), transaction)
	return [base.where(pe.name == match)] if match else []


def _match_by_description(candidates_query, transaction):
	"""The one candidate whose Reference No or Bank Transfer description is in the bank line's text, else None."""
	statement_text = _normalise(transaction.description)
	candidates = candidates_query.run(as_dict=True)
	if not statement_text or not candidates:
		return None

	texts = {c.name: [c.reference_no] for c in candidates}
	for t in frappe.get_all(
		"Bank Transfer",
		filters={"payment_entry": ["in", list(texts)]},
		fields=["payment_entry", "description"],
	):
		texts[t.payment_entry].append(t.description)

	matches = [
		name
		for name, values in texts.items()
		if any(_text_in(value, statement_text) for value in values)
	]
	# Two entries with the same amount and text: ambiguous, leave it for manual matching.
	return matches[0] if len(matches) == 1 else None


def _text_in(value, statement_text):
	key = _normalise(value)[:DESCRIPTION_MATCH_CHARS]
	return len(key) >= 4 and key in statement_text


def _normalise(text):
	# Statements add line breaks and drop punctuation inside the narration; compare letters and digits only.
	return re.sub(r"[^a-z0-9]", "", (text or "").lower())
