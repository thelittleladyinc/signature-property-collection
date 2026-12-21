"""Past Client Care (PC) drafts for Christine's review (Dec 21, 2026).

Christine (Dec 21, 12:52 PM MT): "i really dont need much for past client care - I do popbys and christmas cards etc -
so a home value with extra scrutinze values maybe? and links to zillow, realtor.com ... or maybe we make it the best of both?"
Second pass (1:16 PM MT, "same caliber as my expireds?"): the email now teaches when a closer value check actually
pays off (the 2027 Colorado notice of value and its June 8 appeal deadline, insurance, borrowing against the home,
a project), which is where her comps work helps, without bragging. One email per brand, then PC hands the person to
monthly Home Value like every other plan. Rules: no exclamation points, nothing against other agents, no invented
facts, no closing/ending wording; Signature never mentions wells or septic.
Facts used: Colorado assessors mail real property notices of value by May 1 in odd years (2027 is one); residential
appeals are due June 8 (Adams County assessor appeals page, read Dec 21, 2026). Zillow / Realtor.com links are their
own public value-lookup pages.
"""
from hv_copy import CAL, utm, page
from hv_monthly_copy import M, TOP

ZILLOW = 'https://www.zillow.com/how-much-is-my-home-worth/'
REALTOR = 'https://www.realtor.com/myhome'


def pc(brand, code, thing, thing_cap, page_label, finish_line, sale_line, page_close_label):
    return M('pc', brand, 1, code, f'Your {thing}’s value, checked three ways', 'Past clients',
             f'Three numbers for your {thing}, and when a closer look pays off.', ('Three numbers,', f'one {thing}.'),
             f'You’ll see a value for your {thing} all over the internet. Here’s how to read them, and when to ask me for more.',
             ['Thank you again for trusting me with your move.',
              f'Once a month I’ll send you a short note about your {thing} and what’s happening around it. Nothing to sign up for and nothing to decide.',
              f'This first one is simple: three places to check what your {thing} might be worth. They rarely agree. Each site uses its own records and formula, '
              f'none of them can see {finish_line}, and {sale_line}'],
             links=('Check it three ways', [
                 (page_label, page(code), f'Built for your {thing} by me, with recent sales near you.'),
                 ('Zillow', utm(ZILLOW, code), 'Type in your address for their Zestimate.'),
                 ('Realtor.com', utm(REALTOR, code), 'Claim your home there to see their estimate.')]),
             list=('When a closer look pays off', [
                 ('1', 'Your 2027 tax notice.', 'Colorado counties mail new notices of value by May 1, 2027. If yours looks high, the appeal deadline is June 8, and the right sales make the case.'),
                 ('2', 'Insurance review.', f'What it would cost to rebuild is not the same as market value. It’s worth knowing both before you renew.'),
                 ('3', 'Borrowing against it.', 'Before a refinance or home equity line, a realistic value helps you know what to expect from the appraisal.'),
                 ('4', 'Planning a project.', 'Some updates add value and some mostly add enjoyment. Both are fine, if you know which is which.')],
                  None),
             action=dict(kind='calendly', head='Want my closer look?', text=f'Any time you’d like, I’ll do a full price review of your {thing}: the right sales, your {"updates" if thing == "home" else "improvements"} and what a buyer would see. Free for my past clients, once a year or whenever you’re curious.',
                         href=utm(CAL, code), label='Ask for my closer look'),
             ask=('Which number surprised you?', f'Reply and tell me what the three sites said. I’ll tell you which one I’d trust for your {thing}, and why.'),
             proof=TOP, close=dict(head='Your page is yours to keep.', text='It keeps up with sales around you, so it’s worth a look now and then.',
                                   href=page(code), label=page_close_label))


EMAILS = [
    pc('little', 'pc-01', 'home', 'Home', 'Your home’s page', 'your updates or the condition inside',
       'the closest sale isn’t always the right comparison.', 'See YOUR home’s page'),
    pc('signature', 'pc-01s', 'property', 'Property', 'Your property page', 'the craftsmanship, the finishes or the setting',
       'on a special property the closest sale is often the wrong one.', 'View my property page'),
]
