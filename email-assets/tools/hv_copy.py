"""Copy for the Home Value emails (HV1 Little Lady under $750K, HV2 Signature $750K+). Drafts for Christine's review.

Facts used are ones already approved in the live expired emails: Top 0.5% RealTrends Verified 2024, CREN, Friday
written updates, the Greeley corner-lot video's 10,000+ views, the sample seller dashboard. Nothing else is claimed.
These readers have never listed with her and may not be thinking about selling: no word about a previous listing.
"""
PAGE = '#custom_field_Custom Field Web Page#'
CAL = 'https://calendly.com/thelittleladysellshomes/30min'
NEWS = 'https://www.thelittleladysellshomes.com/newsletter.html'


def utm(url, code):
    return f'{url}?utm_source=lofty&amp;utm_medium=email&amp;utm_campaign={code}'


def page(code):
    return f'{PAGE}?c={code}'


SAMPLE = 'The home and the numbers in the sample are made up. My sellers get their own, with their home in it.'

EMAILS = [
    # ───────────── HV1, The Little Lady Sells Homes, under $750K ─────────────
    dict(plan='hv1', brand='little', no=1, day=1, code='hv1-d01', subject='What your home is worth today', kicker='Your home',
         pre='A computer can count your bedrooms. It can’t see what you’ve done since you moved in.',
         title=('The number is', 'only half of it.'),
         dek='An online estimate knows your square feet. It doesn’t know your home.',
         body=['When you bought your home, what was the one thing that sold YOU on it?',
               'The backyard? The kitchen? Finally having room for everything you love?',
               'Online estimates start from public records: beds, baths, square feet and the last sale price. They don’t know about the roof you replaced, the basement you finished or the view from your back deck.',
               'That’s usually where a computer’s number and a buyer’s number part ways.'],
         list=('What a record can’t see', [
             ('1', 'Updates.', 'A new kitchen, roof or furnace rarely makes it into public records.'),
             ('2', 'Condition.', 'Two homes with the same floor plan can sell thousands of dollars apart.'),
             ('3', 'The lot.', 'Backing to open space, a bigger yard or room for a shop changes who wants it.')], None),
         action=dict(kind='page', head='Your home has its own page.', text='I made you a private page for your home. Take a look around, and if something’s off, tell me.',
                     href=page('hv1-d01'), label='Take a look at my home'),
         video=('This is what a camera can show that a record can’t. More than 10,000 people have watched this one.', 'MLbFLWZc-j4',
                'A Greeley corner lot, filmed for the backyard'),
         ask=('What would a buyer miss?', 'Reply with one thing you’ve changed or love about your home. I’ll tell you what it might mean for your value.'),
         proof=('Top 0.5%', 'of agents nationwide, RealTrends Verified 2024'),
         close=dict(head='You don’t have to be selling.', text='It’s nice to know what you have. Your page is there whenever you want it.',
                    href=page('hv1-d01'), label='See YOUR home’s page'),
         ps='Thinking about a project? Ask me before you start. Some add value and some only add cost, and I’m happy to tell you which is which.'),

    dict(plan='hv1', brand='little', no=2, day=91, code='hv1-d91', subject='Your equity, this season', kicker='Your numbers',
         pre='Equity in plain English, and what you’d actually keep after a sale.',
         title=('What you’d', 'walk away with.'),
         dek='Equity sounds like a word for bankers. It’s really just the part of your house that’s yours.',
         body=['Equity is what your home would sell for, less what you still owe.',
               'You might use it for your next home. You might use it for nothing at all and just sleep a little better knowing it’s there.',
               'Either way, the number that matters is what you’d actually have left after a sale. That depends on more than the price.'],
         list=('How I’d work it out with you', [
             ('1', 'What it might sell for.', 'Based on what has really sold near you, not a guess.'),
             ('2', 'What it costs to sell.', 'Commission, title, closing costs and anything you’d fix first.'),
             ('3', 'What you keep after negotiating.', 'Repairs, credits and closing dates move the final number. That part is my job.')],
              'I’m a Certified Real Estate Negotiator (CREN). For borrowing against your equity, a lender is the right person to ask.'),
         action=dict(kind='calendly', head='Want to see your numbers?', text='Pick a time and I’ll walk you through what your home might bring and what you’d have left. No packing required.',
                     href=utm(CAL, 'hv1-d91'), label='Walk me through my numbers'),
         video=('What I’d look for in the agent who handles your negotiation, mine included.', 'zFJtZuHf4fQ',
                'How to choose a good agent: look at how they negotiate'),
         ask=None,
         proof=None,
         close=dict(head='Just want the value?', text='Your home’s page is the quickest place to start. Take a look, then reply if something seems high or low.',
                    href=page('hv1-d91'), label='See YOUR home’s page',
                    alt_text='Rather talk first?', alt_href=utm(CAL, 'hv1-d91'), alt_label='Find a time with me'),
         ps=None),

    dict(plan='hv1', brand='little', no=3, day=181, code='hv1-d181', subject='Dreaming, planning, or just curious?', kicker='One word',
         pre='Dreaming, planning or just curious? Any answer is a good one.',
         title=('Which one', 'are you?'),
         dek='One word is plenty. I’ll know what to send you, and what not to.',
         body=['Most homeowners I talk to fall into one of three groups.',
               'None of them is wrong, and none of them means you have to do anything this year.'],
         list=('Pick one', [
             ('1', 'Dreaming.', 'You look at homes online at 10 at night. I’m happy to help you look.'),
             ('2', 'Planning.', 'You have a season in mind. I’ll tell you what I’d do first and what to skip.'),
             ('3', 'Just curious.', 'You’re staying put and you like to know. Good for you.')], None),
         action=dict(kind='reply'),
         video=('If you’re planning, this is how I market a home. If you’re curious, it’s about a minute of what I love doing.', 'nidadH0ZWjU',
                'Little Lady, Big Marketing'),
         ask=('Dreaming, planning or just curious?', 'Hit reply with one word. That’s all I need.'),
         proof=None,
         close=dict(head='Planning? Here’s what you’d see.', text='My sellers get a private dashboard: where their home is showing up, who’s looking, what buyers said and what I’m doing next. I made a sample you can click around.',
                    href=page('hv1-d181-selling'), label='See a sample seller dashboard'),
         ps='The home and the numbers in that sample are made up. My sellers get their own, with their home in it.'),

    dict(plan='hv1', brand='little', no=4, day=271, code='hv1-d271', subject='A year of your home', kicker='This year',
         pre='What you’ve changed this year counts more than you’d think.',
         title=('A lot can change', 'in a year.'),
         dek='New floors? New roof? A dog who redesigned the backyard?',
         body=['What’s changed at your house this year?',
               'If you’ve done some work, reply and tell me. It can change what I’d say your home is worth, and none of it shows up in public records.',
               'And if you like knowing what’s going on around here, that’s what my newsletter is for.'],
         list=None,
         action=dict(kind='newsletter', head='The NoCo newsletter.', text='Twice a month. Local events, places worth trying and what the market is doing, without the jargon. Unsubscribe any time.',
                     href=utm(NEWS, 'hv1-d271'), label='Send me the newsletter'),
         video=('Why I moved away from Loveland, and why I came back.', '2jNGXw5lzAM', 'I moved away from Loveland, and here’s why I’m back'),
         ask=('What did you change this year?', 'Reply and tell me. I’ll take it into account and tell you what I think it did for your value.'),
         proof=None,
         close=dict(head='Your home’s page is still here.', text='It keeps up with sales around you, so it’s worth a look now and then.',
                    href=page('hv1-d271'), label='See YOUR home’s page'),
         ps=None),

    # ───────────── HV2, Signature Property Collection, $750K and up ─────────────
    dict(plan='hv2', brand='signature', no=1, day=1, code='hv2-d01', subject='Where your property stands today', kicker='Your property',
         pre='The part of your property an online estimate can’t see.',
         title=('What a record', 'can’t measure.'),
         dek='The view, the land, the way it felt when you walked in. That’s often what a property like yours is worth.',
         body=['The first time you saw your home, what made you stop?',
               'The view? The land? The way it felt when you walked in?',
               'That’s the part an online estimate has the hardest time with. On a property like yours, it’s often a big part of the value.',
               'I’m Christine Gwinnup with Signature Property Collection. I put together a private page for your property.'],
         list=('Where estimates fall short', [
             ('1', 'Land and outbuildings.', 'A barn, a shop or usable acreage is valued by the buyer who needs it.'),
             ('2', 'Finish and craftsmanship.', 'Records list square feet. They don’t list what those square feet are made of.'),
             ('3', 'Fewer true comparisons.', 'The closest sale may be the wrong one. Picking the right ones takes judgment.')], None),
         action=dict(kind='page', head='Your property has its own page.', text='Take a look, and tell me what it’s missing.',
                     href=page('hv2-d01'), label='See my property page'),
         video=('This is how I show a property like yours: the setting first, then the house.', '2WJPuQvlhxM', 'Life on The Olde Course, Loveland'),
         ask=('What would you never want a buyer to overlook?', 'Reply and tell me. You don’t have to be planning a move. I’d just love to know.'),
         proof=('Top 0.5%', 'of agents nationwide, RealTrends Verified 2024'),
         close=dict(head='No plans to move? That’s fine.', text='It’s good to know where your property stands. Your page is there whenever you want it.',
                    href=page('hv2-d01'), label='View my property page'),
         ps='Considering a project before you ever sell? Ask me first. I’ll tell you which ones tend to pay for themselves.'),

    dict(plan='hv2', brand='signature', no=2, day=91, code='hv2-d91', subject='A refreshed view of your property', kicker='The seller’s side',
         pre='See what selling looks like from the seller’s side.',
         title=('See it from', 'the seller’s side.'),
         dek='Everyone who owns a home should see this once before they hire anyone, including me.',
         body=['Your private page keeps up with sales around you, so it’s worth a look now and then.',
               'While you’re there, I added something new. It’s a sample of what my sellers see when their property is on the market.',
               'You may not need it for years. I still think it’s the right question to ask any agent: how will I know what you’re doing?'],
         list=('What my sellers see', [
             ('1', 'Where it’s showing up.', 'Every place the property is marketed, and how much attention it’s getting.'),
             ('2', 'What buyers said.', 'Showing feedback in writing, so you can reread it any time.'),
             ('3', 'What comes next.', 'A written update every Friday, and the same day anything happens.')], None),
         action=dict(kind='page', head='Click around the sample.', text='The private dashboard my sellers log into, with a made-up property so you can look without seeing anyone’s information.',
                     href=page('hv2-d91-selling'), label='See it from the seller’s side', small=SAMPLE),
         video=None,
         ask=('Which part would matter most to you?', 'Reply and tell me. It helps me know what you’d want to hear about if you ever sell.'),
         proof=None,
         close=dict(head='Your property page keeps up.', text='Recent sales near you are on it. Take a look, then tell me if something seems high or low.',
                    href=page('hv2-d91'), label='View my property page'),
         ps=None),

    dict(plan='hv2', brand='signature', no=3, day=181, code='hv2-d181', subject='Not whether, but when', kicker='A head start',
         pre='Plan the sale long before the sign goes up.',
         title=('Not whether,', 'but when.'),
         dek='Some people know they’ll sell someday. They just haven’t picked the someday.',
         body=['If that’s you, the best thing I can give you is a head start.',
               'A year or two out is the right time to decide which projects are worth doing, which to skip and what season would show your property at its best.',
               'We can talk now and you can do nothing about it for two years. That’s still a good conversation.'],
         list=('What a head start covers', [
             ('1', 'Projects.', 'Which ones buyers pay for, and which ones only cost you.'),
             ('2', 'Timing.', 'Which season shows your property and its views at their best.'),
             ('3', 'Preparation.', 'Surveys, permits and receipts are easier to gather without a deadline.')], None),
         action=dict(kind='calendly', head='Start with a conversation.', text='Thirty minutes, no obligation and no sign in the yard. Just a plan you can keep in a drawer.',
                     href=utm(CAL, 'hv2-d181'), label='Start with a conversation'),
         video=None,
         ask=('Have a year in mind?', 'Reply with it and I’ll tell you what I’d do first.'),
         proof=('CREN', 'Certified Real Estate Negotiator'),
         close=dict(head='Your property page is still here.', text='Watch your value as nearby properties sell, without calling anyone.',
                    href=page('hv2-d181'), label='View my property page'),
         ps=None),

    dict(plan='hv2', brand='signature', no=4, day=271, code='hv2-d271', subject='A year in your property’s value', kicker='This year',
         pre='The deck, the trees, the shop. A record won’t know.',
         title=('What changed', 'this year?'),
         dek='Some of it shows up in public records. Most of it doesn’t.',
         body=['A lot can happen to a property in a year.',
               'The new deck. The trees that finally filled in. The shop you finished.',
               'None of that reaches the public records an online estimate relies on, which is why I ask.'],
         list=('Worth telling me about', [
             ('1', 'Improvements.', 'Kitchens, baths, flooring, finished spaces, outdoor living.'),
             ('2', 'Systems.', 'A new roof, furnace, air conditioning or water heater, with the year.'),
             ('3', 'Repairs you made after a storm.', 'Especially anything with paperwork or a warranty.')], None),
         action=dict(kind='reply'),
         video=('Why I moved away from Loveland, and why I came back.', '2jNGXw5lzAM', 'I moved away from Loveland, and here’s why I’m back'),
         ask=('What’s different about your place this year?', 'Reply and tell me. I’ll take it into account and tell you what I think it did for your value.'),
         proof=None,
         close=dict(head='Like knowing what’s happening nearby?', text='I write a Northern Colorado newsletter twice a month: the market in plain English, and what’s going on around you.',
                    href=utm(NEWS, 'hv2-d271'), label='Send me the newsletter',
                    alt_text='Or see where your property stands:', alt_href=page('hv2-d271'), alt_label='View my property page'),
         ps=None),
]

# gen_hv.py expects video as (videoId, line, caption); the copy above lists (line, videoId, caption). Normalise here.
for _m in EMAILS:
    if _m.get('video'):
        line, vid, cap = _m['video']
        _m['video'] = (vid, line, cap)
