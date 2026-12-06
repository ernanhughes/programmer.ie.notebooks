import Lean

/-- Deliberately false. Length 8161 needs 256 blocks. -/
theorem incorrect_hkdf_bound :
    (8161 + 31 : Nat) / 32 ≤ 255 := by
  decide
