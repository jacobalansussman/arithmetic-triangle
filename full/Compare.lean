module
import Lean
import FullReference
import FullSolution

open Lean

-- The otherwise identical reference has a distinct name so both types can be
-- read in one environment. The solution is compiled and replayed independently.
run_meta do
  let env ← getEnv
  let readType := fun (name modName : Name) => do
    let some info := env.find? name | throwError "Missing {name}"
    let some idx := env.getModuleIdxFor? name | throwError "Missing module for {name}"
    unless env.header.moduleNames[idx.toNat]! == modName do
      throwError "Unexpected declaring module for {name}"
    return (info.levelParams, info.type)
  let (us, a) ← readType `ArithmeticTriangle.reference `FullReference
  let (vs, b) ← readType `ArithmeticTriangle.full `FullSolution
  unless us == vs && Expr.eqv a b do
    throwError "Different theorem types"
  logInfo "ArithmeticTriangle.full has the same universe parameters and alpha-equivalent types."
