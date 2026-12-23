"""Dec 23 2026 rewrite of the two lowest-opened emails, for Christine's review: HV1 email 1 and RE-1 email 3.
Same plans, days, codes, videos and links as the live versions; new subject, preview line, cover and opening."""
CAL = 'https://calendly.com/thelittleladysellshomes/30min?utm_source=lofty&amp;utm_medium=email&amp;utm_campaign=re1-d22'
SEARCH = 'https://www.thelittleladysellshomes.com/search-homes.html?utm_source=lofty&amp;utm_medium=email&amp;utm_campaign=re1-d22'
PAGE = '#custom_field_Custom Field Web Page#?c=hv1m-01'

EMAILS = [
    dict(plan='hv1', brand='little', no=1, day=0, code='hv1m-01', kicker='Your home',
         subject='I made a page just for your home', match_subject='What your home is worth today',
         pre='Take a look, then tell me what a computer would never know about it.',
         title=('A page just for', 'your home.'),
         dek='It knows your square feet. You know the rest.',
         order='action',
         body=['I made a private page for your home. It has recent sales near you, and when there are enough of them, an estimate of what your home could sell for today.',
               'If there’s no number on yours, ask me and I’ll work it out myself.'],
         action=dict(kind='page', head='Go see what it says.', text='It’s only about your home, and there’s nothing to sign up for.',
                     href=PAGE, label='Take a look at my home'),
         list=('What it can’t see', [
             ('1', 'Updates.', 'A new kitchen, roof or furnace rarely makes it into public records.'),
             ('2', 'Condition.', 'Two homes with the same floor plan can sell thousands of dollars apart.'),
             ('3', 'The lot.', 'Backing to open space, a bigger yard or room for a shop changes who wants it.')], None),
         video=('MLbFLWZc-j4', 'This is what a camera can show that a record can’t. More than 10,000 people have watched this one.',
                'A Greeley corner lot, filmed for the backyard'),
         ask=('What sold YOU on your home?', 'The backyard? The kitchen? Finally having room for everything you love? Reply with one thing you love or one thing you’ve changed. I’ll tell you what it might mean for your value.'),
         proof=('Top 0.5%', 'of agents nationwide, RealTrends Verified 2024'),
         close=dict(head='You don’t have to be selling.', text='It’s nice to know what you have. Your page is there whenever you want it.',
                    href=PAGE, label='See YOUR home’s page'),
         ps='Thinking about a project? Ask me before you start. Some add value and some only add cost, and I’m happy to tell you which is which.'),

    dict(plan='re1', brand='little', no=3, day=22, code='re1-d22', kicker='Your next move',
         subject='Where would you move next?', match_subject='Buying, selling or both?',
         pre='Just reply with a town. I’ll tell you what homes there are going for.',
         title=('Where would you', 'go next?'),
         dek='A different town, more room, or less to take care of. Dreaming counts.',
         order='ask',
         body=['If you could pick your next place anywhere in Northern Colorado, where would it be?',
               'Maybe it’s a town you’ve always liked. Maybe it’s your same town with a bigger garage.'],
         ask=('Name the town.', 'Reply with a town, and whether you’d be buying, selling or both. I’ll tell you what homes there are going for and what I’d do first.'),
         list=('If you have a home to sell too', [
             ('1', 'Sell first.', 'You know your number before you shop. You may need a short in-between plan.'),
             ('2', 'Buy first.', 'You move once. It takes the right financing, and a lender can tell you if it fits.'),
             ('3', 'Line them up.', 'Both closings land within days of each other. It takes the most negotiating, and that’s my job.')],
              'I’m a Certified Real Estate Negotiator (CREN). Every seller gets a written update from me every Friday.'),
         action=dict(kind='calendly', head='Want to map out your move?', text='Pick a time and we’ll sketch it together. You don’t have to be ready, just curious.',
                     href=CAL, label='Map out my move'),
         video=('kdR6wbWPMQU', 'This is how buyers first meet a home I list: on video, before they ever see it in person.', 'A Windsor home, filmed the way buyers first see it'),
         proof=('12,700+', 'followers on Facebook, Instagram, YouTube and TikTok see the homes I market'),
         close=dict(head='Just looking for now?', text='Browse homes across Northern Colorado, with no one calling you about it.', href=SEARCH, label='Search homes'),
         ps='Prefer a conversation to an email? Call or text 303-709-4262.'),
]
