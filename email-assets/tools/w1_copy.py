"""Copy for W1 – Warm Seller (Lofty plan 1086427), the Little Lady magazine layout. Drafts for Christine's review.

Who gets W1: homeowners her Seller Intelligence board marks Warm (score 40+ or recent activity) who are NOT expired
sellers and NOT in the luxury lane. They have never listed with her and may only be curious. Never tell them they were
scored or watched. Subjects and days are the live ones (1, 5, 11, 21, 36), so the loader only swaps bodies.

Facts used are ones already approved in the live emails: 100 five-star reviews, in Northern Colorado since 1999,
Top 0.5% RealTrends Verified 2024, CREN, written Friday updates, the sample seller dashboard, 12,700+ followers,
the Greeley corner-lot video's 10,000+ views. No home-page link: W1 leads may not carry the page field.
"""
CAL = 'https://calendly.com/thelittleladysellshomes/30min'
SEARCH = 'https://www.thelittleladysellshomes.com/search-homes.html'
SOLD = 'https://www.thelittleladysellshomes.com/sold-homes-map.html'


def utm(url, code):
    return f'{url}?utm_source=lofty&amp;utm_medium=email&amp;utm_campaign={code}'


EMAILS = [
    dict(plan='w1', brand='little', no=1, day=1, code='w1-d01', subject='A question about your home', kicker='One question',
         pre='Not a sales pitch. Just one question, and any answer is a good one.',
         title=('One question,', 'no pressure.'),
         dek='Whatever your answer is, it’s a good one. I just like to ask.',
         body=['I work with homeowners all over Northern Colorado, and the most useful conversations I have start with one simple question.',
               'Is selling something you’ve thought about for the next year or two?',
               'Maybe it’s a bigger yard, a smaller house, a different town, a change in plans or just a number you’d like to know. Whatever the reason, it helps to know where you stand before you decide anything.'],
         list=('Three good answers', [
             ('1', '“Not really.”', 'Perfectly fine. I’ll send the occasional useful note and stay out of your way.'),
             ('2', '“Someday.”', 'I’ll tell you what I’d do first, and what I’d skip, so you’re ready when someday comes.'),
             ('3', '“Maybe this year.”', 'Let’s talk. Fifteen minutes and you’ll know your options.')], None),
         action=dict(kind='reply'),
         video=('MLbFLWZc-j4', 'This is how I market a home. More than 10,000 people have watched this one.',
                'A Greeley corner lot, filmed for the backyard'),
         ask=('Which one are you?', 'Just reply with 1, 2 or 3. One number is plenty.'),
         proof=('100', 'five-star reviews from people I’ve helped buy and sell'),
         close=dict(head='Rather talk it through?', text='Pick a time that works for you. No forms, no pressure, and nothing to sign.',
                    href=utm(CAL, 'w1-d01'), label='Find a time with me'),
         ps='You can always call or text me at 303-709-4262.'),

    dict(plan='w1', brand='little', no=2, day=5, code='w1-d05', subject='What your home is worth right now', kicker='Your number',
         pre='Online estimates can’t see your updates, your lot or your street.',
         title=('A real number,', 'not a guess.'),
         dek='Online estimates start from public records. Buyers start from your front door.',
         body=['Online estimates know your beds, baths and square feet. They don’t know about the roof you replaced, the basement you finished or the way the light comes into your kitchen.',
               'That’s why they can miss by tens of thousands of dollars, in either direction.',
               'I’ll put together a real number for you, built from what homes like yours have actually sold for near you. It’s free, it takes me a few minutes, and you can do whatever you like with it.'],
         list=('What goes into it', [
             ('1', 'Real sales near you.', 'Homes like yours that closed, not just homes that are listed.'),
             ('2', 'What you’ve done.', 'Updates, condition and the lot, the things a record can’t see.'),
             ('3', 'What you’d keep.', 'The price is half of it. I’ll show you what you’d walk away with after costs.')], None),
         action=dict(kind='calendly', head='Want your number?', text='Reply “value” and I’ll send it, or pick a time and I’ll walk you through it.',
                     href=utm(CAL, 'w1-d05'), label='Walk me through my number',
                     small='Just curious is a perfectly good reason to ask.'),
         video=None,
         ask=None,
         proof=('Top 0.5%', 'of agents nationwide, RealTrends Verified 2024'),
         close=dict(head='See what sold near you.', text='My sold-homes map shows the homes I’ve helped sell across Northern Colorado.',
                    href=utm(SOLD, 'w1-d05'), label='Open the sold-homes map'),
         ps='If you’ve made an update you’re proud of, tell me about it when you reply. It might matter more than you think.'),

    dict(plan='w1', brand='little', no=3, day=11, code='w1-d11', subject='Selling on your timeline', kicker='Your timing',
         pre='Some people have years. Some have weeks. Either way, the plan starts the same.',
         title=('Your timeline,', 'not mine.'),
         dek='Whether you have a year or a few weeks, selling well starts with knowing the order of things.',
         body=['Some people I help have a year or more to plan. Others need to move sooner than they expected. Both want the same thing: to know their options, what to fix, and how to line up the next home.',
               'A good plan is mostly about order. Know your numbers first, do only what pays you back, and set your date before anything else sets it for you.'],
         list=('How I’d plan it with you', [
             ('1', 'Pick the timing.', 'Some moves can wait for the best season and some can’t. Either way, we choose it on purpose.'),
             ('2', 'Line up the next home.', 'Sell first, buy first or both at once. Each has a way to make it work.'),
             ('3', 'Know how you’ll hear from me.', 'Once you’re listed, a written update every Friday, and the same day anything happens.')], None),
         action=dict(kind='calendly', head='Want a plan on paper?', text='Pick a time and we’ll sketch your timeline together, whether it’s next spring or next month.',
                     href=utm(CAL, 'w1-d11'), label='Sketch my timeline'),
         video=('2jNGXw5lzAM', 'Why I moved away from Loveland, and why I came back.', 'I moved away from Loveland, and here’s why I’m back'),
         ask=None,
         proof=('Since 1999', 'living in and selling homes across Northern Colorado'),
         close=dict(head='Buying next?', text='Start looking at homes now, with no one calling you about it.',
                    href=utm(SEARCH, 'w1-d11'), label='Search homes in Northern Colorado'),
         ps='Thinking about moving somewhere smaller, bigger or closer to family? Reply and tell me where. I’ll send you what’s there.'),

    dict(plan='w1', brand='little', no=4, day=21, code='w1-d21', subject='Updates worth doing, and ones to skip', kicker='Before you spend',
         pre='Paint and lighting usually pay off. A big remodel often doesn’t.',
         title=('Spend a little,', 'not a lot.'),
         dek='The projects that pay you back are usually the cheap ones.',
         body=['Before a sale, it’s tempting to fix everything. Most of the time, you shouldn’t. And sometimes the right answer is to spend nothing at all.',
               'Buyers notice clean, bright and cared for. They rarely pay you back for a brand new kitchen, and plenty of homes sell well exactly as they are when the price is right.',
               'Telling you which projects to skip is one of the most useful things I can do, and it costs you nothing.'],
         list=('Usually worth it', [
             ('1', 'Paint and light.', 'Neutral walls and bright bulbs change how every room photographs.'),
             ('2', 'Small repairs.', 'Drips, sticky doors and cracked outlet covers are what inspectors write down.'),
             ('3', 'The front door.', 'Buyers decide a lot before they step inside.')],
              'Usually not: a full kitchen or bath remodel right before you list. Not sure? Ask me before you spend a dollar.'),
         action=dict(kind='reply'),
         video=('SAZceZQJrAs', 'Here’s what a home looks like when the small things are done right.', 'A cute Windsor home, ready for buyers'),
         ask=('Got a project in mind, or none at all?', 'Reply and tell me what you’re thinking. I’ll give you an honest yes or no, including “leave it alone.”'),
         proof=('CREN', 'Certified Real Estate Negotiator, so repairs and credits get handled well when it’s time'),
         close=dict(head='Rather walk through it together?', text='I’m happy to come see your home and give you a short, honest list.',
                    href=utm(CAL, 'w1-d21'), label='Find a time with me'),
         ps=None),

    dict(plan='w1', brand='little', no=5, day=36, code='w1-d36', subject='Should I keep you posted?', kicker='Your street',
         pre='Every sale on your street nudges your value. Want to hear about them?',
         title=('When a neighbor sells,', 'you should know.'),
         dek='Every sale near you moves your value a little. I can tell you when it happens.',
         body=['Would it help if I let you know when a home near you sells, and what it might mean for yours?',
               'It’s the easiest way to watch your value without checking a website every week. You’d hear what sold, roughly what it brought, and whether it moves your number up or down.',
               'If you’d like that, just reply “yes.” If you’d rather not, that’s fine too.'],
         list=('What you’d get from me', [
             ('1', 'What sold.', 'Homes near you that actually closed, in plain English.'),
             ('2', 'What it means.', 'Whether it helps or hurts your value, and why.'),
             ('3', 'Nothing pushy.', 'Just the news. You decide if and when you ever want to do anything with it.')], None),
         action=dict(kind='reply'),
         video=('kdR6wbWPMQU', 'This is how buyers first meet a home I list: on video, before they ever see it in person.',
                'A Windsor home, filmed the way buyers first see it'),
         ask=('Want the updates?', 'Reply “yes” and I’ll start keeping you posted on homes that sell near you.'),
         proof=('12,700+', 'followers on Facebook, Instagram, YouTube and TikTok see the homes I market'),
         close=dict(head='Questions about your home?', text='Any time something comes up, call, text or reply. I’ll get back to you.',
                    href=utm(CAL, 'w1-d36'), label='Find a time with me'),
         ps='Prefer a conversation to an email? Call or text 303-709-4262.'),
]
