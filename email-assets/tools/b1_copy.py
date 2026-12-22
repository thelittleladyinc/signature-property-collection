"""B1 – Universal Buyer Intake (Lofty 827456): magazine-style drafts for Christine's review (Dec 21, 2026).

Second pass (Christine Dec 21, 1:16 PM MT: "are these the same caliber that my expireds are?"). Brought up to the
expired emails' standard: each email gives the buyer something they can use this week, shows one of her strengths
without bragging (local knowledge, plain-English costs, CREN negotiation, her search tools), uses her own videos where
they fit, and never repeats itself. Same six subjects/topics and order as the live plan. No "last note" or any other
ending wording anywhere (sequences carry on). Rules: no exclamation points, nothing against other agents, no invented
facts or stories, no lender named (lenders are all equal), general guidance hedged.
Videos: 2jNGXw5lzAM (why she moved back to Loveland), wWTJgZXNZe8 (Loveland backyard tour), JFfx8G9OxP0 (Erie).
"""
from hv_copy import CAL, NEWS, utm
from hv_monthly_copy import M, TOP, CREN

SEARCH = 'https://www.thelittleladysellshomes.com/search-homes.html'


def search(code, head='See what’s out there.', text='Browse homes across Northern Colorado, then tell me which features catch your eye.',
           label='Browse Northern Colorado homes'):
    return dict(head=head, text=text, href=utm(SEARCH, code), label=label)


L = 'little'
EMAILS = [
    M('b1', L, 1, 'b1-01', 'What does the right home need to do for you?', 'Your search',
      'Three short lists that keep a search on track.', ('Start with', 'your life.'),
      'Before we look at a single listing, I’d like to know what the move is for.',
      ['More room, less upkeep, a shorter drive, a yard for the dog. The reason shapes everything after it.',
       'Here’s the exercise I give every buyer. It takes ten minutes and saves weeks of looking at the wrong homes.'],
      list=('Three lists', [
          ('1', 'Must have.', 'Things you’d walk away over. Keep it to five or fewer.'),
          ('2', 'Would love.', 'Nice, but you’d trade them for the right location or price.'),
          ('3', 'Deal-breakers.', 'A busy road, stairs, an HOA, a long commute. Whatever you already know you don’t want.')],
           'Send me all three, even rough. I’ll build your search around them.'),
      video=('2jNGXw5lzAM', 'I moved away from Loveland and came back. Here’s why.',
             'I moved away from Loveland, and here’s why I’m back'),
      ask=('What is prompting you to look right now?', 'Reply with a sentence or two, or send your three lists.'),
      close=search('b1-01')),

    M('b1', L, 2, 'b1-02', 'The price is only part of the picture', 'Your budget',
      'What a home really costs you each month.', ('Same price,', 'different costs.'),
      'Two homes at the same asking price can land very differently in your monthly budget.',
      ['The payment is only the start. Taxes, insurance, HOA dues and utilities ride along with it, and they can vary a lot from one street to the next.',
       'When we compare homes, I put those costs beside the features you care about. If a number is an estimate or still missing, I label it that way.'],
      list=('What to ask about every home', [
          ('1', 'Property taxes.', 'The county lists last year’s taxes for each home. Special districts and metro districts can add more on newer subdivisions.'),
          ('2', 'HOA.', 'The monthly dues, what they cover, and whether any special assessment is planned.'),
          ('3', 'Utilities.', 'Average monthly bills, if the seller will share them.'),
          ('4', 'Age of the big things.', 'Roof, furnace and water heater. A newer one can be worth more to your budget than a nicer counter.')],
           'Pre-qualified and pre-approved are not the same thing. A pre-approval means a lender has looked at your documents, and sellers take it more seriously. You choose your own lender, and I’m happy to share a few names I work with.'),
      ask=('Which cost would you like help understanding?', 'Reply and tell me. I’ll walk you through it in plain English.'),
      close=search('b1-02', 'Compare a few homes.', 'Pick two or three homes at a similar price and send them to me. I’ll lay out what each would cost you to own.',
                   'Find homes to compare')),

    M('b1', L, 3, 'b1-03', 'A showing is your chance to ask better questions', 'Showings',
      'Look past the pretty kitchen.', ('Ask better', 'questions.'),
      'Staging is designed to make you fall in love. Notes help you remember what was really there.',
      ['After a few showings the homes start to blur. Take two minutes in the driveway before we leave and write down what worked, what didn’t, and what you’d want checked.',
       'I’ll point out what I notice as we go. A qualified inspector evaluates condition later, so neither of us has to guess from a photo.'],
      list=('In every showing', [
          ('1', 'Look up and down.', 'Stains on ceilings, cracks above doors, soft spots in the floor.'),
          ('2', 'Outside, walk the edges.', 'Where water goes when it rains, the slope of the yard, the shape of the fence and roof.'),
          ('3', 'Open things.', 'Closets, cabinets, the electrical panel door, the furnace room.'),
          ('4', 'Come back at a different time.', 'Traffic, noise, light and parking can feel different on a weekday evening.')], None),
      video=('wWTJgZXNZe8', 'Practice on one of my tours. As you watch, jot down what you’d want to ask if you were standing in that backyard.',
             'Could this be your new dream home in Loveland?'),
      ask=('What would you want to look at most closely?', 'Reply and tell me. I’ll make sure we look at it together.'),
      close=search('b1-03')),

    M('b1', L, 4, 'b1-04', 'The terms matter as much as the price', 'Your offer',
      'An offer needs to make sense as a whole.', ('More than', 'the price.'),
      'Price is the number everyone talks about. The terms decide how protected you are after the seller says yes.',
      ['A Colorado contract runs on a set of deadlines. Each one is a point where you can learn something, ask for something, or step back.',
       'Negotiating them well is a skill I trained for. For each term, I want you to know what it asks of you, when it happens, and what choices you’d still have.'],
      list=('The ones buyers ask about most', [
          ('1', 'Earnest money.', 'The deposit that shows you’re serious, and when it’s at risk.'),
          ('2', 'Inspection.', 'Your window to inspect, then ask for repairs, a credit, or to walk away.'),
          ('3', 'Appraisal.', 'What happens if the appraisal comes in below the price.'),
          ('4', 'Loan and closing.', 'The dates your lender needs to hit, and when you get the keys.')],
           'We’ll go through the actual agreement for your offer together, line by line, before you sign anything.'),
      action=dict(kind='calendly', head='Have a pre-approval letter?', text='Please send it to me now. It tells sellers your offer is serious, and it lets us move quickly when the right home comes along.',
                  href=utm(CAL, 'b1-04'), label='Find a time with me'),
      ask=('Which part of an offer feels least clear?', 'Reply with it. I’ll explain it before you ever need it.'),
      proof=CREN, close=search('b1-04')),

    M('b1', L, 5, 'b1-05', 'What have the homes you have seen taught you?', 'Your list',
      'A wish list is a starting point, not a promise.', ('Your list', 'can change.'),
      'The first few showings usually teach you something the listings couldn’t.',
      ['Maybe the yard mattered less than you thought, and the kitchen more. Maybe the commute won.',
       'When your priorities change, the search should change with them, including where we look. Sometimes the right answer is a town you hadn’t considered.'],
      list=('Three questions to update your list', [
          ('1', 'What did you keep coming back to?', 'That’s probably a must-have, even if it wasn’t on your list.'),
          ('2', 'What did you stop noticing?', 'That one can move down to would-love.'),
          ('3', 'Where did you picture yourself?', 'The street, the drive home, the walk to the park. Location often decides it.')], None),
      video=('JFfx8G9OxP0', 'If a different town is worth a look, here’s one I’ve toured. I’m glad to show you others around Northern Colorado.',
             'Why everyone loves living in Erie, Colorado'),
      ask=('What would you add, remove or change on your must-have list?', 'Reply with one change. I’ll adjust your search to match.'),
      close=search('b1-05', 'Test your new list.', 'Use a few listings to test what has changed on your must-have list.')),

    M('b1', L, 6, 'b1-06', 'Keep looking, change direction, or pause?', 'Your pace',
      'Any of these is a useful answer.', ('Your search,', 'your pace.'),
      'Would you like to keep looking, adjust the search, or set it aside for a while?',
      ['Any of those is a useful answer. Plans change, rates move, and timing matters.',
       'If you pause, your saved search can keep running in the background, so you’ll see new homes and price changes without lifting a finger.',
       'You can always send me a home you’re curious about or a question that comes up. You don’t have to be ready to move to ask.'],
      list=('Whichever you choose', [
          ('1', 'Keep looking.', 'I’ll keep sharpening the search as new homes come on.'),
          ('2', 'Adjust.', 'New price, new towns, new must-haves. One reply and I’ll update it.'),
          ('3', 'Pause.', 'Your saved search keeps watching. My twice-monthly NoCo newsletter keeps you up on what’s happening around here.')], None),
      ask=('What fits best for you now?', 'Reply with one word: keep looking, adjust, or pause. That’s all I need.'),
      close=search('b1-06', 'Keep an eye on the market.', 'Save a search with your must-haves and new homes will come to you.',
                   'Set up my saved search')),
]


# Buyer heading (Christine Dec 22, 2026: "yes" to fixing the buyer email heading). Buyers are not homeowners,
# so the masthead matches R1/LIST instead of "The Homeowner Letter".
for _m in EMAILS:
    _m['masthead'] = 'Your Home Search'
