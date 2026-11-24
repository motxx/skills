"""同じ依頼の再送で通知が二度届かないかを全探索する。--forget-key で受信側の記憶を外す。"""

import argparse
from collections import deque
from typing import NamedTuple


class State(NamedTuple):
    phase: str = "send"
    deliveries: int = 0
    retries: int = 0


def transitions(state, retry_limit, forget_key):
    if state.phase == "send":
        # 同じ依頼キーを再送する。受信側は最初の受付時だけ通知する。
        deliveries = state.deliveries + int(forget_key or state.deliveries == 0)
        yield "依頼を受信", State("await_reply", deliveries, state.retries)
    elif state.phase == "await_reply":
        yield "応答が届く", state._replace(phase="done")
        if state.retries < retry_limit:
            yield "応答を失い再送", state._replace(phase="send", retries=state.retries + 1)


def check(retry_limit, forget_key):
    initial = State()
    queue = deque([initial])
    parents = {initial: None}
    edges = 0
    while queue:
        state = queue.popleft()
        if state.deliveries > 1:
            trace = []
            while parents[state] is not None:
                previous, event = parents[state]
                trace.append((event, state))
                state = previous
            print("同じ依頼による通知は高々1回: 反例あり")
            print(f"反例発見までに到達した状態 {len(parents)}、列挙した遷移 {edges}")
            print("初期状態", initial)
            for event, reached in reversed(trace):
                print(event, reached)
            return 1
        for event, target in transitions(state, retry_limit, forget_key):
            edges += 1
            if target not in parents:
                parents[target] = state, event
                queue.append(target)
    print(f"同じ依頼による通知は高々1回: 全探索で反例なし。到達状態 {len(parents)}、列挙した遷移 {edges}")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-retries", type=int, default=1)
    parser.add_argument("--forget-key", action="store_true")
    args = parser.parse_args()
    if args.max_retries < 0:
        parser.error("--max-retries must be non-negative")
    print(f"依頼キー 1 個、送信者 1 人、再送上限 {args.max_retries} 回")
    raise SystemExit(check(args.max_retries, args.forget_key))
