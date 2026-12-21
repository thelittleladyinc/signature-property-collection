"""B1 – Universal Buyer Intake (Lofty 827456): magazine-style drafts for Christine's review (Dec 21, 2026).

Same six emails and order as the live plan, wording kept from the live bodies (read in Lofty Dec 21), set in the
Little Lady magazine layout. Changes: email 6 no longer says "This is the last note in this search series"
(no endings, Christine Dec 21); the closing block points to the home search, since buyers have no home page.
Rules: no exclamation points, nothing against other agents, no invented facts or stories.
"""
from hv_copy import CAL, utm
from hv_monthly_copy import M, TOP, CREN

SEARCH = 'https://www.thelittleladysellshomes.com/search-homes.html'


def search(code, head='See what’s out there.', text='Browse homes across Northern Colorado, then tell me which features catch your eye.'):
    return dict(head=head, text=text, href=utm(SEARCH, code), label='Browse Northern Colorado homes')


L = 'little'
EMAILS = [
    M('b1', L, 1, 'b1-01', 'What does the right home need to do for you?', 'Your search',
      'Build the search around the way you want to live.', ('Start with', 'your life.'),
      'A good home search starts with your life, not a long list of listings.',
      ['Maybe you need a different layout, less upkeep, or a location that works better for your day.',
       'Once I understand the reason for the move, we can sort the true must-haves from the nice-to-haves and keep the search focused.'],
      ask=('What is prompting you to look right now?', 'Reply with a sentence or two. Not sure where to start? Just reply and I’ll take it from there.'),
      proof=TOP, close=search('b1-01')),

    M('b1', L, 2, 'b1-02', 'The price is only part of the picture', 'Your budget',
      'Similar prices can come with different monthly costs.', ('Same price,', 'different costs.'),
      'Two homes at the same asking price can feel very different in your budget.',
      ['Taxes, insurance, HOA obligations, utilities and repairs belong in the comparison, too.',
       'I like putting the costs beside the features you care about. If a number is an estimate or still missing, we label it that way rather than pretend the picture is complete.'],
      list=('Beside the price', [
          ('1', 'Taxes and insurance.', 'They can differ a lot between two homes at the same price.'),
          ('2', 'HOA.', 'The monthly fee and what it covers.'),
          ('3', 'Utilities and upkeep.', 'Age of the roof, furnace and water heater changes what you’ll spend.')],
           'When you have a pre-approval letter, send it over early so we can shop with it in hand.'),
      ask=('Which cost would you like help understanding?', 'Reply and tell me. I’ll walk you through it in plain English.'),
      close=search('b1-02')),

    M('b1', L, 3, 'b1-03', 'A showing is your chance to ask better questions', 'Showings',
      'Look past the pretty kitchen.', ('Ask better', 'questions.'),
      'When you tour a home, take a few notes while it is fresh.',
      ['Write down what works for daily life, what needs a closer look, and what you would change.',
       'A qualified inspector can evaluate condition. Neither of us should guess from a photo.'],
      list=('What I’d look at', [
          ('1', 'The big systems.', 'Roof, heating and cooling, and any maintenance records.'),
          ('2', 'Water.', 'Any signs of drainage concerns around the house.'),
          ('3', 'Your routine.', 'Visit at the times you’d really be there. Noise and drive times can feel different from a quick weekend tour.')], None),
      ask=('What would you want to look at most closely?', 'Reply and tell me. I’ll make sure we look at it together.'),
      close=search('b1-03')),

    M('b1', L, 4, 'b1-04', 'The terms matter as much as the price', 'Your offer',
      'An offer needs to make sense as a whole.', ('More than', 'the price.'),
      'Price matters, but so do financing, inspection terms, deadlines and when you can move in.',
      ['For each term, I want you to understand what it asks of you, when it happens, and what choices remain if something changes.',
       'We use the actual proposed agreement for that conversation, not a generic deadline list.'],
      action=dict(kind='calendly', head='Have a pre-approval letter?', text='Please send it to me now. It tells sellers your offer is serious, and it lets us move quickly when the right home comes along.',
                  href=utm(CAL, 'b1-04'), label='Find a time with me'),
      ask=('Which part of an offer feels least clear?', 'Reply with it. I’ll explain it before you ever need it.'),
      proof=CREN, close=search('b1-04')),

    M('b1', L, 5, 'b1-05', 'What have the homes you have seen taught you?', 'Your list',
      'A wish list is a starting point, not a promise.', ('Your list', 'can change.'),
      'A wish list is a starting point, not a promise you have to keep.',
      ['Sometimes less upkeep matters more than another bedroom. Sometimes the location becomes the deciding factor.',
       'If your priorities change, we can change the search with them. You do not need to keep looking at homes that solve the wrong problem.'],
      ask=('What would you add, remove or change on your must-have list?', 'Reply with one change. I’ll adjust your search to match.'),
      close=search('b1-05', 'Test your new list.', 'Use a few listings to test what has changed on your must-have list.')),

    M('b1', L, 6, 'b1-06', 'Keep looking, change direction, or pause?', 'Next step',
      'Any of these is a useful answer.', ('Keep going,', 'or pause?'),
      'Would you like to keep looking, adjust the search, or leave it be for now?',
      ['Any of those is a useful answer.',
       'You can always ask a question or send a home you want to talk through. You do not have to be ready to move to reach out.',
       'My twice-monthly NoCo newsletter will keep you up on what’s happening around here in the meantime.'],
      ask=('What fits best for you now?', 'Reply with one word: keep looking, adjust, or pause. That’s all I need.'),
      close=search('b1-06')),
]
