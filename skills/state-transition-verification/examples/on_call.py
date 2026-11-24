"""当番2人がそれぞれ一度、相手が当番なら自分だけを外す操作を検査する。"""

import argparse
from collections import deque
from typing import NamedTuple, Optional, Tuple


class Request(NamedTuple):
    other_was_on_call: Optional[bool] = None
    committed: bool = False


class State(NamedTuple):
    on_call: Tuple[bool, bool] = (True, True)
    requests: Tuple[Request, Request] = (Request(), Request())


def transitions(state, one_at_a_time):
    for member, request in enumerate(state.requests):
        if request.committed:
            continue

        other = 1 - member
        peer = state.requests[other]
        on_call = list(state.on_call)
        requests = list(state.requests)
        if request.other_was_on_call is None:
            # 直列の比較条件では、先の要求がコミットしてから次の要求を開始する。
            if one_at_a_time and peer.other_was_on_call is not None and not peer.committed:
                continue
            observed = on_call[other]
            requests[member] = Request(other_was_on_call=observed)
            action = f"担当{member + 1}が相手を確認（当番={observed}）"
        else:
            # 読み取り時に決めた更新が、ここで初めて他の要求から見える。
            if request.other_was_on_call:
                on_call[member] = False
            requests[member] = request._replace(committed=True)
            action = f"担当{member + 1}がコミット"

        yield action, State(tuple(on_call), tuple(requests))


def check(one_at_a_time):
    initial = State()
    queue = deque([initial])
    parents = {initial: None}
    edges = 0
    while queue:
        state = queue.popleft()
        if not any(state.on_call):
            trace = []
            while parents[state] is not None:
                previous, action = parents[state]
                trace.append((action, state.on_call))
                state = previous
            print("当番が0人になる反例")
            print(f"反例発見までに到達した状態 {len(parents)}、列挙した遷移 {edges}")
            print("初期状態", initial.on_call)
            for action, roster in reversed(trace):
                print(action, roster)
            return 1

        for action, target in transitions(state, one_at_a_time):
            edges += 1
            if target not in parents:
                parents[target] = state, action
                queue.append(target)

    print(f"当番が1人以上残る。全探索で反例なし。到達状態 {len(parents)}、列挙した遷移 {edges}")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--one-at-a-time", action="store_true", help="当番を外れる要求を一件ずつ開始する")
    args = parser.parse_args()
    print("当番2人、各1要求。", "直列に受付" if args.one_at_a_time else "同時に受付可能")
    raise SystemExit(check(args.one_at_a_time))
