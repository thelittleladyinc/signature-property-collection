"""D1 Database Reactivation (827458), R2 RealScout Home Value Check (1086424) and LIST Listing Inquiry (1069134):
magazine-style drafts for Christine's review (Dec 21, 2026, her "lets do all of D1 R2 List").

Written to the expired emails' standard: each email gives the reader something they can use, shows one of her
strengths without bragging, and never repeats itself. Same number of emails and same timing as the live plans.
Rules: no exclamation points, nothing against other agents, no invented facts or stories, no lender named,
general guidance hedged, no "last note" or other ending wording (each plan ends by handing owners to monthly
Home Value). Only facts already approved in live emails: CREN, Top 0.5% RealTrends Verified 2024.
R2 people may not have a home page yet, so R2 links Calendly and replies instead of the home page.
"""
from hv_copy import CAL, NEWS, utm
from hv_monthly_copy import M, TOP, CREN

SEARCH = 'https://www.thelittleladysellshomes.com/search-homes.html'
L = 'little'


def cal(code, head='Rather talk it through?', text='Pick a time that suits you. Twenty minutes is usually plenty.', label='Pick a time to talk'):
    return dict(head=head, text=text, href=utm(CAL, code), label=label)


def search(code, head='See what’s out there.', text='Browse homes across Northern Colorado, then tell me which ones catch your eye.',
           label='Browse Northern Colorado homes'):
    return dict(head=head, text=text, href=utm(SEARCH, code), label=label)


D1 = [
    M('d1', L, 1, 'd1-01', 'Is a move still on your mind?', 'Checking in',
      'Buying, selling, both, or not right now. Any answer helps.', ('Where are', 'you now?'),
      'It has been a while. I’d like whatever I send you next to fit where you are today.',
      ['It’s Christine Gwinnup with The Little Lady Sells Homes. We crossed paths a while back, and plans have a way of changing.',
       'Maybe you’re still thinking about a move. Maybe you made one. Maybe it’s on the back burner. Each of those is a fine answer, and each one changes what’s useful to you.'],
      list=('What I can help with right now', [
          ('1', 'If you own a home.', 'What it might sell for today, based on real sales near you, not an online guess.'),
          ('2', 'If you’re buying.', 'A saved search that sends you new homes as they come on, with your must-haves built in.'),
          ('3', 'If it’s both.', 'Which order makes sense, selling or buying first, with your numbers.')], None),
      ask=('Which one fits?', 'Reply with one word: buying, selling, both, or not now. That’s all I need to send the right things.'),
      close=search('d1-01')),

    M('d1', L, 2, 'd1-02', 'Money, timing, or the work of moving?', 'What’s in the way',
      'Most moves stall on one of three things.', ('What’s really', 'in the way?'),
      'When a move keeps getting pushed back, it’s usually one of three things.',
      ['The money: not knowing what you could sell for, what you could buy, or what it all costs in between.',
       'The timing: school, work, a lease, a family plan that has to land first.',
       'The work: the sorting, the repairs, the showings, the boxes.',
       'Each one gets smaller once it has a plan. You don’t have to solve the whole move before asking for help with one piece of it.'],
      ask=('Which one is it for you?', 'Reply with money, timing or work, and I’ll help with that one first. Next time I’ll send a simple first step for each.'),
      proof=TOP, close=cal('d1-02')),

    M('d1', L, 3, 'd1-03', 'Start with the part that feels hardest', 'First steps',
      'One small step for each of the three.', ('One step', 'at a time.'),
      'Here’s a first step for each. Pick the one that matches what’s holding you back.',
      ['None of these takes more than an evening. Each one turns a vague worry into something you can look at.'],
      list=('Your first step', [
          ('1', 'If it’s the money.', 'Separate the one-time costs (moving, closing, repairs) from the monthly ones (payment, taxes, insurance, HOA). If you own, I can show you what homes like yours have sold for recently.'),
          ('2', 'If it’s the timing.', 'Write down what has to happen before you could move, then work backward from the date that matters most. Most plans have more room in them than they feel like they do.'),
          ('3', 'If it’s the work.', 'Pick the one task that would make everything else easier. Usually it’s one closet, one room or one repair. Start there.')],
           'For the money side, talk with a lender you choose about what you can comfortably carry.'),
      ask=('Want help with your first step?', 'Reply and tell me which one you picked. I’ll help you get it done.'),
      proof=CREN, close=cal('d1-03', 'Rather do it together?', 'Pick a time and we’ll sketch your first steps with your real numbers.', 'Pick a time to talk')),

    M('d1', L, 4, 'd1-04', 'Whenever the timing feels right', 'Your pace',
      'Tell me a later date, or reply with a question whenever it helps.', ('Your timing,', 'your pace.'),
      'No rush on any of this.',
      ['If a move is a ways off, tell me roughly when and I’ll check back then.',
       'If something is on your mind now, reply with what you need and I’ll help you sort it out.',
       'In the meantime, two easy ways to stay in the loop without lifting a finger.'],
      list=('Stay in the loop', [
          ('1', 'A saved search.', 'New homes and price changes in the towns you choose, sent to you as they happen.'),
          ('2', 'My NoCo newsletter.', 'Twice a month: what’s happening around Northern Colorado, and the real estate worth knowing.')], None),
      ask=('When should I check back?', 'Reply with a month, a season or a year. I’ll put it on my calendar.'),
      close=dict(head='Keep up with Northern Colorado.', text='My twice-monthly letter covers local life, events and the real estate worth knowing.',
                 href=utm(NEWS, 'd1-04'), label='Read the NoCo newsletter')),
]

R2 = [
    M('r2', L, 1, 'r2-01', 'About your home value estimate', 'Your value',
      'An online number is a start. Here’s what it can’t see.', ('A number', 'is a start.'),
      'You checked your home’s value. Here’s what an online estimate can and can’t tell you.',
      ['Online estimates work from public records and nearby sales. They’re a fair starting point.',
       'What they can’t see is inside your home and right outside it. That’s where most of the difference is, and it can run in either direction.'],
      list=('What an estimate misses', [
          ('1', 'Your updates.', 'A new roof, kitchen or windows rarely show up in public records.'),
          ('2', 'Your lot.', 'A backyard that backs to open space and one that backs to a busy road read the same to a computer.'),
          ('3', 'Your street.', 'Two homes a few blocks apart can sell very differently.'),
          ('4', 'Condition.', 'How the home has been cared for is one of the first things buyers notice.')], None),
      action=dict(kind='calendly', head='Want a real number?', text='I’ll put together a free value review from what homes like yours have actually sold for nearby. No obligation, and you don’t have to be planning to sell.',
                  href=utm(CAL, 'r2-01'), label='Ask for my value review'),
      ask=('Rather do it by email?', 'Reply with anything you’ve updated since you bought. I’ll fold it into your review.'),
      close=cal('r2-01', 'Questions about your number?', 'Pick a time and I’ll walk you through what’s driving it.', 'Pick a time to talk')),

    M('r2', L, 2, 'r2-02', 'What’s moving prices on your street', 'Your street',
      'Three numbers that say more than any estimate.', ('Three numbers', 'that matter.'),
      'When I look at a home’s value, three numbers do most of the talking.',
      ['They come from the homes closest to yours, so they say more about your home than a county-wide average ever could.'],
      list=('The three numbers', [
          ('1', 'Recent sales nearby.', 'What similar homes actually closed for, not what they were listed at.'),
          ('2', 'Days on market.', 'How long those homes took to sell. It shows how much room buyers feel they have.'),
          ('3', 'Homes for sale now.', 'How many similar homes a buyer could choose from today.')],
           'Together they show whether buyers or sellers have more room to negotiate on your street right now.'),
      ask=('Want your three numbers?', 'Reply and I’ll send them for your neighborhood. It takes me a few minutes.'),
      proof=TOP, close=cal('r2-02')),

    M('r2', L, 3, 'r2-03', 'Is there a plan behind the number?', 'Your plans',
      'Curious, planning a project, or thinking about a move. All good reasons.', ('What’s the', 'number for?'),
      'People check their home’s value for all kinds of reasons, and each one asks a different question.',
      ['Knowing why you looked helps me give you the part that’s actually useful.'],
      list=('Which sounds like you?', [
          ('1', 'Just curious.', 'Fair enough. Your number will keep changing, and it’s worth a look now and then.'),
          ('2', 'Planning a project.', 'The question is which updates would add value and which mostly add enjoyment. Both are fine to know going in.'),
          ('3', 'Thinking about a move.', 'Then the useful number is what you could walk away with after costs, and the timing that fits your life.'),
          ('4', 'Thinking about your equity.', 'Your value minus what you owe. Talk with a lender of your choice about what your options are.')], None),
      ask=('Which one is it?', 'Reply with the number. I’ll send you what fits.'),
      close=cal('r2-03', 'Thinking about a move?', 'Pick a time and I’ll walk you through what selling would look like for you: timing, what to fix, and what you could expect to walk away with.', 'Pick a time to talk')),

    M('r2', L, 4, 'r2-04', 'Before you spend money on the house', 'Projects',
      'Some projects pay you back. Some are just for you.', ('Before you', 'spend.'),
      'The project that adds the most value is often the least exciting one.',
      ['Buyers notice condition before they notice finishes. A sound roof and a working furnace can matter more than a new backsplash.',
       'If you’re planning to stay for years, do what you’ll enjoy. If a sale might be in the next year or two, it’s worth asking first.'],
      list=('Usually worth it before a sale', [
          ('1', 'Fix what’s broken.', 'Leaks, cracked windows, doors that stick. Buyers read small problems as signs of bigger ones.'),
          ('2', 'Paint.', 'Neutral and fresh, especially in the rooms buyers see first.'),
          ('3', 'Light and clean.', 'Working bulbs, open blinds, clean carpets. Cheap, and it shows in photos.')],
           'Usually not worth starting right before a sale: a full kitchen or bath remodel. Ask me first, and I’ll tell you what buyers near you are paying for.'),
      ask=('What’s on your list?', 'Reply with the project you’re thinking about. I’ll tell you how buyers around here tend to see it.'),
      close=cal('r2-04', 'Want a second opinion first?', 'Pick a time and we’ll go through your list room by room.', 'Pick a time to talk')),

    M('r2', L, 5, 'r2-05', 'What would make the number worth acting on?', 'Your number',
      'A number you’d act on is a number worth watching.', ('Your number,', 'your call.'),
      'Most homeowners have a number in mind, even if they’ve never said it out loud.',
      ['The number that would make a move worth it. Or the payment that would make the next home work.',
       'If you tell me yours, I can tell you how close today’s sales are to it, and what might close the gap.'],
      ask=('What’s your number?', 'Reply with it, even a rough one. It stays between us.'),
      proof=CREN, close=cal('r2-05', 'Rather talk it through?', 'Pick a time and we’ll look at where your home stands against the number you have in mind.', 'Pick a time to talk')),
]

LIST = [
    M('list', L, 1, 'list-01', 'About the home you asked about', 'Your question',
      'I’m checking the details for you now.', ('About that', 'home.'),
      'Thank you for asking about the home. I’m checking the current details now.',
      ['Listings change fast. Before I answer, I confirm that the home is still available and that the details are current, so you aren’t chasing something that’s already under contract.',
       'If you already told me what you want to know, I’m working on it. If not, reply and tell me.'],
      list=('What I can find out for you', [
          ('1', 'Is it still available?', 'And whether anyone else is already looking hard at it.'),
          ('2', 'What it would cost you.', 'Taxes, HOA and any metro district fees, beside the price.'),
          ('3', 'What the photos don’t show.', 'The street, the neighbors, the age of the roof and furnace.'),
          ('4', 'When you could see it.', 'I’ll set up a time that works for you.')], None),
      action=dict(kind='calendly', head='Want to see it in person?', text='Pick a time that suits you and I’ll arrange the showing.',
                  href=utm(CAL, 'list-01'), label='Pick a showing time'),
      ask=('What would you like to know first?', 'Reply with your question. I’ll get you a straight answer.'),
      close=search('list-01', 'Want to see a few more?', 'Browse similar homes across Northern Colorado and send me any that catch your eye.', 'Browse similar homes')),

    M('list', L, 2, 'list-02', 'A few homes like it, to compare', 'Compare',
      'One home is a guess. Three show you the market.', ('Compare', 'before you choose.'),
      'Whether or not that home is the one, a couple of others beside it will tell you a lot.',
      ['Seeing two or three similar homes side by side shows you what a fair price looks like, which features cost extra, and which ones you’d trade away.',
       'If the home you asked about isn’t the right fit, what you liked about it is still useful. It tells me what to look for next.'],
      list=('What to compare', [
          ('1', 'Price per square foot.', 'A quick way to see which home is priced high or low for its size.'),
          ('2', 'Monthly cost.', 'Taxes, HOA and utilities can change the picture more than the price does.'),
          ('3', 'Location.', 'Commute, noise and the walk to the park. Hard to change later.')], None),
      ask=('What did you like about that home?', 'Reply with one or two things. I’ll send you a few homes that have them.'),
      proof=CREN, close=search('list-02', 'Set up your search.', 'Save a search with what you liked and new homes will come to you as they list.', 'Set up my saved search')),
]

for _m in D1: _m['masthead'] = 'A Note From Christine'
for _m in LIST: _m['masthead'] = 'Your Home Search'
EMAILS = D1 + R2 + LIST
