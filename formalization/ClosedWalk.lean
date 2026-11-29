import Lean

namespace ClosedWalk

abbrev Step := Bool × Int

/-- True denotes an a-edge. -/
def aCount : List Step → Int
  | [] => 0
  | (label, _) :: rest => (if label then 1 else 0) + aCount rest

def weight : List Step → Int
  | [] => 0
  | (_, value) :: rest => value + weight rest

def hasB (walk : List Step) : Prop := ∃ value, (false, value) ∈ walk

theorem aCount_append (left right : List Step) :
    aCount (left ++ right) = aCount left + aCount right := by
  induction left with
  | nil => simp [aCount]
  | cons step rest ih =>
    obtain ⟨label, value⟩ := step
    simp [aCount, ih, Int.add_assoc]

theorem weight_append (left right : List Step) :
    weight (left ++ right) = weight left + weight right := by
  induction left with
  | nil => simp [weight]
  | cons step rest ih =>
    obtain ⟨label, value⟩ := step
    simp [weight, ih, Int.add_assoc]

/-- The mixed-return cancellation step for integer-weighted closed walks. -/
theorem recover_pure_walk
    (closed : List Step → Prop)
    (append_closed : ∀ {D T}, closed D → closed T → closed (D ++ T))
    (mixed_rule : ∀ {D}, closed D → hasB D → weight D = aCount D)
    {D T : List Step} (d_closed : closed D) (t_closed : closed T)
    (t_mixed : hasB T) :
    weight D = aCount D := by
  have dt_mixed : hasB (D ++ T) := by
    obtain ⟨value, edge_in_t⟩ := t_mixed
    exact ⟨value, List.mem_append_right _ edge_in_t⟩
  have ht := mixed_rule t_closed t_mixed
  have hdt := mixed_rule (append_closed d_closed t_closed) dt_mixed
  rw [weight_append, aCount_append, ht] at hdt
  omega

/-- Deleting any zero-adjustment closed segment leaves the path adjustment unchanged. -/
theorem erase_balanced_segment (before middle suffix : List Step)
    (balanced : weight middle = aCount middle) :
    weight (before ++ middle ++ suffix) - aCount (before ++ middle ++ suffix) =
      weight (before ++ suffix) - aCount (before ++ suffix) := by
  simp only [weight_append, aCount_append, balanced]
  omega

end ClosedWalk

#print axioms ClosedWalk.recover_pure_walk
#print axioms ClosedWalk.erase_balanced_segment
