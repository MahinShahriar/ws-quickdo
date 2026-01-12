# Copyright (c) 2024, Karan Mistry and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.desk.form.assign_to import add


class QuickDo(Document):

	def after_insert(self):
		"""
		args = {
	        "assign_to": [],
	        "doctype": ,
	        "name": ,
	        "description": ,
	        "assignment_rule":
	}
		Automatically assign the QuickDo to the selected user when created.
		Uses Frappe's built-in assignment API to ensure the task is shared and
		appears for the assigned user, matching the behavior from Desk.
		"""
		print(f"\n\n=== QUICKDO AFTER_INSERT CALLED ===")
		print(f"QuickDo Name: {self.name}")
		print(f"assigned_user value: '{self.assigned_user}'")
		print(f"allocated_to value: '{self.allocated_to}'")
		print(f"Team: '{self.team}'")
		print("===================================\n\n")
		try:
			# Check if assigned_user is set (this is the field frontend sends to)
			if self.assigned_user:
				print(f"[ASSIGN] Starting assignment for {self.name} to {self.assigned_user}")
				result = add(
					{
						"doctype": self.doctype,
						"name": self.name,
						"assign_to": [self.assigned_user],
						"description": self.description or "",
					},
					ignore_permissions=True,
				)

				# Ensure the assigned user has write permission on the QuickDo
				frappe.share.set_permission(
					doctype=self.doctype,
					name=self.name,
					user=self.assigned_user,
					permission_to="write",
					value=1,
					everyone=0
				)
				print(f"[ASSIGN] Assignment result: {result}")

				
			else:
				print(f"[ASSIGN] No allocated_to set, skipping assignment")

		except Exception as e:
			print(f"[ASSIGN ERROR] Exception: {str(e)}")
	
	
		
