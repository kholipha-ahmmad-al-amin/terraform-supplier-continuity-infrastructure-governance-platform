locals {
  recovery_record = {
    supplier_id       = var.supplier_id
    approval_ticket   = var.approval_ticket
    primary_region    = var.primary_region
    recovery_region   = var.recovery_region
    rto_minutes       = var.rto_minutes
    desired_state     = "continuity-approved"
  }
}

resource "terraform_data" "supplier_continuity_governance" {
  input = local.recovery_record

  lifecycle {
    precondition {
      condition     = var.operator_role == "continuity-governor"
      error_message = "continuity-governor authority is required."
    }
    precondition {
      condition     = can(regex("^SUP-[A-Z0-9-]+$", var.supplier_id)) && can(regex("^BCP-[A-Z0-9-]+$", var.approval_ticket))
      error_message = "supplier ID and approval ticket must follow governance identifiers."
    }
    precondition {
      condition     = var.current_state == "risk-assessed"
      error_message = "only risk-assessed suppliers can receive a continuity policy."
    }
    precondition {
      condition     = var.primary_region != var.recovery_region && var.rto_minutes > 0 && var.rto_minutes <= 240
      error_message = "recovery region must differ and RTO must be between 1 and 240 minutes."
    }
  }
}
