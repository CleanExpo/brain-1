-- Synthex quarantine RESTORE manifest — 2026-07-13
-- Reverses the Phase-2 quarantine (soft-delete of 16 test users + cancel of 8 fake subscriptions).
-- Project: znyjoyjsvjotlzjppzal (Synthex). Run via Supabase to fully undo.
-- Real subscriptions (contact@unite-group.in / admin@synthex.com / phill.mcgurk@gmail.com) were NOT touched.

-- Undo user quarantine (un-soft-delete the 16 test accounts):
UPDATE users SET deleted_at = NULL WHERE id IN (
  '90f9e4a8-0ad3-4e27-bbec-cd0fdfc96636', -- demo@synthex.com
  '3343a983-2362-49a5-a49b-3c2d8a5a1519',
  '6bf92d4d-74e0-4ff5-8a2e-0204f93d4862',
  '6248fc96-1dd9-46be-9124-ce354d82a503',
  'fda5618e-3e4b-4e00-9dd7-9ca24a367d3c',
  '2ba6c0bc-db20-4d21-8130-d448960cd6d0',
  'd8139859-a64c-4241-9c24-c8b54475b1c3',
  'fe8ce914-b680-4da7-af99-3dee7e53a03e',
  'd369cc82-0417-4269-8393-8261ed6fea00',
  'f4911e22-c635-47ca-9263-70b91295a890',
  'ba2854b7-1518-4aef-8017-9998a4f7192f',
  'df93cdf5-24f8-40bf-9672-804e73c2bc5d',
  '9d29bee4-f38d-4c1e-ac93-f5f8ce1f4307',
  '609eab9f-c94e-45cc-9e70-392400d9e8b2',
  '5d9cdc53-3415-42b2-8a93-854eaf24af66', -- phill.mcgurk+test1@gmail.com
  '7271732c-6a18-49d7-b2f2-dde69f8228f2'  -- bugbountytest478@gmail.com
);

-- Undo subscription quarantine (reactivate the 8 fake subs):
UPDATE subscriptions SET status = 'active', cancelled_at = NULL WHERE id IN (
  'cmr3jz7ny000004ji29k7gt3u', -- orphaned (no owner)
  'cmpvutgbs000104jumymtwuqb', -- orphaned
  'cmpvuujug000004jin2ln76u4', -- orphaned
  'cmpvuw1dh000004iea8gedf68', -- orphaned
  'cmpw1wk4v000104jpb4pm7n5o', -- orphaned
  'cmlt948au0001jp04ztfypakb', -- demo@synthex.com
  'cmm7os9bh0002kv04gcjtb61z', -- phill.mcgurk+test1@gmail.com
  'cmmbyntq90000ky04czanqfg6'  -- bugbountytest478@gmail.com
);
