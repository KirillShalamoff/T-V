"""funny_ir — HW4: IR (трёхадресный код), CFG, оптимизации, раскраска временных."""
from .cfg import cfg_dot, liveness, preds, reachable
from .gen import generate
from .interp import RunError, run
from .ir import Block, Func, Instr, Program
from .opt import PASSES, optimize
from .regalloc import allocate, check_coloring, conflict_dot, conflict_text

from funny_sema import analyze


def compile_source(text, infer_locals=True):
    """Текст -> (ir.Program | None, [ошибки как строки])."""
    prog, syn, sem = analyze(text, infer_locals)
    errs = [f"{d.line}:{d.col}: {d.message}" for d in list(syn) + list(sem)]
    if errs:
        return None, errs
    return generate(prog), []
