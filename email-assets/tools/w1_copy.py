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
               'Maybe it’s a bigger yard, a smaller house, a different town or a change in plans. Whatever the reason, three numbers answer most of it: what your home would sell for, what you’d keep after costs, and what the next place would cost. I can get you all three, and knowing them commits you to nothing.'],
         list=('Three good answers', [
             ('1', '“Not really.”', 'Perfectly fine. I’ll send the occasional useful note and stay out of your way.'),
             ('2', '“Someday.”', 'I’ll tell you what I’d do first, and what I’d skip, so you’re ready when someday comes.'),
             ('3', '“Maybe this year.”', 'Let’s talk. Fifteen minutes and you’ll know your options.')], None),
         action=dict(kind='reply'),
         video=('JMsOXf8gg4Y', 'This is how I market a home, at every price. Buyers meet it on video before they ever see it in person.',
                'An affordable Eaton home, filmed the way buyers first see it'),
         ask=('Which one are you?', 'Just reply with 1, 2 or 3. One number is plenty.'),
         proof=('100', 'five-star reviews from people I’ve helped buy and sell'),
         close=dict(head='Rather talk it through?', text='Pick a time that works for you. No forms, no pressure, and nothing to sign.',
                    href=utm(CAL, 'w1-d01'), label='Find a time with me'),
         ps='You can always call or text me at 303-709-4262.'),

    dict(plan='w1', brand='little', no=2, day=5, code='w1-d05', subject='What your home is worth right now', kicker='Your number',
         pre='Online estimates can’t see your updates, your lot or your street.',
         title=('A real number,', 'not a guess.'),
         dek='Online estimates start from public records. Buyers start from your front door.',
         body=['Online estimates work from public records. They can’t see the condition of your home, how your lot sits or what your street is like, and buyers pay for all three.',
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
         ps='One date worth knowing: in odd years, Colorado counties mail new property values by May 1, and appeals are due by June 8. A real number makes that notice easy to check.'),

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
         video=('MDfyzESb1Yk', 'Wondering where you’d go next? Here’s a little Loveland, and a home I filmed there.', 'Why Loveland is the Sweetheart City, plus a home tour'),
         ask=None,
         proof=('Since 1999', 'in Northern Colorado'),
         close=dict(head='Buying next?', text='Start looking at homes now, with no one calling you about it.',
                    href=utm(SEARCH, 'w1-d11'), label='Search homes in Northern Colorado'),
         ps='Thinking about moving somewhere smaller, bigger or closer to family? Reply and tell me where. I’ll send you what’s there.'),

    dict(plan='w1', brand='little', no=4, day=21, code='w1-d21', subject='Updates worth doing, and ones to skip', kicker='Before you spend',
         pre='Paint and lighting usually pay off. A big remodel often doesn’t.',
         title=('Spend a little,', 'not a lot.'),
         dek='The projects that pay you back are usually the cheap ones.',
         body=['Before a sale, it’s tempting to fix everything. Most of the time, you shouldn’t. And sometimes the right answer is to spend nothing at all.',
               'Buyers notice clean, bright and cared for, and plenty of homes sell well exactly as they are when the price is right.',
               'Telling you which projects to skip is one of the most useful things I can do, and it costs you nothing.'],
         list=('Usually skip', [
             ('1', 'The big remodel.', 'A new kitchen or bath right before you list rarely comes back to you in full.'),
             ('2', 'Brand new everything.', 'New carpet and appliances can usually wait. A deep clean often does as much for the photos.'),
             ('3', 'Guessing.', 'Ask me before you spend a dollar. Sometimes the right answer is to leave it alone.')],
              'Usually worth it: fresh paint, bright light and the small repairs inspectors write down.'),
         action=dict(kind='reply'),
         video=('SAZceZQJrAs', 'Here’s what a home looks like when the small things are done right.', 'A cute Windsor home, ready for buyers'),
         ask=('Got a project in mind, or none at all?', 'Reply and tell me what you’re thinking. I’ll give you an honest yes or no, including “leave it alone.”'),
         proof=('CREN', 'Certified Real Estate Negotiator, so repairs and credits get handled well when it’s time'),
         close=dict(head='Rather walk through it together?', text='I’m happy to come see your home and give you a short, honest list.',
                    href=utm(CAL, 'w1-d21'), label='Find a time with me'),
         ps=None),

    dict(plan='w1', brand='little', no=5, day=36, code='w1-d36', subject='Should I keep you posted?', kicker='Staying in touch',
         pre='A short letter once a month about your home. Nothing to sign up for.',
         title=('Once a month,', 'about your home.'),
         dek='Short, useful, and you can reply to any of them with a question.',
         body=['I’d like to keep you posted, so from here on you’ll get a short letter from me once a month about your home: what it’s likely worth, what’s worth fixing and what’s worth leaving alone.',
               'It’s an easy way to keep an eye on your biggest asset without checking a website every week, and you can reply to any of them with a question.',
               'You don’t need to do anything to get it.'],
         list=('What you’d get from me', [
             ('1', 'Your value.', 'Where your home likely stands, and why.'),
             ('2', 'Useful projects.', 'What pays you back before a sale, and what doesn’t.'),
             ('3', 'Nothing pushy.', 'Just the news. You decide if and when you ever want to do anything with it.')], None),
         action=dict(kind='reply'),
         video=('kdR6wbWPMQU', 'This is how buyers first meet a home I list: on video, before they ever see it in person.',
                'A Windsor home, filmed the way buyers first see it'),
         ask=('Watching another street?', 'Reply with the street or neighborhood, maybe where family lives or where you’d like to be next, and I’ll send you what sells there.'),
         proof=('12,700+', 'followers on Facebook, Instagram, YouTube and TikTok see the homes I market'),
         close=dict(head='Questions about your home?', text='Any time something comes up, call, text or reply. I’ll get back to you.',
                    href=utm(CAL, 'w1-d36'), label='Find a time with me'),
         ps='Prefer a conversation to an email? Call or text 303-709-4262.'),
]
