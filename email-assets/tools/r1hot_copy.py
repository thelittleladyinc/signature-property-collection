"""R1 RealScout Active Browser (Lofty, 5 emails) and HOT NoCo Quiz Hot Lead (2 emails): magazine-style drafts
for Christine's review (Dec 21, 2026, card "Yes, those three first"; the third, SPC Website, sends no customer email).
Same counts and timing as the live plans. Same rules as d1r2list_copy.py. Written not to repeat B1 Buyer Intake,
which HOT hands people to when it ends.
"""
from hv_copy import CAL, NEWS, utm
from hv_monthly_copy import M, TOP, CREN

SEARCH = 'https://www.thelittleladysellshomes.com/search-homes.html'
L = 'little'


def cal(code, head='Rather talk it through?', text='Pick a time that suits you. Twenty minutes is usually plenty.', label='Pick a time to talk'):
    return dict(head=head, text=text, href=utm(CAL, code), label=label)


def search(code, head='Keep looking.', text='New homes across Northern Colorado, updated as they list. Send me any that catch your eye.',
           label='Browse Northern Colorado homes'):
    return dict(head=head, text=text, href=utm(SEARCH, code), label=label)


R1 = [
    M('r1', L, 1, 'r1-01', 'A quick question about your search', 'Your search',
      'Tell me what matters and I’ll watch for it.', ('What matters', 'most?'),
      'I saw you’ve been looking at homes on my search this week. I hope it’s been useful.',
      ['Here’s how I can make it more useful: tell me the one or two things that matter most in your next home.',
       'A certain town, a yard, a shorter drive, a price you don’t want to go past. With that, I can watch for homes that fit, including ones that have only just come on.'],
      list=('What I can watch for you', [
          ('1', 'New listings.', 'Homes that fit, the day they come on.'),
          ('2', 'Price drops.', 'On homes you’ve already looked at, so you know when one moves into range.'),
          ('3', 'Back on the market.', 'A home that went under contract and came back. Those can be worth a second look.')], None),
      ask=('Which home do you keep going back to?', 'Reply with the address, or a line about what you’re looking for. I’ll tell you what I notice.'),
      close=search('r1-01', 'Pick up where you left off.', 'Your search is still there. Save the homes you like and I’ll keep an eye on them.', 'Back to my search')),

    M('r1', L, 2, 'r1-02', 'What the listing photos won’t tell you', 'Behind the photos',
      'Four things I check on every home a buyer likes.', ('Past the', 'photos.'),
      'Photos show a home at its best. What they leave out is often what matters most.',
      ['When a buyer sends me a home they like, these are the first things I look up. Each one tells you something about the price and how much room there is to talk about it.'],
      list=('What I check first', [
          ('1', 'Days on market.', 'A home that’s been sitting may have more room to negotiate.'),
          ('2', 'Price history.', 'Any price changes, and when they happened.'),
          ('3', 'Recent sales nearby.', 'What similar homes actually closed for, not what they were listed at.'),
          ('4', 'The monthly cost.', 'Taxes, HOA and any metro district fees, beside the price.')], None),
      ask=('Want me to check one?', 'Reply with the address of a home you like. I’ll send you what I find.'),
      proof=CREN, close=search('r1-02', 'Have a favorite?', 'Find it again and send me the address. I’ll look it up for you.', 'Find my favorite')),

    M('r1', L, 3, 'r1-03', 'Which neighborhood fits you?', 'Where to look',
      'The right street matters as much as the right house.', ('Where you', 'live.'),
      'You can change almost anything about a house. You can’t change where it sits.',
      ['Two homes at the same price can come with very different drives, dues and neighbors, sometimes in the same town.',
       'A few questions help narrow it down before you fall for a house in the wrong spot.'],
      list=('Questions worth asking', [
          ('1', 'The daily drive.', 'Try it at rush hour, not on a Sunday.'),
          ('2', 'HOA or not.', 'What the dues cover, and what the rules allow.'),
          ('3', 'Metro district.', 'Some newer neighborhoods add a tax for roads and parks. Worth knowing up front.'),
          ('4', 'Room around you.', 'Lot size, what’s behind the fence, and what might be built nearby.')], None),
      video=('2jNGXw5lzAM', 'One town I know well: I moved away from Loveland and came back. Here’s why.',
             'I moved away from Loveland, and here’s why I’m back'),
      ask=('Which towns are you looking at?', 'Reply with them. I’ll tell you what I’d look at in each.'),
      close=search('r1-03', 'Try a few towns.', 'Search across Northern Colorado and compare what the same budget gets you in each.', 'Compare towns')),

    M('r1', L, 4, 'r1-04', 'Want to see a few in person?', 'Showings',
      'Three or four homes in one afternoon tells you a lot.', ('See them', 'in person.'),
      'A few homes seen back to back will teach you more than a week of scrolling.',
      ['Pick three or four you like and we’ll see them in one afternoon. Side by side, it gets clear fast which features matter to you and which ones don’t.',
       'No commitment. If none of them is the one, you’ll still know more about what you want.'],
      list=('To get the most from the afternoon', [
          ('1', 'Bring your must-haves.', 'Two or three things a home has to have. We check those first.'),
          ('2', 'Take one photo per room.', 'By the third house, they start to blur.'),
          ('3', 'Score each one before the next.', 'A quick 1 to 10 in the driveway. Your gut is usually right.')], None),
      action=dict(kind='calendly', head='Pick an afternoon.', text='Choose a time and send me the homes you’d like to see. I’ll set up the showings.',
                  href=utm(CAL, 'r1-04'), label='Pick a showing time'),
      ask=('Which homes are on your list?', 'Reply with the addresses. I’ll check that each is still available first.'),
      close=search('r1-04', 'Build your list.', 'Save the homes you’d like to see, then send them to me.', 'Find homes to see')),

    M('r1', L, 5, 'r1-05', 'What would you change about your search?', 'Your search',
      'A small change can surface homes you’ve been missing.', ('Tune your', 'search.'),
      'If your search keeps showing you the wrong homes, it usually needs one small change.',
      ['A price range set a little too tight, one town too few, a must-have that isn’t really a must-have.',
       'Tell me what you’d change and I’ll adjust it, so the right homes come to you without the scrolling.'],
      list=('Small changes that help', [
          ('1', 'Widen the price a little.', 'Homes listed just above your range sometimes sell within it.'),
          ('2', 'Add a town.', 'The same budget can buy a different home a few miles away.'),
          ('3', 'Drop one filter.', 'A third garage space or a certain floor plan can hide good homes.')], None),
      ask=('What would you change?', 'Reply with one change. I’ll update your search.'),
      close=dict(head='Keep up with Northern Colorado.', text='My twice-monthly letter covers local life, events and the real estate worth knowing.',
                 href=utm(NEWS, 'r1-05'), label='Read the NoCo newsletter')),
]

HOT = [
    M('hot', L, 1, 'hot-01', 'Next steps toward your purchase', 'Next steps',
      'Tell me which step is first and we’ll start there.', ('Where to', 'start.'),
      'Thank you for reaching out. Let’s start with whatever is most time-sensitive for you.',
      ['Most buyers who are ready to move soon need help with one of three things first. Tell me which one, and I’ll take it from there.'],
      list=('Pick your first step', [
          ('1', 'See a home.', 'Send me the address and a few times that work. I’ll confirm it’s still available and set it up.'),
          ('2', 'Understand the financing.', 'Talk with a lender you choose about a pre-approval. I’m happy to share a few names I work with.'),
          ('3', 'Plan the move.', 'If you have a lease or a home to sell, we’ll line up the dates to keep any overlap as short as possible.')], None),
      action=dict(kind='calendly', head='Rather talk it through?', text='Pick a time and we’ll map out your next two weeks.',
                  href=utm(CAL, 'hot-01'), label='Pick a time to talk'),
      ask=('Which step is first for you?', 'Reply with 1, 2 or 3, or just tell me what’s on your mind.'),
      proof=TOP, close=search('hot-01', 'See what’s available now.', 'Browse homes across Northern Colorado and send me the ones you’d like to see first.', 'Browse homes now')),

    M('hot', L, 2, 'hot-02', 'What works for your timing?', 'Your timing',
      'Work backward from the date that matters most.', ('Your date,', 'your plan.'),
      'Most moves have one date that matters more than the others. Start there and work backward.',
      ['It might be a lease ending, a new job, or the start of a school year. Once that date is set, the rest of the plan falls into place around it.'],
      list=('Working backward', [
          ('1', 'Your move-in date.', 'The date everything else is planned around.'),
          ('2', 'Closing.', 'Usually about 30 to 45 days after an accepted offer, depending on the loan.'),
          ('3', 'Your offer.', 'So the search runs a few weeks before that.'),
          ('4', 'Pre-approval.', 'Before you start making offers, so you’re ready when the right home shows up.')],
           'Every loan and contract is different. These are typical ranges, not promises.'),
      proof=CREN,
      ask=('What’s your date?', 'Reply with it, even a rough month. I’ll send back a simple timeline. If your timing has changed, that’s useful to know too.'),
      close=cal('hot-02', 'Want a timeline built for you?', 'Pick a time and we’ll put real dates on your plan.', 'Pick a time to talk')),
]

EMAILS = R1 + HOT
for _m in EMAILS:
    _m['masthead'] = 'Your Home Search'
