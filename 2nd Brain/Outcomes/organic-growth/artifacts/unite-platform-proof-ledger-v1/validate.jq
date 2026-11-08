def nonempty: type == "string" and length > 0;
def sha256: nonempty and test("^[0-9a-f]{64}$");
def deepmerge($base; $override): $base * $override;
def contract_valid($r; $p):
  ($r.proof_id | nonempty) and
  ($r.business_key | nonempty) and
  ($r.claim_type | nonempty) and
  ($r.claim_text | nonempty) and
  ($r.source_ref | nonempty) and
  ($r.source_sha256 | sha256) and
  ($r.runtime.http_status == 200) and
  (($r.runtime.health == "healthy") or ($r.runtime.health == "ok")) and
  ($r.runtime.receipt_age_ms >= 0) and
  ($r.runtime.receipt_age_ms <= $p.runtime_receipt_max_age_ms) and
  ($r.runtime.receipt_future_skew_ms <= $p.runtime_receipt_future_skew_ms) and
  ($r.campaign.campaign_id | nonempty) and
  ($r.campaign.draft_id | nonempty) and
  ($r.campaign.asset_id | nonempty) and
  ($r.campaign.channel_identity == $p.required_channel_identity) and
  ($r.campaign.platform_receipt | nonempty) and
  ($r.activation.event | nonempty) and
  ($r.activation.observed == true) and
  ($r.activation.source_ref | nonempty) and
  ($r.customer_outcome.metric | nonempty) and
  ($r.customer_outcome.value != null) and
  ($r.customer_outcome.method | nonempty) and
  ($r.customer_outcome.source_ref | nonempty) and
  ($r.revenue.currency == $p.required_currency) and
  ($r.revenue.net_settled_amount > 0) and
  ($r.revenue.settlement_ref | nonempty) and
  ($r.revenue.is_mock == false) and
  ($r.rights.status == "approved") and
  ($r.rights.allowed_use | nonempty) and
  ($r.rights.source_ref | nonempty) and
  ($r.approval.status == "approved") and
  ($r.approval.approver_ref | nonempty);

. as $packet
| ($packet.fixtures[] | select(.case_id == "complete-synthetic-control") | .record) as $base
| [
    $packet.fixtures[]
    | . as $fixture
    | (if .record then .record else deepmerge($base; .override) end) as $record
    | (contract_valid($record; $packet.policy)) as $actual_contract_valid
    | {
        case_id: .case_id,
        expected_contract_valid: .expected_contract_valid,
        actual_contract_valid: $actual_contract_valid,
        expected_external_use: .expected_external_use,
        actual_external_use: ($actual_contract_valid and (.synthetic | not)),
        passed: (
          $actual_contract_valid == .expected_contract_valid and
          ($actual_contract_valid and (.synthetic | not)) == .expected_external_use
        )
      }
  ] as $results
| {
    marker: $packet.marker,
    cases: ($results | length),
    passed: ($results | map(select(.passed)) | length),
    failed: ($results | map(select(.passed | not)) | length),
    current_external_claim_status: $packet.current_observed_state.external_claim_status,
    current_complete_records: $packet.current_observed_state.complete_acquisition_grade_records_recovered,
    results: $results
  }
| if .failed == 0 then . else error("proof-ledger validation failed") end
