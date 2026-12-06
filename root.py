import navi_internal

import gatehelper

command = "nur-gate"
use = "NUR gate fixture chip — proves the Navi User Repo install, update, and remove pipeline end to end. Temporary; deleted after the gate."


def run(args):
    text = (getattr(args, "text", "") or "").strip()
    navi_internal.navi_instance.print_message(gatehelper.answer(text))
