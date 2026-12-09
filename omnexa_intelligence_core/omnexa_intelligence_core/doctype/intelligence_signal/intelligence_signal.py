from __future__ import annotations

from frappe.model.document import Document
from omnexa_accounting.utils.enterprise_codes import ensure_invoice_name


class IntelligenceSignal(Document):

	def autoname(self):
		ensure_invoice_name(self, prefix="ISIG-", digits=5)
	pass

