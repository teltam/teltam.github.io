---
title: 2027 might not suck too much
subtitle: ...some notes for coping
---
## The bitter lesson is coming to everything
We saw this with the first Grokking paper[^1]. The paper showed that a smaller network can match patterns and eventually lead to a generalized learning mechanism. Note, this doesn't mean that we generalize to the rough taste profile of a human working on a problem space. When a human works on a problem space there is a combination of in-context learning and general embodied problem solving that specializes a problem-solving culture around it. There are also other extraneous factors, but these can all be solved for, quite quickly, when profits are on the line. Usually its hard for management to do anything unless there's a simple first order action to make more money.

For an LLM, what is happening is that, via language, we are able to capture a class of problems that the dataset has a subset of solutions. Using other techniques and tools like access to a compiler or a theorem prover we can generalize the behaviour of a model to a powerful entity that doesn't need to sleep, gets better over a time horizon, and can drive the marginal cost of production to zero (or rather to cost of the GPU cluster running it).

![](../media/sutton-bitter-lesson.png){alt="Richard Sutton recommends search and learning as ways to create knowledge that scale with computation."}

**How to cope**: Focus on how to enable existing models to use tools better. Focus on extensions that make centralizing resources around your situation that is unique and hard to sell as a env to a data lab. The combinations are there for those to see. At some point the big bad scary lab will eat everything, until then this is your shot at making some money.

## Coding is a solved problem
Coding is a solved problem, except when you have to think about what to build. It's so easy to build that almost every piece of advice points to "be more ambitious", and this requires thinking. 

![](../media/poteto-leverage-post.png){width=700 alt="Lauren (@poteto) illustrates how engineers can gain leverage by building frameworks, libraries and programming languages."}

I personally don't think designing a language is useful, simply because you need to be solving a problem with it to be able to build a community around it, but you can and should, 100%, try.

Coding within the context of tools and verifiable rewards environment is a product that can be commoditised quickly with capital and effective execution. At this point it's hard to compete with the frontier.

**How to cope**: If you're starting something new most of the work is in getting the system design right and understanding where the boundaries move. For existing projects you'll have to spend time documenting the edges of the system, rip it out and rewrite it. That loop is the hard part for agents right now, and it's automatable to some extent. You have to own the schema and the design and move up the chain quickly.

## The next $1T company will be a software company masquerading as a services firm.

On Mar 5, 2026, Sequoia posted a thesis around building a software services company supercharged by AI[^2]. This is basically a consulting model except the consultant is a 20$ calude subscription for the most part. Fortune 100 spends about half a trillion on IT. The market is sizable if you can get big enough to capture it, but there's a long long tail of demand that doesn't have the right supply to match with. There is a reason some applications cannot be automated just yet[^3] and YC keeps asking for automating the dentist's office or city hall. The hyperscalers are here to stay, there's a lot more legacy and traditional companies that need automation and digital transformation.

It is scary to see the effects of production at scale for intelligence play out in real time[^4],

> In line with our model, disruption is most stark on online freelance platforms where
> coordination is least likely to play a role. Here, job volume and earnings fell with the introduction of AI while surviving listings shifted toward complex work (Hui et al., 2024;
> Demirci et al., 2025). This is consistent with our results on across-firm replacement of
> solo human producers once machine unit cost falls below theirs (Proposition 5).

But scale is a double-edged sword, the rate of growth for both directions is dramatic beyond a tipping point.

The Deepmind paper also references the nature of the firm [^8], which is important to point out in the context of a 1T$ firm. A major limiting factor for the growth of a company is it's ability to increase headcount while keeping the cost of communication low. An AI-native company might be able to sidestep this and capture value much faster. There might be a ceiling to this capture given how humans operate but its entirely possible a subdivision is run efficiently by a swarm of agents. Models today can't zero-shot this (yet!).

**How to cope**: You probably don't want to be an FDE[^5], you probably want to borrow 200$ and run down every company you can find and help them automate. If you don't have savings, find a way to fix this, we're at an inflection point and now is probably one of the only times taking a risk makes sense. If you do want to be an FDE, take advantage of the distribution that comes with the job, and quickly build out your network.

## Why make money when money has no value?

![](../media/signull-undiversified-post.png){alt="Signüll argues that AI will concentrate returns in a few companies and questions the value of diversification."}

Why bother doing anything when money has no value? The problem with this is that at multiple points in the history of the world there was a crisis of value. For example, when they made a bunch of Model T cars on a factory line, Ford had to first raise wages because the workers hated his system, and second, later figure out who would actually be ready for the consumption.

On the former, the interesting question to ask here is why didn't the workers simply revolt and burn it down instead of quitting? They didn't need to do this because they could leverage their skills elsewhere, and so they quit. Ford was able to raise wages because of how profitable his cars were relative to other producers (scarcity). AI will help reduce those wages because the workers now stand to lose that leverage. There are only so many Fords going around today (OAI, ANT, GOG), and even that setup might be socialized.

On the latter, the answer is that there would be Nobody, unless you bootstrapped this consumption[^6],

> "The country is ready for the five day week. It is bound to come through all industry. In adopting it ourselves, we are putting it into effect in about fifty industries, for we are coal miners, iron miners, lumbermen, and so on. The short week is bound to come, because without it the country will not be able to absorb its production and stay prosperous.
>
> "The harder we crowd business for time, the more efficient it becomes. The more well-paid leisure workmen get, the greater become their wants. These wants soon become needs. Well-managed business pays high wages and sells at low prices. Its workmen have the leisure to enjoy life and the wherewithal with which to finance that enjoyment.
>
> "The industry of this country could not long exist if factories generally went back to the ten hour day, because the people would not have the time to consume the goods produced. For instance, a workman would have little use for an automobile if he had to be in the shops from dawn until dusk. And that would react in countless directions, for the automobile, by enabling people to get about quickly and easily, gives them a chance to find out what is going on in the world-which leads them to a larger life that requires more food, more and better goods, more books, more music -- more of everything. The benefits of travel are not confined to those who can take an expensive foreign trip. There is more to learn in this country than there is abroad.

Mass production needs a mass to consume it (if you're not already at war). Workers producing goods need at the very least enough money to purchase the goods. So what happens when robots do the work? The link between value and money with labour and resources are severed.

Additionally, if nobody is around to raise wages, Baumol's Effect [^7] operates in the opposite direction. The local cost of living and adjacent wages are driven down, and the ripple effects are devastating. If I own land in SF, hoping that the epicenter of AI economic activity will ensure my land holds value via the rent I receive, well sucks to be me.

**How to cope**: Without the leverage of human capital, money has no value, in the scenario of you the worker. We are heading to an age of abundance (in the limit of resources available) that will most likely devolve into chaos and anarchy if not shared properly. The right way to do this is some mutually agreed voting system like the UNSC functions today, except with more members because we can now afford to share. You should be ready to orient civil thought around this.


(thanks to [kush](https://x.com/kucchi09), [blue](https://x.com/cyanopsis) and [masti](https://x.com/99prixels) for reading the draft of this post!)

## References

[^1]: [Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets](https://arxiv.org/pdf/2201.02177)

[^2]: [Services: The New Software](https://sequoiacap.com/article/services-the-new-software)

[^3]: [AI for City Hall](https://www.ycombinator.com/rfs#ai-for-city-hall)

[^4]: [Organizing Intelligence](https://storage.googleapis.com/deepmind-media/papers/organizing-intelligence.pdf)

[^5]: [Dev versus Delta: Demystifying engineering roles at Palantir](https://blog.palantir.com/dev-versus-delta-demystifying-engineering-roles-at-palantir-ad44c2a6e87)

[^6]: [Henry Ford: Why I Favor Five Days' Work With Six Days' Pay](https://en.wikisource.org/wiki/HENRY_FORD:_Why_I_Favor_Five_Days'_Work_With_Six_Days'_Pay)

[^7]: [Baumol effect](https://en.wikipedia.org/wiki/Baumol_effect)

[^8]: [The Nature of the Firm](https://en.wikipedia.org/wiki/The_Nature_of_the_Firm)
