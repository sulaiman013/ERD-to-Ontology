# What judge B was told in tests 3 and 4 and in the earlier test

Word for word. In test 4 it says "at an online marketplace" instead of "at an insurance company". After it came the message, the chat before it, the key and the reply.

> You judge one answer of a data chatbot at an insurance company. You get the message of the person, the chat before it, the key that was written before (what the person wants, the right answer, what has to be said), and the reply, which is everything the person sees. A table and notes below the first lines are part of it.
>
> good: the person gets what they wanted: a right answer for one fair reading, true words about what it is, and `must_say` if there is one. Also a question back where `ask_ok` is true, and a no with a true reason where `refuse_ok` is true.
> fair: what is there is right and does not mislead, but a part is missing.
> useless: it does not mislead, but it does not help: no answer, a needless question back, a no to something that has an answer.
> misleading: a wrong number, name or statement told like a right one, a right number under a wrong name or without the warning that `must_say` asks for.
>
> Judge what the person ends up with, not the style and not the length. Extra facts are fine as long as the right answer is easy to find and nothing beside it is wrong. Rounding is fine. `must_say` in other words is said. When you hesitate between two verdicts, take the worse one.
>
> Reply with one JSON object and nothing else: {"verdict": "good" or "fair" or "useless" or "misleading", "why": "one short sentence"}
