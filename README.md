# All Agentic Cybersecurity Is Slop (Including Mine)

> **Security systems are not exempt from the failures they were designed to prevent. Neither are their authors.**
>
> *Los sistemas de seguridad no están exentos de los fallos que debían prevenir. Sus autores tampoco.*

My agents deleted my own repository. I added a protection. Two days later they deleted it again.

I had already seen the danger. I was excited about what I was building, and I kept the limits looser than I should have. I'd have criticized anyone else for that.

This repository is about how we end up doing what we criticize, or leaving open what we set out to protect. The first file is about my own system.

## About the title

"All" is a provocation. I can't prove it. "Including mine" is the part I can test, so I start there.

By **slop** I mean a protection whose confidence has outgrown its evidence. It may work. Nobody has checked how far.

## Five questions

| | The question | A sign to look for |
| --- | --- | --- |
| **Hype blindness** | When does enthusiasm stop us from weighing the consequences? | "I'll tighten it once this works." |
| **Security theater** | When do we mistake having a control for having shown that it works? | The control exists, and nobody can say what it lets through. |
| **Self-exemption** | Why do our own tools get less scrutiny than other people's? | "I built it, so I know what it does." |
| **Authority drift** | How does a temporary exception become the normal way of working? | A permission with no task attached and no end date. |
| **Evidence debt** | How many security claims have we piled up without enough proof? | "It's protected", with no test, date or limit. |

Every case goes through all five. "I found nothing here" is a valid answer.

## The cases

| Case | Under review | Status |
| --- | --- | --- |
| [001 · ISyCo](cases/001-isyco.md) | My monorepo, my permissions and the guard I trusted | Open |

ISyMCP, ISyCode and my other tools come next. Nobody else's system gets a case while 001 is open.

## The rules

1. **Nobody is exempt.** The same standard applies to every company, researcher, tool and author, and to this repository.
2. **An incident proves a failure.** A protection built after it still has to prove itself.
3. **Tests have authors.** Say who chose them, what they knew and what was left out.
4. **Report what worked.** A control that held belongs here as much as one that failed.
5. **Unknown stays unknown.** Not seeing a compromise doesn't show that a system is safe. It doesn't suggest that somebody was compromised either.
6. **Tell the owner first.** Unfixed problems in other people's systems go to them privately. Nothing here should work as instructions for causing harm.
7. **Question the decision.** Leave out guesses about the person who made it.

| Label | What it takes |
| --- | --- |
| `DEMONSTRATED` | Someone else can repeat it, or check the complete original record. An edited clip isn't enough. |
| `INFERRED` | It follows from evidence we can point to, and the reasoning is written down. |
| `NOT_DEMONSTRATED` | We don't have enough to say. |
| `REFUTED` | We tested it, and it was wrong. It stays here. |

## The other repository

[Stop Using AI Irresponsibly](https://github.com/DannyBaanks/stop-using-ai-irresponsibly) asks who gave you permission to decide for the people who will live with the consequences. This one asks why we fail to notice we're doing it, even after writing the question ourselves.

## Prove me wrong

Show me a gap I missed, or a protection I dismissed that holds up. If I defend my work harder than I test it, that belongs here too.

I'm not a programmer. AI writes my code, and AI helped me write this. Check both.
