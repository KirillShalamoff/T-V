"""Jasmin backend for the typed HW4 three-address IR."""
from __future__ import annotations

import re
import subprocess
from collections import defaultdict
from pathlib import Path

from ir_pipeline.ir import FunctionIR, Instruction, ModuleIR, Operand


class CodegenError(ValueError):
    """Raised when an IR operation or type has no JVM representation."""


def _descriptor(type_name: str) -> str:
    if type_name == "int":
        return "I"
    if type_name == "bool":
        return "Z"
    if type_name == "string":
        return "Ljava/lang/String;"
    if type_name == "array<int>":
        return "LImmutableIntArray;"
    raise CodegenError(f"unsupported JVM type {type_name!r}")


def _method_descriptor(params: list[Operand], return_types: list[str]) -> str:
    args = "".join(_descriptor(param.type) for param in params)
    if len(return_types) > 1:
        if any(type_name not in ("int", "bool") for type_name in return_types):
            raise CodegenError("multiple JVM return values must all be int or bool")
        result = "[I"
    elif return_types:
        result = _descriptor(return_types[0])
    else:
        raise CodegenError("JVM functions must return at least one value")
    return f"({args}){result}"


def _const_instruction(value, type_name: str) -> str:
    if type_name == "bool":
        return "iconst_1" if bool(value) else "iconst_0"
    if type_name == "int":
        value = int(value)
        if -1 <= value <= 5:
            return "iconst_m1" if value == -1 else f"iconst_{value}"
        if -128 <= value <= 127:
            return f"bipush {value}"
        if -32768 <= value <= 32767:
            return f"sipush {value}"
        return f"ldc {value}"
    if type_name == "string":
        escaped = str(value).replace("\\", "\\\\").replace('"', '\\"')
        escaped = escaped.replace("\n", "\\n").replace("\r", "\\r").replace("\t", "\\t")
        return f'ldc "{escaped}"'
    raise CodegenError(f"unsupported constant type {type_name!r}")


def _jasmin_label(value: str) -> str:
    return "L_" + re.sub(r"[^A-Za-z0-9_$]", "_", value)


def _suppressed_assertions(function: FunctionIR) -> set[int]:
    """Drop assertion instructions and temporary-only expressions feeding them."""
    instructions = function.instructions
    skipped = {index for index, item in enumerate(instructions) if item.op in ("assert", "assume")}
    if not skipped:
        return skipped
    producers: dict[str, int] = {}
    users: dict[str, set[int]] = defaultdict(set)
    for index, item in enumerate(instructions):
        outputs = [*item.dsts, *((item.dst,) if item.dst is not None else ())]
        for output in outputs:
            if output.kind == "temp":
                producers[str(output.value)] = index
        for operand in item.args:
            if operand.kind in ("temp", "var"):
                users[str(operand.value)].add(index)
    pending = [
        str(operand.value)
        for index in skipped
        for operand in instructions[index].args
        if operand.kind == "temp"
    ]
    while pending:
        progressed = False
        for key in list(pending):
            producer_index = producers.get(key)
            if producer_index is None or producer_index in skipped:
                pending.remove(key)
                progressed = True
                continue
            producer = instructions[producer_index]
            outputs = [*producer.dsts, *((producer.dst,) if producer.dst is not None else ())]
            if (not outputs or any(output.kind != "temp" for output in outputs)
                    or any(not users[str(output.value)] <= skipped for output in outputs)):
                continue
            skipped.add(producer_index)
            pending.remove(key)
            pending.extend(operand.value for operand in producer.args if operand.kind == "temp")
            progressed = True
        if not progressed:
            break
    return skipped


class _FunctionEmitter:
    def __init__(self, module: ModuleIR, function: FunctionIR, class_name: str,
                 runtime_asserts: bool):
        self.module = module
        self.function = function
        self.class_name = class_name
        self.runtime_asserts = runtime_asserts
        self.methods = {item.name: item for item in module.functions}
        self.slots: dict[str, int] = {}
        self.types: dict[str, str] = {}
        self.call_result_slots: dict[int, int] = {}
        self.parameter_keys = {self._key(param) for param in function.params}
        self._assign_slots()
        self.label_counter = 0
        self.skipped_assertions = (
            set() if runtime_asserts else _suppressed_assertions(function)
        )

    @staticmethod
    def _key(operand: Operand) -> str:
        return f"{operand.kind}:{operand.value}"

    def _add_operand(self, operand: Operand) -> None:
        if operand.kind == "const":
            return
        key = self._key(operand)
        prior = self.types.get(key)
        if prior is not None and prior != operand.type:
            raise CodegenError(f"operand {operand.value!r} has conflicting types {prior!r} and {operand.type!r}")
        self.types[key] = operand.type

    def _assign_slots(self) -> None:
        ordered = [*self.function.params, *self.function.locals, *self.function.results]
        for instruction in self.function.instructions:
            ordered.extend(instruction.args)
            ordered.extend(instruction.dsts)
            if instruction.dst is not None:
                ordered.append(instruction.dst)
        for operand in ordered:
            self._add_operand(operand)
        for param in self.function.params:
            key = self._key(param)
            if key not in self.slots:
                self.slots[key] = len(self.slots)
        for operand in ordered:
            if operand.kind == "const":
                continue
            key = self._key(operand)
            if key not in self.slots:
                self.slots[key] = len(self.slots)
        for instruction in self.function.instructions:
            if instruction.op == "call" and instruction.dsts:
                self.call_result_slots[id(instruction)] = len(self.slots)
                self.slots[f"internal:call:{id(instruction)}"] = len(self.slots)
                self.types[f"internal:call:{id(instruction)}"] = "array<int>"

    def slot(self, operand: Operand) -> int:
        try:
            return self.slots[self._key(operand)]
        except KeyError as exc:
            raise CodegenError(f"operand {operand.value!r} has no local slot") from exc

    @staticmethod
    def _load_opcode(type_name: str) -> str:
        if type_name in ("int", "bool"):
            return "iload"
        if type_name in ("array<int>", "string"):
            return "aload"
        raise CodegenError(f"cannot load JVM type {type_name!r}")

    @staticmethod
    def _store_opcode(type_name: str) -> str:
        if type_name in ("int", "bool"):
            return "istore"
        if type_name in ("array<int>", "string"):
            return "astore"
        raise CodegenError(f"cannot store JVM type {type_name!r}")

    def load(self, operand: Operand) -> list[str]:
        if operand.kind == "const":
            return [_const_instruction(operand.value, operand.type)]
        opcode, slot = self._load_opcode(operand.type), self.slot(operand)
        if slot <= 3:
            return [f"{opcode}_{slot}"]
        return [f"{opcode} {slot}"]

    def store(self, operand: Operand) -> list[str]:
        opcode, slot = self._store_opcode(operand.type), self.slot(operand)
        if slot <= 3:
            return [f"{opcode}_{slot}"]
        return [f"{opcode} {slot}"]

    def new_label(self, prefix: str) -> str:
        self.label_counter += 1
        return f"L_{prefix}_{self.label_counter}"

    def _comparison(self, instruction: Instruction) -> list[str]:
        left, right = instruction.args
        op = instruction.operator
        yes, end = self.new_label("cmp_true"), self.new_label("cmp_end")
        if left.type == "array<int>":
            branch = "if_acmpeq" if op == "==" else "if_acmpne"
            code = [*self.load(left), *self.load(right), f"{branch} {yes}"]
        elif left.type == "string":
            if op in ("==", "!="):
                code = [*self.load(left), *self.load(right),
                        "invokevirtual java/lang/String/equals(Ljava/lang/Object;)Z"]
                if op == "!=":
                    code.append("iconst_1")
                    code.append("ixor")
                return [*code, *self.store(instruction.dst)]
            code = [*self.load(left), *self.load(right),
                    "invokevirtual java/lang/String/compareTo(Ljava/lang/String;)I"]
            branch = {"<": "iflt", "<=": "ifle", ">": "ifgt", ">=": "ifge"}[op]
            code.extend([f"{branch} {yes}"])
        else:
            branch = {"==": "if_icmpeq", "!=": "if_icmpne", "<": "if_icmplt",
                      "<=": "if_icmple", ">": "if_icmpgt", ">=": "if_icmpge"}[op]
            code = [*self.load(left), *self.load(right), f"{branch} {yes}"]
        code.extend(["iconst_0", f"goto {end}", f"{yes}:", "iconst_1", f"{end}:"])
        code.extend(self.store(instruction.dst))
        return code

    def _array_new(self, instruction: Instruction) -> list[str]:
        if instruction.dst.type != "array<int>":
            raise CodegenError(f"array_new only supports array<int>, got {instruction.dst.type!r}")
        code = [_const_instruction(len(instruction.args), "int"), "newarray int"]
        for index, value in enumerate(instruction.args):
            if value.type != "int":
                raise CodegenError(f"array<int> element must be int, got {value.type!r}")
            code.extend(["dup", _const_instruction(index, "int"), *self.load(value), "iastore"])
        code.extend(["invokestatic ImmutableIntArray/of([I)LImmutableIntArray;",
                     *self.store(instruction.dst)])
        return code

    def _call(self, instruction: Instruction) -> list[str]:
        callee = instruction.callee or ""
        if callee == "builtin:length":
            value = instruction.args[0]
            code = self.load(value)
            if value.type == "array<int>":
                code.append("invokevirtual ImmutableIntArray/length()I")
            elif value.type == "string":
                code.append("invokevirtual java/lang/String/length()I")
            else:
                raise CodegenError(f"length does not support {value.type!r}")
            if instruction.dst is None:
                raise CodegenError("length call has no destination")
            return [*code, *self.store(instruction.dst)]
        if callee == "builtin:str":
            value = instruction.args[0]
            if value.type not in ("int", "bool"):
                raise CodegenError(f"str does not support {value.type!r}")
            descriptor = "(I)Ljava/lang/String;" if value.type == "int" else "(Z)Ljava/lang/String;"
            return [*self.load(value), f"invokestatic java/lang/String/valueOf{descriptor}",
                    *self.store(instruction.dst)]
        target = self.methods.get(callee)
        if target is None:
            raise CodegenError(f"unknown function called from IR: {callee!r}")
        descriptor = _method_descriptor(target.params, target.return_types)
        code = []
        for value in instruction.args:
            code.extend(self.load(value))
        code.append(f"invokestatic {self.class_name}/{callee}{descriptor}")
        outputs = instruction.dsts or ([instruction.dst] if instruction.dst is not None else [])
        if len(target.return_types) > 1:
            if len(outputs) != len(target.return_types):
                raise CodegenError(f"call {callee!r} has {len(outputs)} output slots but returns "
                                   f"{len(target.return_types)} values")
            array_slot = self.call_result_slots[id(instruction)]
            code.append(f"astore {array_slot}")
            for index, output in enumerate(outputs):
                code.extend([f"aload {array_slot}", _const_instruction(index, "int"), "iaload",
                             *self.store(output)])
        else:
            if len(outputs) != 1:
                raise CodegenError(f"call {callee!r} must have exactly one output")
            code.extend(self.store(outputs[0]))
        return code

    def _return(self, instruction: Instruction) -> list[str]:
        values = instruction.args
        if len(self.function.return_types) == 1:
            if len(values) != 1:
                raise CodegenError(f"function {self.function.name!r} returns one value, got {len(values)}")
            opcode = "ireturn" if values[0].type in ("int", "bool") else "areturn"
            return [*self.load(values[0]), opcode]
        if len(values) != len(self.function.return_types):
            raise CodegenError(f"function {self.function.name!r} returns {len(self.function.return_types)} "
                               f"values, got {len(values)}")
        if any(value.type not in ("int", "bool") for value in values):
            raise CodegenError("multiple JVM return values must all be int or bool")
        code = [_const_instruction(len(values), "int"), "newarray int"]
        for index, value in enumerate(values):
            code.extend(["dup", _const_instruction(index, "int"), *self.load(value), "iastore"])
        code.append("areturn")
        return code

    def emit_instruction(self, instruction: Instruction) -> list[str]:
        op = instruction.op
        if op == "label":
            return [f"{_jasmin_label(instruction.label)}:"]
        if op == "jump":
            return [f"goto {_jasmin_label(instruction.target)}"]
        if op == "branch":
            return [*self.load(instruction.args[0]),
                    f"ifne {_jasmin_label(instruction.target)}",
                    f"goto {_jasmin_label(instruction.false_target)}"]
        if op in ("assert", "assume"):
            if not self.runtime_asserts:
                return []
            ok = self.new_label("assert_ok")
            line, col = instruction.pos or (0, 0)
            message = f"Funny assertion failed at {line}:{col}".replace("\\", "\\\\").replace('"', '\\"')
            return [*self.load(instruction.args[0]), f"ifne {ok}",
                    "new java/lang/AssertionError", "dup", f'ldc "{message}"',
                    "invokespecial java/lang/AssertionError/<init>(Ljava/lang/Object;)V", "athrow",
                    f"{ok}:"]
        if op == "const":
            return [*self.load(instruction.args[0]), *self.store(instruction.dst)]
        if op == "move":
            return [*self.load(instruction.args[0]), *self.store(instruction.dst)]
        if op == "binop":
            if instruction.operator in ("==", "!=", "<", "<=", ">", ">="):
                return self._comparison(instruction)
            left, right = instruction.args
            if instruction.operator == "+" and instruction.dst.type == "string":
                return [*self.load(left), *self.load(right),
                        "invokevirtual java/lang/String/concat(Ljava/lang/String;)Ljava/lang/String;",
                        *self.store(instruction.dst)]
            operations = {"+": "iadd", "-": "isub", "*": "imul", "/": "idiv", "%": "irem",
                          "and": "iand", "or": "ior"}
            try:
                operation = operations[instruction.operator]
            except KeyError as exc:
                raise CodegenError(f"unsupported binary operator {instruction.operator!r}") from exc
            return [*self.load(left), *self.load(right), operation, *self.store(instruction.dst)]
        if op == "unop":
            code = self.load(instruction.args[0])
            if instruction.operator == "-":
                code.append("ineg")
            elif instruction.operator == "not":
                code.extend(["iconst_1", "ixor"])
            else:
                raise CodegenError(f"unsupported unary operator {instruction.operator!r}")
            return [*code, *self.store(instruction.dst)]
        if op == "array_new":
            return self._array_new(instruction)
        if op == "array_get":
            array, index = instruction.args
            return [*self.load(array), *self.load(index),
                    "invokevirtual ImmutableIntArray/get(I)I", *self.store(instruction.dst)]
        if op == "array_with":
            array, index, value = instruction.args
            return [*self.load(array), *self.load(index), *self.load(value),
                    "invokevirtual ImmutableIntArray/with(II)LImmutableIntArray;",
                    *self.store(instruction.dst)]
        if op == "call":
            return self._call(instruction)
        if op == "return":
            return self._return(instruction)
        raise CodegenError(f"unsupported IR opcode {op!r}")

    def emit(self) -> list[str]:
        method_desc = _method_descriptor(self.function.params, self.function.return_types)
        code = [f".method public static {self.function.name}{method_desc}"]
        max_args = max((len(item.args) for item in self.function.instructions), default=0)
        max_results = max((len(item.args) for item in self.function.instructions if item.op == "return"),
                          default=0)
        code.append(f"  .limit stack {max(64, max_args + 8, max_results * 3 + 8)}")
        code.append(f"  .limit locals {len(self.slots)}")
        for param in self.function.params:
            self._descriptor_check(param.type)
        initialized = set(self.parameter_keys)
        for key, type_name in self.types.items():
            if key in initialized or key.startswith("internal:"):
                continue
            if type_name in ("int", "bool"):
                code.extend(["  iconst_0", f"  istore {self.slots[key]}"])
            elif type_name == "array<int>":
                code.extend(["  iconst_0", "  newarray int",
                             "  invokestatic ImmutableIntArray/of([I)LImmutableIntArray;",
                             f"  astore {self.slots[key]}"])
            elif type_name == "string":
                code.extend(["  aconst_null", f"  astore {self.slots[key]}"])
            else:
                self._descriptor_check(type_name)
        for index, instruction in enumerate(self.function.instructions):
            if index in self.skipped_assertions:
                continue
            code.extend("  " + line for line in self.emit_instruction(instruction))
        code.append(".end method")
        return code

    @staticmethod
    def _descriptor_check(type_name: str) -> None:
        _descriptor(type_name)


def generate_jasmin(module: ModuleIR, class_name: str = "FunnyProgram",
                    *, runtime_asserts: bool = False) -> str:
    """Return Jasmin source for the module."""
    if not re.fullmatch(r"[A-Za-z_$][A-Za-z0-9_$]*", class_name):
        raise CodegenError(f"invalid JVM class name {class_name!r}")
    if class_name in {
        "abstract", "assert", "boolean", "break", "byte", "case", "catch", "char",
        "class", "const", "continue", "default", "do", "double", "else", "enum",
        "extends", "final", "finally", "float", "for", "goto", "if", "implements",
        "import", "instanceof", "int", "interface", "long", "native", "new", "package",
        "private", "protected", "public", "return", "short", "static", "strictfp",
        "super", "switch", "synchronized", "this", "throw", "throws", "transient",
        "try", "void", "volatile", "while", "true", "false", "null", "_", "record",
        "sealed", "permits", "yield", "var",
    }:
        raise CodegenError(f"JVM class name cannot be a Java keyword: {class_name!r}")
    lines = [f".class public final {class_name}", ".super java/lang/Object", ""]
    lines.extend([".method public <init>()V", "  .limit stack 1", "  .limit locals 1",
                  "  aload_0", "  invokespecial java/lang/Object/<init>()V", "  return",
                  ".end method", ""])
    for function in module.functions:
        emitter = _FunctionEmitter(module, function, class_name, runtime_asserts)
        lines.extend(emitter.emit())
        lines.append("")
    main_function = next((function for function in module.functions if function.name == "main"), None)
    if main_function is not None:
        lines.extend(_emit_java_main(main_function, class_name))
    return "\n".join(lines)


def _emit_java_main(function: FunctionIR, class_name: str) -> list[str]:
    params = function.params
    return_types = function.return_types
    usage_types = " ".join(f"<{param.type}>" for param in params)
    count_ok = "L_funny_args_ok"
    code = [
        ".method public static main([Ljava/lang/String;)V",
        "  .limit stack 64",
        f"  .limit locals {len(params) + 2}",
        "  aload_0",
        "  arraylength",
        f"  {_const_instruction(len(params), 'int')}",
        f"  if_icmpge {count_ok}",
        "  getstatic java/lang/System/err Ljava/io/PrintStream;",
        f'  ldc "Usage: {class_name} {usage_types}"',
        "  invokevirtual java/io/PrintStream/println(Ljava/lang/String;)V",
        "  iconst_1",
        "  invokestatic java/lang/System/exit(I)V",
        "  return",
        f"{count_ok}:",
    ]
    for index, param in enumerate(params):
        code.extend(["  aload_0", f"  {_const_instruction(index, 'int')}", "  aaload"])
        if param.type == "int":
            code.append("  invokestatic java/lang/Integer/parseInt(Ljava/lang/String;)I")
            code.append(f"  istore {index + 1}")
        elif param.type == "bool":
            code.append(f"  invokestatic {class_name}/funny$parseBool(Ljava/lang/String;)Z")
            code.append(f"  istore {index + 1}")
        elif param.type == "array<int>":
            code.append(f"  invokestatic {class_name}/funny$parseArray(Ljava/lang/String;)LImmutableIntArray;")
            code.append(f"  astore {index + 1}")
        elif param.type == "string":
            code.append(f"  astore {index + 1}")
        else:
            raise CodegenError(f"unsupported main parameter type {param.type!r}")

    descriptor = _method_descriptor(params, return_types)
    code.extend(f"  {('aload' if param.type in ('array<int>', 'string') else 'iload')} {index + 1}"
                for index, param in enumerate(params))
    code.append(f"  invokestatic {class_name}/main{descriptor}")
    result_slot = len(params) + 1
    result_type = "array<int>" if len(return_types) > 1 else return_types[0]
    code.append(f"  {'astore' if result_type in ('array<int>', 'string') else 'istore'} {result_slot}")
    code.append("  getstatic java/lang/System/out Ljava/io/PrintStream;")
    if len(return_types) > 1:
        code.extend([f"  aload {result_slot}",
                     "  invokestatic java/util/Arrays/toString([I)Ljava/lang/String;",
                     "  invokevirtual java/io/PrintStream/println(Ljava/lang/String;)V"])
    elif result_type == "array<int>":
        code.extend([f"  aload {result_slot}",
                     f"  invokestatic {class_name}/funny$formatArray(LImmutableIntArray;)Ljava/lang/String;",
                     "  invokevirtual java/io/PrintStream/println(Ljava/lang/String;)V"])
    elif result_type == "string":
        code.extend([f"  aload {result_slot}",
                     "  invokevirtual java/io/PrintStream/println(Ljava/lang/String;)V"])
    elif result_type == "bool":
        code.extend([f"  iload {result_slot}", "  invokevirtual java/io/PrintStream/println(Z)V"])
    else:
        code.extend([f"  iload {result_slot}", "  invokevirtual java/io/PrintStream/println(I)V"])
    code.extend(["  return", ".end method", ""])
    if any(param.type == "bool" for param in params):
        code.extend(_emit_parse_bool())
    if any(param.type == "array<int>" for param in params):
        code.extend(_emit_parse_array())
    if len(return_types) == 1 and return_types[0] == "array<int>":
        code.extend(_emit_format_array())
    return code


def _emit_parse_bool() -> list[str]:
    return [
        ".method private static funny$parseBool(Ljava/lang/String;)Z",
        "  .limit stack 2", "  .limit locals 1",
        "  aload_0", '  ldc "1"',
        "  invokevirtual java/lang/String/equals(Ljava/lang/Object;)Z",
        "  ifeq L_funny_parse_bool_normal", "  iconst_1", "  ireturn",
        "L_funny_parse_bool_normal:", "  aload_0",
        "  invokestatic java/lang/Boolean/parseBoolean(Ljava/lang/String;)Z",
        "  ireturn", ".end method", "",
    ]


def _emit_parse_array() -> list[str]:
    return [
        ".method private static funny$parseArray(Ljava/lang/String;)LImmutableIntArray;",
        "  .limit stack 5", "  .limit locals 4",
        "  aload_0", "  invokevirtual java/lang/String/trim()Ljava/lang/String;", "  astore_0",
        "  aload_0", "  invokevirtual java/lang/String/isEmpty()Z", "  ifne L_funny_array_empty",
        "  aload_0", "  iconst_0", "  invokevirtual java/lang/String/charAt(I)C", "  bipush 91",
        "  if_icmpne L_funny_array_unbracketed",
        "  aload_0", "  iconst_1", "  aload_0", "  invokevirtual java/lang/String/length()I",
        "  iconst_1", "  isub", "  invokevirtual java/lang/String/substring(II)Ljava/lang/String;",
        "  invokevirtual java/lang/String/trim()Ljava/lang/String;", "  astore_0",
        "L_funny_array_unbracketed:",
        "  aload_0", "  invokevirtual java/lang/String/isEmpty()Z", "  ifne L_funny_array_empty",
        '  aload_0', '  ldc ","',
        "  invokevirtual java/lang/String/split(Ljava/lang/String;)[Ljava/lang/String;", "  astore_1",
        "  aload_1", "  arraylength", "  newarray int", "  astore_2",
        "  iconst_0", "  istore_3", "L_funny_array_loop:",
        "  iload_3", "  aload_1", "  arraylength", "  if_icmpge L_funny_array_done",
        "  aload_2", "  iload_3", "  aload_1", "  iload_3", "  aaload",
        "  invokevirtual java/lang/String/trim()Ljava/lang/String;",
        "  invokestatic java/lang/Integer/parseInt(Ljava/lang/String;)I", "  iastore",
        "  iinc 3 1", "  goto L_funny_array_loop", "L_funny_array_done:",
        "  aload_2", "  invokestatic ImmutableIntArray/copyOf([I)LImmutableIntArray;", "  areturn",
        "L_funny_array_empty:", "  invokestatic ImmutableIntArray/of()LImmutableIntArray;", "  areturn",
        ".end method", "",
    ]


def _emit_format_array() -> list[str]:
    return [
        ".method private static funny$formatArray(LImmutableIntArray;)Ljava/lang/String;",
        "  .limit stack 3", "  .limit locals 3",
        "  new java/lang/StringBuilder", "  dup", '  ldc "["',
        "  invokespecial java/lang/StringBuilder/<init>(Ljava/lang/String;)V", "  astore_1",
        "  iconst_0", "  istore_2", "L_funny_format_loop:",
        "  iload_2", "  aload_0", "  invokevirtual ImmutableIntArray/length()I",
        "  if_icmpge L_funny_format_done", "  iload_2", "  ifeq L_funny_format_value",
        "  aload_1", '  ldc ", "',
        "  invokevirtual java/lang/StringBuilder/append(Ljava/lang/String;)Ljava/lang/StringBuilder;", "  pop",
        "L_funny_format_value:", "  aload_1", "  aload_0", "  iload_2",
        "  invokevirtual ImmutableIntArray/get(I)I",
        "  invokevirtual java/lang/StringBuilder/append(I)Ljava/lang/StringBuilder;", "  pop",
        "  iinc 2 1", "  goto L_funny_format_loop", "L_funny_format_done:",
        "  aload_1", '  ldc "]"',
        "  invokevirtual java/lang/StringBuilder/append(Ljava/lang/String;)Ljava/lang/StringBuilder;",
        "  invokevirtual java/lang/StringBuilder/toString()Ljava/lang/String;", "  areturn",
        ".end method", "",
    ]


def assemble_jasmin(j_file: str | Path, out_dir: str | Path, jasmin_jar: str | Path) -> Path:
    """Assemble one Jasmin file, raising on a missing JAR or failed assembler."""
    source = Path(j_file).resolve()
    output = Path(out_dir).resolve()
    jar = Path(jasmin_jar).resolve()
    if not jar.is_file():
        raise FileNotFoundError(f"Jasmin jar not found: {jar}")
    output.mkdir(parents=True, exist_ok=True)
    completed = subprocess.run(["java", "-jar", str(jar), "-d", str(output), str(source)],
                               text=True, capture_output=True)
    if completed.returncode:
        detail = (completed.stderr or completed.stdout).strip()
        raise RuntimeError(f"Jasmin assembly failed (exit {completed.returncode}):\n{detail}")
    class_file = output / f"{source.stem}.class"
    if not class_file.exists():
        raise RuntimeError(f"Jasmin succeeded but did not produce {class_file}")
    return class_file
