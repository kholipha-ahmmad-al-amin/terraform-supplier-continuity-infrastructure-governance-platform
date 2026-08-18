output "continuity_governance_record" {
  description = "Approved supplier continuity controls for compliance evidence."
  value       = terraform_data.supplier_continuity_governance.output
}
