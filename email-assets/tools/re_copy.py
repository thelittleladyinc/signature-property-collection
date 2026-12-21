"""Copy for the two Reactivation plans: RE-1 Long-term (Lofty 1086428, Little Lady) and RE-2 Signature Reactivation
(Lofty 1086589, Signature). Drafts for Christine's review. Both plans are Auto Apply OFF with ~2,600 people paused.

Readers: people who have not heard from her in a while (board stage Long-term; RE-2 = luxury lane). Some are buyers,
so nothing assumes they own a home or want to sell. Live days kept (1, 8, 22). Emails 1-2 keep their live subjects.
Email 3's live subjects ("Here whenever you’re ready" / "Here when the timing is right") read like a goodbye, which
Christine ruled out (Dec 21: no email signals an ending), so they get new subjects; the loader sets the subject.
Facts used are ones already approved in the live emails. No home-page link.
"""
CAL = 'https://calendly.com/thelittleladysellshomes/30min'
SEARCH = 'https://www.thelittleladysellshomes.com/search-homes.html'
SOLD = 'https://www.thelittleladysellshomes.com/sold-homes-map.html'
SPC = 'https://www.signaturepropertycollection.com/'


def utm(url, code):
    return f'{url}?utm_source=lofty&amp;utm_medium=email&amp;utm_campaign={code}'


EMAILS = [
    # ───────────── RE-1, The Little Lady Sells Homes ─────────────
    dict(plan='re1', brand='little', no=1, day=1, code='re1-d01', subject='Still in Northern Colorado?', kicker='Catching up',
         pre='It’s been a while. One quick question, and one word is plenty.',
         title=('It’s been', 'a while.'),
         dek='Are you still in the area, and is a move anywhere on your mind?',
         body=['It’s been a while since we’ve talked, so I wanted to check in.',
               'Are you still in Northern Colorado? And is a move anywhere on your mind, even a someday kind of move?',
               'A lot has changed around here in the last few years: prices, rates and which towns people are choosing. If you own a home here, two numbers answer most of it: what it would sell for today, and what you’d keep after costs. I’m happy to get you both.'],
         list=('Just reply with one', [
             ('1', '“Staying put.”', 'Great. I’ll send the occasional useful note, nothing more.'),
             ('2', '“Thinking about it.”', 'I’ll tell you what I’d do first, and what I’d skip.'),
             ('3', '“We moved.”', 'Tell me where, and I’ll update my notes.')], None),
         action=dict(kind='reply'),
         video=('2jNGXw5lzAM', 'Why I moved away from Loveland, and why I came back.', 'I moved away from Loveland, and here’s why I’m back'),
         ask=('Which one are you?', 'Just reply with 1, 2 or 3. One number is plenty.'),
         proof=('100', 'five-star reviews from people I’ve helped buy and sell'),
         close=dict(head='Rather talk it through?', text='Pick a time that works for you. No forms, no pressure.',
                    href=utm(CAL, 're1-d01'), label='Find a time with me'),
         ps='You can always call or text me at 303-709-4262.'),

    dict(plan='re1', brand='little', no=2, day=8, code='re1-d08', subject='What\'s your home worth today?', kicker='Your number',
         pre='A lot has changed in a few years. Here’s a real number, not a guess.',
         title=('A lot has', 'changed.'),
         dek='If you own a home here, it’s probably worth something different than the last time you checked.',
         body=['If you own a home in Northern Colorado, a lot has probably changed since you last looked at its value.',
               'Online estimates start from public records. They can’t see your updates, your lot or your street, so they can miss by tens of thousands of dollars.',
               'I’ll put together a real number for you, built from what homes like yours have actually sold for nearby. It’s free, and you can do whatever you like with it.'],
         list=('What goes into it', [
             ('1', 'Real sales near you.', 'Homes like yours that closed, not just homes that are listed.'),
             ('2', 'What you’ve done.', 'Updates, condition and the lot, the things a record can’t see.'),
             ('3', 'What you’d keep.', 'The price is half of it. I’ll show you what you’d walk away with after costs.')], None),
         action=dict(kind='calendly', head='Want your number?', text='Reply “value” and I’ll send it, or pick a time and I’ll walk you through it.',
                     href=utm(CAL, 're1-d08'), label='Walk me through my number',
                     small='Renting or buying instead? Reply and tell me. I’ll send what’s useful for you.'),
         video=('K8sjM8_7o5I', 'A camera shows what a record can’t. Here’s a Windsor home, filmed for the view.', 'A Windsor home with a view'),
         ask=None,
         proof=('Top 0.5%', 'of agents nationwide, RealTrends Verified 2024'),
         close=dict(head='See what sold near you.', text='My sold-homes map shows the homes I’ve helped sell across Northern Colorado.',
                    href=utm(SOLD, 're1-d08'), label='Open the sold-homes map'),
         ps='One date worth knowing: in odd years, Colorado counties mail new property values by May 1, and appeals are due by June 8. A real number makes that notice easy to check.'),

    dict(plan='re1', brand='little', no=3, day=22, code='re1-d22', subject='Buying, selling or both?', kicker='Your next move',
         pre='Selling and buying at the same time is easier with a plan.',
         title=('Buying, selling', 'or both?'),
         dek='Most moves are really two moves. The order you do them in matters.',
         body=['When people tell me they’re thinking about moving, the first question is usually the hardest one: do we sell first or buy first?',
               'There’s no one right answer. It depends on your equity, your timing and how much of a squeeze you can live with for a few weeks.',
               'What matters is deciding on purpose, before the first showing, so you’re never paying for two homes by accident.'],
         list=('Three ways to do it', [
             ('1', 'Sell first.', 'You know your number before you shop. You may need a short in-between plan.'),
             ('2', 'Buy first.', 'You move once. It takes the right financing, and a lender can tell you if it fits.'),
             ('3', 'Line them up.', 'Both closings land within days of each other. It takes the most negotiating, and that’s my job.')],
              'I’m a Certified Real Estate Negotiator (CREN). Every seller gets a written update from me every Friday.'),
         action=dict(kind='calendly', head='Want to map out your move?', text='Pick a time and we’ll sketch it together. You don’t have to be ready, just curious.',
                     href=utm(CAL, 're1-d22'), label='Map out my move'),
         video=('kdR6wbWPMQU', 'This is how buyers first meet a home I list: on video, before they ever see it in person.', 'A Windsor home, filmed the way buyers first see it'),
         ask=None,
         proof=('12,700+', 'followers on Facebook, Instagram, YouTube and TikTok see the homes I market'),
         close=dict(head='Just looking for now?', text='Browse homes across Northern Colorado, with no one calling you about it.',
                    href=utm(SEARCH, 're1-d22'), label='Search homes'),
         ps='Prefer a conversation to an email? Call or text 303-709-4262.'),

    # ───────────── RE-2, Signature Property Collection ─────────────
    dict(plan='re2', brand='signature', no=1, day=1, code='re2-d01', subject='It has been some time', kicker='A note',
         pre='A short note, and one question about your plans.',
         title=('It has been', 'some time.'),
         dek='A brief note to ask where things stand, and whether I can be useful.',
         body=['It has been some time since we last spoke, so I wanted to write personally.',
               'If a move, a purchase or simply a clearer view of where your property stands is on your mind, I would be glad to help. Three figures settle most decisions at this level: what the property would bring today, what you would keep after costs, and what the next one would require. I can prepare all three, privately.',
               'Properties like yours are rarely well served by a quick online estimate. Views, acreage, privacy and finish quality all matter, and none of them sit in a public record.'],
         list=('A one-word reply is plenty', [
             ('1', 'Staying.', 'I will send an occasional note worth reading, nothing more.'),
             ('2', 'Considering.', 'I will share what I would do first, and what I would leave alone.'),
             ('3', 'Moved.', 'Tell me where, and I will update my notes.')], None),
         action=dict(kind='reply'),
         video=('dVonJhu_zCo', 'This is how I present a property like yours: the setting first, then the house.', 'A 20-acre ranch in Pierce, setting first'),
         ask=('Where do things stand?', 'Simply reply with 1, 2 or 3.'),
         proof=('Top 0.5%', 'of agents nationwide, RealTrends Verified 2024'),
         close=dict(head='Prefer a conversation?', text='Choose a time that suits you. It is private and carries no obligation.',
                    href=utm(CAL, 're2-d01'), label='Schedule a conversation'),
         ps='You can always reach me directly at 303-709-4262.'),

    dict(plan='re2', brand='signature', no=2, day=8, code='re2-d08', subject='Your property\'s position today', kicker='Your position',
         pre='A private valuation, prepared from recent comparable sales.',
         title=('Where it', 'stands today.'),
         dek='The upper tier of the market has shifted. Your property’s position has too.',
         body=['If it has been a while since your property was last valued, a fresh look is worth having.',
               'Online estimates rarely capture what sets a property like yours apart: the view, the acreage, the finish work and the privacy.',
               'If a current, private valuation would be useful, simply reply and I will prepare one from recent comparable sales. It is confidential and carries no obligation.'],
         list=('What I would look at', [
             ('1', 'True comparables.', 'Sales that share your setting, not only your square footage.'),
             ('2', 'What the records miss.', 'Outbuildings, water, views and finishes that never reach public data.'),
             ('3', 'Your net position.', 'What you would keep after costs, not only the headline price.')], None),
         action=dict(kind='calendly', head='Would a valuation help?', text='Reply “valuation,” or choose a time and I will walk you through it.',
                     href=utm(CAL, 're2-d08'), label='Arrange a private valuation'),
         video=('e-_3Qs3liQ0', 'Setting is half the value. This is how I show it.', 'Inside a Colliers Hill home in Erie'),
         ask=None,
         proof=('CREN', 'Certified Real Estate Negotiator'),
         close=dict(head='Explore the collection.', text='See how I present properties at this level.',
                    href=utm(SPC, 're2-d08'), label='Visit Signature Property Collection'),
         ps=None),

    dict(plan='re2', brand='signature', no=3, day=22, code='re2-d22', subject='Selling and buying, in the right order', kicker='Your next move',
         pre='At this level, the order of a move matters as much as the price.',
         title=('In the', 'right order.'),
         dek='Most moves are two transactions. Deciding the order early protects both.',
         body=['When owners of properties like yours consider a move, the first question is rarely the price. It is the order: sell first, buy first, or time both together.',
               'Each path works. The right one depends on your equity, your timeline and how much overlap you are comfortable carrying.',
               'Deciding before the first showing is what keeps a move calm.'],
         list=('Three paths', [
             ('1', 'Sell first.', 'You know your number before you commit to the next property.'),
             ('2', 'Buy first.', 'You move once. A lender can confirm whether it fits.'),
             ('3', 'Time both together.', 'It takes careful negotiation on both sides, which is where I spend my effort.')],
              'My sellers receive a written update every Friday, and the same day anything happens.'),
         action=dict(kind='calendly', head='Would a plan be useful?', text='Choose a time and we will outline it together. No commitment, only clarity.',
                     href=utm(CAL, 're2-d22'), label='Outline my move'),
         video=('wWTJgZXNZe8', 'Before anything else comes the marketing. This is one of my acreage films.', 'A Loveland property, filmed for the land'),
         ask=None,
         proof=('12,700+', 'followers on Facebook, Instagram, YouTube and TikTok see the properties I market'),
         close=dict(head='Questions about your property?', text='Whenever something comes up, a short reply reaches me directly.',
                    href=utm(CAL, 're2-d22'), label='Schedule a conversation'),
         ps='Prefer to talk? Call or text 303-709-4262.'),
]
