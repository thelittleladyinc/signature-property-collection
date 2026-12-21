"""Eight new emails per brand for the monthly Home Value track (expired sellers after their 12 expired emails).

HM1 = Little Lady (under $900K / no acreage), HM2 = Signature. The monthly year interleaves these with the four HV emails.
Rules: written for someone whose home was listed before, never "just came off the market", never about the last agent.
Only facts already approved in the live emails are claimed; general guidance is hedged ("often", "usually").
"""
from hv_copy import PAGE, CAL, NEWS, utm, page, SAMPLE

TOP = ('Top 0.5%', 'of agents nationwide, RealTrends Verified 2024')
CREN = ('CREN', 'Certified Real Estate Negotiator')


def M(plan, brand, no, code, subject, kicker, pre, title, dek, body, **kw):
    d = dict(plan=plan, brand=brand, no=no, day=None, code=code, subject=subject, kicker=kicker, pre=pre, title=title, dek=dek, body=body,
             list=None, action=dict(kind='reply'), video=None, ask=None, proof=None, ps=None)
    d.update(kw)
    return d


def pg_close(code, sig=False):
    return dict(head='Your property page is still here.' if sig else 'Your home’s page is still here.',
                text='It keeps up with sales around you, so it’s worth a look now and then.',
                href=page(code), label='View my property page' if sig else 'See YOUR home’s page')


EMAILS = [
    # ───────────── HM1, Little Lady ─────────────
    M('hm1', 'little', 1, 'hm1-01', 'The small fixes buyers notice first', 'Small fixes',
      'Cheap fixes buyers mention on the way out.', ('Buyers notice', 'the little things.'),
      'Not the kitchen. The door that sticks and the bulb that’s out.',
      ['Big projects get the attention. Small ones get the comments.',
       'When buyers walk through a home, the things they mention on the way out are usually small: a dripping faucet, a scuffed wall, a smell they can’t place.',
       'Each one is cheap to fix. Together they make a buyer wonder what else was skipped.'],
      list=('My short list', [
          ('1', 'Light.', 'Every bulb working, the same color, blinds open.'),
          ('2', 'Doors and drawers.', 'Nothing that sticks, squeaks or won’t latch.'),
          ('3', 'Paint touch-ups.', 'Scuffs at hand height, around switches and in the hallway.'),
          ('4', 'Caulk and grout.', 'Fresh lines in the kitchen and baths read as cared for.')], None),
      ask=('What’s on your list?', 'Reply with the one thing at your house you keep meaning to fix. I’ll tell you if it’s worth doing before a sale, or if a buyer won’t care.'),
      proof=TOP, close=dict(head='Curious what it all adds up to?', text='Recent sales near you are on your home’s page. Take a look, then tell me what you’d fix first.', href=page('hm1-01'), label='See YOUR home’s page'),
      ps='None of this needs a contractor. Most of it is a Saturday.'),

    M('hm1', 'little', 2, 'hm1-02', 'Selling and buying at the same time', 'Your next home',
      'Sell first, buy first, or both at once. Each one has a catch.', ('Sell first', 'or buy first?'),
      'It’s the question everyone with a next home in mind asks me, and there isn’t one right answer.',
      ['If your next move means selling this home and buying another, the order matters.',
       'Each way works. Each one asks you to give something up, and the right one depends on your money, your timing and how much uncertainty you can live with.'],
      list=('The three usual ways', [
          ('1', 'Sell first.', 'You know exactly what you have to spend. You may need somewhere to land in between.'),
          ('2', 'Buy first.', 'You move once. You may carry two payments for a while.'),
          ('3', 'Both at once.', 'An offer that depends on your sale. It can work, and it takes careful negotiating to get accepted.')],
           'Talk with a lender early about what you can carry.'),
      action=dict(kind='calendly', head='Want to map out your order?', text='Pick a time and we’ll sketch it with your numbers: what your home might bring, the timing and where the risk sits.',
                  href=utm(CAL, 'hm1-02'), label='Map out my move'), close=dict(head='Start with what yours might bring.', text='It’s the first number in any plan. Your home’s page shows recent sales near you.', href=page('hm1-02'), label='See YOUR home’s page')),

    M('hm1', 'little', 3, 'hm1-03', 'Start a home file this year', 'Home file',
      'Receipts, permits and warranties. A buyer will ask.', ('Keep the', 'receipts.'),
      'A folder you start today can be worth real money the day you sell.',
      ['When buyers make an offer, they ask questions: how old is the roof, when was the furnace replaced, was the basement permitted?',
       'An owner who can hand over the answers looks like an owner who took care of the place. That helps when it’s time to negotiate repairs.'],
      list=('What goes in it', [
          ('1', 'Receipts.', 'Roof, windows, furnace, water heater, appliances. Date and cost.'),
          ('2', 'Permits.', 'Anything finished, added or rewired.'),
          ('3', 'Warranties and manuals.', 'Especially ones that transfer to a new owner.'),
          ('4', 'Before and after photos.', 'Proof of work that’s now behind a wall.')], None),
      ask=('Already have one?', 'Reply and tell me the biggest thing you’ve replaced. It can matter more to a buyer than you’d think.'),
      close=dict(head='Find a receipt you forgot about?', text='Reply with it. Then see how your home compares with what’s sold nearby.', href=page('hm1-03'), label='See YOUR home’s page')),

    M('hm1', 'little', 4, 'hm1-04', 'The best time to sell isn’t the same for everyone', 'Timing',
      'Spring gets the credit. Your home may disagree.', ('The best month', 'is yours.'),
      'Spring gets the credit. A backyard, a school calendar or a view can change the answer.',
      ['Ask around and most people will tell you to sell in spring. Often they’re right.',
       'But a home with a big yard can look its best in June. A home near a school may suit a family who wants to move in July. And fewer homes for sale in winter can mean fewer homes to compete with.',
       'The right month is the one that shows off your home and fits your life.'],
      list=('What each season tends to bring', [
          ('1', 'Spring.', 'The most buyers, and the most homes competing for them.'),
          ('2', 'Summer.', 'Yards and patios at their best, and families who want to move before school starts.'),
          ('3', 'Fall.', 'Fewer, more serious buyers who want to be settled before the holidays.'),
          ('4', 'Winter.', 'Fewer homes for sale, so the right one stands out. Warm light and a clear walk do a lot.')],
           'These are patterns, not rules. Your street and your home can change the answer.'),
      ask=('Is there a month you’d pick?', 'Reply with it. I’ll map out the weeks leading up to it.'),
      close=dict(head='Spring starts in winter.', text='Small fixes, photos and paperwork take weeks. If spring is your season, winter is when I’d start.', href=utm(CAL, 'hm1-04'), label='Plan my season with me')),

    M('hm1', 'little', 5, 'hm1-05', 'What a pre-listing inspection can save you', 'Inspection',
      'Find it before the buyer’s inspector does.', ('Find it', 'first.'),
      'The buyer’s inspection is where many deals get renegotiated. You can see it coming.',
      ['After an offer, the buyer’s inspector goes through your home. Whatever they find comes back as a request: fix it, credit it or lower the price.',
       'Finding those things first changes the conversation. You choose what to fix, what to price in and what to disclose, on your own schedule instead of a deadline.'],
      list=('What it can do for you', [
          ('1', 'No surprises.', 'You hear about the furnace before a buyer’s agent does.'),
          ('2', 'Your price, your call.', 'Fix it for less yourself, or price it in up front.'),
          ('3', 'A stronger position.', 'It’s easier to hold your ground on what you already disclosed.')],
           'It isn’t right for every home. I’ll tell you honestly whether yours needs one.'),
      action=dict(kind='calendly', head='Wondering if your home needs one?', text='Let’s talk it through. Some homes benefit and some don’t, and the answer depends on age and condition.',
                  href=utm(CAL, 'hm1-05'), label='Ask me about mine'),
      proof=CREN, close=dict(head='Already had one done?', text='Reply and tell me what it found. I’ll tell you which items a buyer would likely ask about, and which ones they’d skip.')),

    M('hm1', 'little', 6, 'hm1-06', 'Renting it out or selling?', 'Keep or sell',
      'Both can make sense. The questions are the same either way.', ('Keep it', 'or sell it?'),
      'If you’re moving and wondering whether to rent this one out, here’s what I’d ask first.',
      ['Some people move and keep their home as a rental. For some it works well. For others it turns into a second job they didn’t want.',
       'It mostly comes down to a few honest questions.'],
      list=('Ask yourself', [
          ('1', 'The rent.', 'What would it really rent for, and does that cover the payment, insurance, repairs and empty months?'),
          ('2', 'The work.', 'Would you take the 2 a.m. call, or pay someone to?'),
          ('3', 'The money now.', 'What could your equity do for you if you sold instead?'),
          ('4', 'The taxes.', 'Selling and renting are taxed differently. A CPA should weigh in.')], None),
      ask=('Leaning one way?', 'Reply and tell me. I can tell you what your home might sell for, which is half of the math.'),
      close=dict(head='Half of the math is here.', text='Your home’s page shows what’s sold near you, so you can start with a real number.', href=page('hm1-06'), label='See YOUR home’s page')),

    M('hm1', 'little', 7, 'hm1-07', 'How long does selling really take?', 'Timeline',
      'From the first conversation to the keys, in plain English.', ('From hello', 'to the keys.'),
      'Often, more of the time goes to getting ready and to closing than to the days on the market.',
      ['When people picture selling, they picture the For Sale sign. That’s the middle of it.'],
      list=('How it usually goes', [
          ('1', 'Getting ready.', 'A few weeks for small fixes, cleaning, photos and video.'),
          ('2', 'On the market.', 'It depends on the home, the price and the season.'),
          ('3', 'Under contract.', 'Often 30 to 45 days for inspection, appraisal and the loan.'),
          ('4', 'Closing.', 'Signing, keys and moving day.')],
           'Every home is different. I’ll give you a timeline for yours, not an average.'),
      action=dict(kind='calendly', head='Have a move date in mind?', text='Tell me the date and I’ll work backward to when you’d want to start.',
                  href=utm(CAL, 'hm1-07'), label='Plan my timeline with me'),
      close=dict(head='You’d never have to chase me.', text='Every seller of mine gets a written update every Friday, and a call the same day anything happens.')),

    M('hm1', 'little', 8, 'hm1-08', 'When the house doesn’t fit anymore', 'Next chapter',
      'Too big, too small or in the wrong place. It happens to everyone.', ('When it doesn’t', 'fit anymore.'),
      'Too many stairs, too few bedrooms or a longer drive than it used to be.',
      ['Homes don’t change much. Lives do.',
       'The kids move out, or more of them arrive. A job moves. The stairs get harder. The yard you loved becomes the yard you mow.',
       'Noticing that is not the same as deciding to move. It’s worth saying out loud, though.'],
      list=('Before you decide, price out both', [
          ('1', 'Making it fit.', 'A remodel, a main-floor bedroom or help with the yard. Get a real quote, not a guess.'),
          ('2', 'Moving to fit.', 'What your home might sell for, what selling costs, and what the next one would cost.'),
          ('3', 'The timing.', 'Which one you can do on your schedule, not someone else’s.')],
           'Seeing both side by side usually makes the choice clearer. I’m glad to put the selling side together for you.'),
      ask=('What would your next home do better?', 'Reply with one thing. I’m happy to help you think it through, even if the move is years away.'),
      close=dict(head='Not sure what’s next?', text='Your home’s page is a good first step. It shows what your home might put toward the next one.', href=page('hm1-08'), label='See YOUR home’s page')),

    # ───────────── HM2, Signature ─────────────
    M('hm2', 'signature', 1, 'hm2-01', 'What your buyer will ask about first', 'First questions',
      'Systems, updates, HOA and costs. Have the answers ready.', ('Their first', 'questions.'),
      'A buyer at this level asks sharper questions, and often before they ask about the kitchen.',
      ['Buyers for a property like yours usually come with a list, and they ask early.',
       'Having the answers ready keeps a buyer moving forward instead of wondering.'],
      list=('What they usually ask', [
          ('1', 'Systems.', 'The age of the roof, furnace, air conditioning and water heater.'),
          ('2', 'Updates.', 'What was done, when, and whether it was permitted.'),
          ('3', 'HOA and covenants.', 'Fees, rules and what’s allowed.'),
          ('4', 'Costs to own.', 'Taxes, insurance and utilities for a typical year.')], None),
      ask=('Which of these would take you the longest to answer?', 'Reply and tell me. I’ll tell you where to find it.'),
      proof=TOP, close=dict(head='Buyers pay for certainty.', text='The more of these you can answer, the easier your property is to say yes to. Your page shows how it compares today.', href=page('hm2-01'), label='View my property page')),

    M('hm2', 'signature', 2, 'hm2-02', 'Selling and buying at the same time', 'Your next home',
      'Sell first, buy first, or both at once. Each one has a catch.', ('Sell first', 'or buy first?'),
      'There isn’t one right order. There’s the right one for your numbers and your nerves.',
      ['If your next move means selling this property and buying another, the order matters.',
       'On larger properties the timelines can be longer on both ends, which makes the plan more important, not less.'],
      list=('The three usual ways', [
          ('1', 'Sell first.', 'You know exactly what you have to spend. You may need somewhere to land in between.'),
          ('2', 'Buy first.', 'You move once. You may carry two properties for a while.'),
          ('3', 'Both at once.', 'An offer that depends on your sale. It can work, and it takes careful negotiating to get accepted.')],
           'Talk with a lender early about what you can carry.'),
      action=dict(kind='calendly', head='Want to map out your order?', text='Thirty minutes, and we’ll sketch it with your numbers and your timing.',
                  href=utm(CAL, 'hm2-02'), label='Map out my move'), close=dict(head='Start with what yours might bring.', text='It’s the first number in any plan. Your property page shows recent sales near you.', href=page('hm2-02'), label='View my property page')),

    M('hm2', 'signature', 3, 'hm2-03', 'Start a property file this year', 'Property file',
      'Surveys, permits, receipts and warranties. A buyer will ask.', ('Keep the', 'paperwork.'),
      'A folder you start today can save weeks and protect your price the day you sell.',
      ['On a property like yours, the paperwork carries weight. A buyer’s lender, inspector and title company will all want pieces of it.',
       'An owner who can hand it over looks like an owner who took care of the place. That helps when it’s time to negotiate.'],
      list=('What goes in it', [
          ('1', 'Survey and plat.', 'Boundaries, easements and any improvement location certificate, if you have one.'),
          ('2', 'Warranties and manuals.', 'Especially ones that transfer to a new owner.'),
          ('3', 'Permits.', 'Additions, finished spaces, decks.'),
          ('4', 'Receipts.', 'Roof, mechanicals, windows, landscaping. Date and cost.')], None),
      ask=('Missing a piece?', 'Reply and tell me which one. I’ll tell you who usually has it.'),
      close=dict(head='Find something missing?', text='Reply with it. Then see how your property compares with recent sales.', href=page('hm2-03'), label='View my property page')),

    M('hm2', 'signature', 4, 'hm2-04', 'Why timing matters more for a property like yours', 'Timing',
      'A property shows differently in June than in January.', ('The right', 'season.'),
      'Long evenings, green lawns and open roads do a lot of the selling.',
      ['The calendar matters for every home. For yards, patios and views, it can matter a lot.',
       'Buyers want to walk the property, see the setting and drive the road. Some months make that easy. Some months make it a project.',
       'The right season also depends on your plans, so I’d rather pick it with you than for you.'],
      list=('What each season tends to bring', [
          ('1', 'Spring.', 'Buyers return, and so do the properties competing for them.'),
          ('2', 'Summer.', 'Long evenings, green grounds and outdoor spaces at their best.'),
          ('3', 'Fall.', 'Color, cooler days and serious buyers who want to be settled before winter.'),
          ('4', 'Winter.', 'Fewer properties for sale, so the right one stands out. Interiors and views carry the photos.')],
           'These are patterns, not rules. Your property and your plans can change the answer.'),
      ask=('Is there a month you’d pick?', 'Reply with it. I’ll map out the weeks leading up to it.'),
      close=dict(head='Your best season starts early.', text='Surveys, repairs, photos and video take time. If summer is your season, spring is when I’d start.', href=utm(CAL, 'hm2-04'), label='Plan my season with me')),

    M('hm2', 'signature', 5, 'hm2-05', 'What a pre-listing inspection can save you', 'Inspection',
      'Find it before the buyer’s inspector does.', ('Find it', 'first.'),
      'On a property like yours there is more to inspect, and more room for surprises.',
      ['After an offer, the buyer’s inspectors go through the house, the roof and every system. What they find comes back as a request.',
       'Finding those things first lets you decide what to fix, what to price in and what to disclose, on your schedule.'],
      list=('What it can do for you', [
          ('1', 'No surprises.', 'You hear about the roof or the furnace before the buyer’s agent does.'),
          ('2', 'Your price, your call.', 'Fix it for less yourself, or price it in up front.'),
          ('3', 'A stronger position.', 'It’s easier to hold your ground on what you already disclosed.')],
           'It isn’t right for every property. I’ll tell you honestly whether yours needs one.'),
      action=dict(kind='calendly', head='Wondering if yours needs one?', text='Let’s talk it through. The answer depends on age, systems and what’s been inspected lately.',
                  href=utm(CAL, 'hm2-05'), label='Ask me about mine'),
      proof=CREN, close=dict(head='Had anything inspected lately?', text='Reply with what you know. I’ll tell you which items buyers usually ask about first.')),

    M('hm2', 'signature', 6, 'hm2-06', 'Keep it, rent it or sell it?', 'Keep or sell',
      'Each one can make sense. The questions are the same.', ('Keep it', 'or sell it?'),
      'If you’re moving and wondering whether to hold on to this one, here’s what I’d ask first.',
      ['Some owners keep a property as a rental or a second home. For some it works well. For others it becomes a second job.',
       'It mostly comes down to a few honest questions.'],
      list=('Ask yourself', [
          ('1', 'The carrying cost.', 'Taxes, insurance, upkeep, and who looks after the place.'),
          ('2', 'The work.', 'Who takes the call when the furnace quits in February?'),
          ('3', 'The money now.', 'What could your equity do for you if you sold instead?'),
          ('4', 'The taxes.', 'Selling, renting and keeping are taxed differently. A CPA should weigh in.')], None),
      ask=('Leaning one way?', 'Reply and tell me. I can tell you what your property might sell for, which is half of the math.'),
      close=dict(head='Half of the math is here.', text='Your property page shows what’s sold near you, so you can start with a real number.', href=page('hm2-06'), label='View my property page')),

    M('hm2', 'signature', 7, 'hm2-07', 'How long does selling really take?', 'Timeline',
      'From the first conversation to the keys, in plain English.', ('From hello', 'to the keys.'),
      'Larger properties often take longer at each step, and planning for it removes the pressure.',
      ['When people picture selling, they picture the listing. That’s the middle of it.'],
      list=('How it usually goes', [
          ('1', 'Getting ready.', 'Paperwork, small fixes, photos and video.'),
          ('2', 'On the market.', 'Fewer buyers for a special property, so the right one can take longer to find.'),
          ('3', 'Under contract.', 'Inspections, survey, appraisal and the loan.'),
          ('4', 'Closing.', 'Signing, keys and moving day.')],
           'Every property is different. I’ll give you a timeline for yours, not an average.'),
      action=dict(kind='calendly', head='Have a move date in mind?', text='Tell me the date and I’ll work backward to when you’d want to start.',
                  href=utm(CAL, 'hm2-07'), label='Plan my timeline with me'),
      close=dict(head='Start from your date.', text='Pick the month you’d like to be moved by, and I’ll lay out every step that leads up to it.', href=utm(CAL, 'hm2-07'), label='Plan my timeline with me')),

    M('hm2', 'signature', 8, 'hm2-08', 'When the property doesn’t fit anymore', 'Next chapter',
      'More house than you need, or not enough. It happens.', ('When it doesn’t', 'fit anymore.'),
      'The stairs, the driveway in winter, the rooms you don’t use. Lives change faster than houses do.',
      ['A property that was perfect ten years ago can start to ask more than it gives.',
       'The kids leave, the stairs get harder. Or the opposite: you need more room than you have.',
       'Noticing that is not the same as deciding to move. It’s worth saying out loud, though.'],
      list=('Before you decide, price out both', [
          ('1', 'Making it fit.', 'A remodel, a main-level suite or help keeping up the grounds. Get a real quote, not a guess.'),
          ('2', 'Moving to fit.', 'What your property might sell for, what selling costs, and what the next place would cost.'),
          ('3', 'The timing.', 'Which one you can do on your schedule, not someone else’s.')],
           'Seeing both side by side usually makes the choice clearer. I’m glad to put the selling side together for you.'),
      ask=('What would your next place do better?', 'Reply with one thing. I’m happy to help you think it through, even if the move is years away.'),
      close=dict(head='Not sure what’s next?', text='Your property page is a good first step. It shows what your property might put toward the next one.', href=page('hm2-08'), label='View my property page')),
]

for _m in EMAILS:
    if _m.get('video'):
        line, vid, cap = _m['video']
        _m['video'] = (vid, line, cap)
