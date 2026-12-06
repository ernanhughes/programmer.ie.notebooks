import Lean

/-- SHA-256 emits 32 bytes per block. The one-byte HKDF counter
    allows at most 255 blocks, including the zero-length case. -/
theorem hkdf_sha256_block_bound (len : Nat) :
    (len + 31) / 32 ≤ 255 ↔ len ≤ 8160 := by
  omega

#print axioms hkdf_sha256_block_bound
