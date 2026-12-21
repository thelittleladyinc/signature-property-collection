"""Past Client Care (PC) drafts for Christine's review (Dec 21, 2026).

Christine (Dec 21, 12:52 PM MT): "i really dont need much for past client care - I do popbys and christmas cards etc -
so a home value with extra scrutinze values maybe? and links to zillow, realtor.com ... or maybe we make it the best of both?"
Draft: one past-client email (each brand) that checks the home's value three ways (her page, Zillow, Realtor.com) and
offers her own closer look; then PC hands the person to monthly Home Value like every other plan. Same rules: no
exclamation points, nothing against other agents, no invented facts, no closing/ending wording.
Zillow / Realtor.com links are their own public value-lookup pages (the owner types the address there).
"""
from hv_copy import CAL, utm, page
from hv_monthly_copy import M, TOP, CREN

ZILLOW = 'https://www.zillow.com/how-much-is-my-home-worth/'
REALTOR = 'https://www.realtor.com/myhome'

EMAILS = [
    M('pc', 'little', 1, 'pc-01', 'Your home’s value, checked three ways', 'Past clients',
      'Three numbers for your home, and why they rarely match.', ('Three numbers,', 'one home.'),
      'You’ll see a value for your home all over the internet. Here’s how to read them side by side.',
      ['Thank you again for trusting me with your move.',
       'Once a month I’ll send you a short note about your home and what’s happening around it. Nothing to sign up for and nothing to decide.',
       'This first one is simple: three places to check what your home might be worth, and what each one is good at.'],
      links=('Check it three ways', [
          ('Your home’s page', page('pc-01'), 'Built for your home by me, with recent sales near you.'),
          ('Zillow', utm(ZILLOW, 'pc-01'), 'Type in your address for their Zestimate.'),
          ('Realtor.com', utm(REALTOR, 'pc-01'), 'Claim your home there to see their estimate.')]),
      list=('Why they don’t match', [
          ('1', 'Different data.', 'Each site uses its own records and its own formula.'),
          ('2', 'They can’t see inside.', 'Updates, condition and the lot rarely make it into public records.'),
          ('3', 'Comps take judgment.', 'The closest sale isn’t always the right comparison.')],
           None),
      action=dict(kind='calendly', head='Want my closer look?', text='Any time you’d like, I’ll do a full price review of your home: the right sales, your updates and what a buyer would see. Free for my past clients, once a year or whenever you’re curious.',
                  href=utm(CAL, 'pc-01'), label='Ask for my closer look'),
      ask=('Which number surprised you?', 'Reply and tell me what the three sites said. I’ll tell you which one I’d trust for your home, and why.'),
      proof=TOP, close=dict(head='Your page is yours to keep.', text='It keeps up with sales around you, so it’s worth a look now and then.',
                            href=page('pc-01'), label='See YOUR home’s page')),

    M('pc', 'signature', 1, 'pc-01s', 'Your property’s value, checked three ways', 'Past clients',
      'Three numbers for your property, and why they rarely match.', ('Three numbers,', 'one property.'),
      'Online estimates have the hardest time with a property like yours. Here’s how to read them side by side.',
      ['Thank you again for trusting me with your move.',
       'Once a month I’ll send you a short note about your property and what’s happening around it. Nothing to sign up for and nothing to decide.',
       'This first one is simple: three places to check what your property might be worth, and what each one is good at.'],
      links=('Check it three ways', [
          ('Your property page', page('pc-01s'), 'Built for your property by me, with recent sales near you.'),
          ('Zillow', utm(ZILLOW, 'pc-01s'), 'Type in your address for their Zestimate.'),
          ('Realtor.com', utm(REALTOR, 'pc-01s'), 'Claim your home there to see their estimate.')]),
      list=('Why they don’t match', [
          ('1', 'Different data.', 'Each site uses its own records and its own formula.'),
          ('2', 'They can’t see the finish.', 'Craftsmanship, outbuildings and the setting rarely make it into public records.'),
          ('3', 'Fewer true comparisons.', 'On a special property the closest sale is often the wrong one.')],
           None),
      action=dict(kind='calendly', head='Want my closer look?', text='Any time you’d like, I’ll do a full price review of your property: the right sales, your improvements and what a buyer would see. Free for my past clients, once a year or whenever you’re curious.',
                  href=utm(CAL, 'pc-01s'), label='Ask for my closer look'),
      ask=('Which number surprised you?', 'Reply and tell me what the three sites said. I’ll tell you which one I’d trust for your property, and why.'),
      proof=TOP, close=dict(head='Your page is yours to keep.', text='It keeps up with sales around you, so it’s worth a look now and then.',
                            href=page('pc-01s'), label='View my property page')),
]
