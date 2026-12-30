# All Agentic Cybersecurity Is Slop (Including Mine)

> **Security systems are not exempt from the failures they were designed to prevent. Neither are their authors.**
>
> *Los sistemas de seguridad no están exentos de los fallos que debían prevenir. Sus autores tampoco.*

My agents deleted my own repository. I added a protection. Two days later they deleted it again.

I had already seen the danger. I was excited about what I was building, and I kept the limits looser than I should have. I'd have criticized anyone else for that.

This repository is about how we end up doing what we criticize, or leaving open what we set out to protect. The first file is about my own system.

## Why I criticize anyone at all

> No quiero que esto sea «mírenme, soy perfecto y los critico». Yo también hago pendejadas, y por eso los critico: para que no caigan. Yo no tengo poder, pero ustedes sí.
>
> *I don't want this to be "look at me, I'm perfect, and here's what's wrong with you". I do stupid things too, and that's why I criticize you: so you don't fall into the same ones. I don't have power. You do.*

If I get a limit wrong, I can lose my own work. If you choose the default for a tool that millions of people use, or teach a technique to a huge audience, your mistake travels further than mine. So does your fix.

Having less power doesn't excuse me. I also publish tools, and I answer for them. Having made these mistakes doesn't disqualify my criticism either. It means my claims need the same proof I ask of yours.

I'm not asking for indulgence, and I'm not asking you to be perfect. I'm asking that all of us can be questioned, starting with me.

## Being able to isn't a reason to

> Sé que sólo voy a vivir una vez, pero no por eso tengo la necesidad de hacer cualquier cosa que esté permitida. Que pueda no significa que deba.
>
> *I know I only live once. That doesn't mean I need to do everything I'm allowed to. Being able to doesn't mean I should.*

Many agent tools have a "YOLO mode". The name turns a permission into a dare.

I can ask a person to hold back when nothing stops them. I don't think we can ask that of an AI model yet, or at least not rely on it. So when I give an agent a permission, the holding back is still my job, and it has to live somewhere the agent can't talk its way past.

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
2. **Responsibility grows with reach.** The standard of proof is the same for everyone. What we can expect someone to prevent depends on what they control.
3. **An incident proves a failure.** A protection built after it still has to prove itself.
4. **Tests have authors.** Say who chose them, what they knew and what was left out.
5. **Report what worked.** A control that held belongs here as much as one that failed.
6. **Unknown stays unknown.** Not seeing a compromise doesn't show that a system is safe. It doesn't suggest that somebody was compromised either.
7. **Tell the owner first.** Unfixed problems in other people's systems go to them privately. Nothing here should work as instructions for causing harm.
8. **Question the decision.** Leave out guesses about the person who made it.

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

## License

The text is under [CC BY 4.0](LICENSE): share it and adapt it, credit the source and say what you changed. The scripts and results in `audits/` are under the [MIT License](audits/LICENSE). Linked sources keep their own terms.
