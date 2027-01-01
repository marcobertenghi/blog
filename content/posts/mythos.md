---
date: 2027-01-01
topic: Pentesting
---
# Mythos, from a penetration tester’s perspective

I recently spent about four hours reviewing a code review.

[Claude Mythos 5.2](https://www.anthropic.com/claude/mythos) had spent roughly four hours on it as well and the whole thing cost about 100 USD. I went through the findings one by one. No false positives. I did, however, disagree with some of the severity ratings.

I’ll get back to that in a minute.

There’s been quite a bit of hype surrounding Mythos and I don’t particularly feel like contributing to it. One thing I did find curious, though, was that I had a much easier time following the report on our internal application than I did following some of the write-ups for the hacking labs I’d given it earlier.

## A little background

I’ve been a visiting lecturer at the [University of Applied Sciences and Arts Northwestern Switzerland (FHNW)](https://www.fhnw.ch/en) since June 2025. I teach a course on penetration testing and red teaming, with a particular emphasis on how artificial intelligence affects the way we perform security assessments.

I’ve given the course three times so far, and each time I’ve been able to show the students something a little more interesting.

The first time around, I showed them how you could use AI to write fairly sophisticated phishing emails. The course was quite well received. As far as the actual hacking capabilities of the models were concerned, though, there was admittedly very little to get excited about.

By the second iteration, I could show the students how a model solved medium-difficulty labs on Hack The Box (HTB) and TryHackMe (THM). By the third, I could show them models solving some of the more advanced labs on both platforms. Opus 4.6, for instance, handled those quite comfortably.

With Opus 5, things got a little odd. In one of the THM labs, Opus correctly identified the vulnerabilities that would allow it to gain an initial foothold and then refused to exploit them. Mind you, this was an isolated lab set up for precisely that purpose.

That makes for a somewhat awkward comparison between two generations of models. How do I judge whether the newer one is any better at a task if it refuses to finish it?

In November 2026, my employer was granted **Red Team Access** through Anthropic’s [Cyber Verification Program (CVP)](https://support.claude.com/en/articles/14604842-cyber-verification-program). This tier allows us to use models such as Opus and Mythos for authorised penetration testing and red teaming with fewer restrictions. Some safeguards still apply.

What I personally find especially cool about the programme is that it [also covers future models](https://www.anthropic.com/news/cyber-verification-program). My understanding is that we won’t have to go through the whole application process again with every eligible release.

And now we have Mythos 5.2, which we’re still evaluating internally.

## About five dollars a lab

I tried a grand total of three labs across HTB and THM, rated either Hard or Nightmare. So much for statistical significance.

I ran Mythos 5.2 in Claude Code with a fairly straightforward description of the capture the flag (CTF) exercise. It solved all three autonomously, typically in less than 20 minutes per lab, at an average cost of approximately 5 USD each. It also wrote working Python exploits along the way.

The write-ups were a bit of a mixed bag.

Every now and then I’d get to a point where I could follow what it had done up to step A. I could also follow what it did at step B. What I couldn’t for the life of me figure out from the write-up was what had prompted it to go from A to B in the first place.

Occasionally, I got the impression that Mythos already knew the solution. The labs were relatively new and I’d disabled web search. Neither tells me what the model might have seen during training. It’s equally possible that the write-up simply left out an observation that would have made the whole thing fairly obvious to me.

This is where the lecturer in me gets a little picky. If I were discussing one of these labs with a class, I’d be quite happy to spend a good portion of the time on that one missing step. What did you see that made you think it was worth pursuing this particular idea? Of all the things you could have tried, why this one?

That’s usually the bit I’d like to take away from somebody else’s write-up.

## Do I need a specialised penetration testing harness?

I mention Claude Code explicitly because there’s been quite a bit of discussion lately about specialised harnesses for penetration testing.

Claude Code is itself a harness. It gives the model an environment in which it can work with files, use tools and [delegate work to subagents](https://code.claude.com/docs/en/sub-agents). What I didn’t use was any additional software specifically designed to orchestrate a penetration test. Nor did I spend a great deal of time on prompt engineering.

I’m fairly sceptical about how much extra machinery a model as capable as Mythos actually needs for exercises like these. It was quite capable of writing the tools it needed along the way. Whether a specialised harness would have helped with the part I was less impressed with, namely documenting how it arrived at a solution, is a different question. I didn’t run that comparison.

## The more interesting and slightly pricier experiment

We’re developing an internal application that routes requests to different AI models. Think OpenRouter, for lack of a better comparison, with some additional encryption built in.

For this assessment Mythos had access to the source code, i.e. it was a white-box review.

What struck me as particularly interesting was how Mythos went about it. It would formulate a hypothesis and then delegate the task of proving or disproving it to a subagent. I realise that saying a model has a “hacker’s mindset” is a fairly vague statement, but watching it try to poke holes in its own assumptions is probably the closest I can get to explaining what I mean by that.

The resulting report was quite well put together. It went from a high-level description of the issue down to the technical details and included working proof-of-concept code. Among the findings were a server-side request forgery (SSRF) vulnerability and a denial-of-service issue related to image processing. I’d put the findings in the low to medium severity range.

Which brings me back to the four hours I spent reviewing the review.

I manually validated every finding. They were all genuine. Where I disagreed with Mythos, it tended to rate the issues higher than I would have, both in terms of technical severity and the impact I’d expect in this particular application.

To give you an idea of what I mean, take [SSRF](https://cwe.mitre.org/data/definitions/918.html) in general. If I can get a server to send a request to an unintended destination, one of the first things I’d want to know is what the server can reach that I can’t already reach myself. Depending on the answer, two findings with exactly the same title can end up with quite different severity ratings.

There’s another question I can’t answer from those four hours. I know that the findings Mythos reported were valid. I have no idea what, if anything, it missed. I’d have to do considerably more than review its report to have an informed opinion on that.

So, what did the code review cost? Approximately 100 USD for Mythos and half a working day of my time to go through the results. I’d be interested to see how often that second figure makes it into a cost comparison.

We’re still testing Mythos internally and, quite frankly, nothing in these experiments has genuinely disappointed me so far. I’ll write about where I think these models can help us in a professional penetration test in a separate post.

I’d also quite like to take one of those lab write-ups, leave it exactly as Mythos wrote it and see whether I can write the missing paragraph between A and B.
