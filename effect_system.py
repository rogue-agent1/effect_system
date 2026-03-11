#!/usr/bin/env python3
"""Algebraic Effect System — effects, handlers, resumptions."""
import sys

class Effect:
    def __init__(self, name, value=None): self.name, self.value = name, value

class EffectHandler:
    _stack = []
    def __init__(self, handlers=None): self.handlers = handlers or {}
    def __enter__(self): EffectHandler._stack.append(self); return self
    def __exit__(self, *a): EffectHandler._stack.pop()
    @staticmethod
    def perform(effect):
        for handler in reversed(EffectHandler._stack):
            if effect.name in handler.handlers:
                return handler.handlers[effect.name](effect.value)
        raise RuntimeError(f"Unhandled effect: {effect.name}")

def log(msg): return EffectHandler.perform(Effect("log", msg))
def ask(prompt): return EffectHandler.perform(Effect("ask", prompt))
def choose(options): return EffectHandler.perform(Effect("choose", options))

if __name__ == "__main__":
    logs = []
    with EffectHandler({"log": lambda msg: logs.append(msg), "ask": lambda p: "42", "choose": lambda opts: opts[0]}):
        log("Starting computation")
        answer = ask("What is the meaning?")
        log(f"Got answer: {answer}")
        choice = choose(["red", "blue", "green"])
        log(f"Chose: {choice}")
    print(f"Collected logs: {logs}")
    print(f"Answer: {answer}, Choice: {choice}")
