"""Home Value year 2: twelve new monthly emails per brand, for Christine's review (Dec 21, 2026).

Christine (card, Dec 21 10:56 AM MT): "Write a year 2, then repeat". After these twelve, readers go back to year 1.
Plan keys: hv1y2 = The Little Lady Sells Homes (Under $900k), hv2y2 = Signature ($900k+ or Acreage).
Rules kept: no exclamation points, nothing against other agents, no invented stories or numbers, no "last email" or
closing wording (the letters simply carry on), general guidance hedged. Proof lines reuse facts already approved
in the live emails (Top 0.5% RealTrends Verified 2024, CREN, Friday written updates). No new videos: a video only
goes in once Christine picks it from her library sheet.
Public facts used: Colorado counties mail a Notice of Value each spring with a short protest window (larimer.gov
assessor FAQ); radon is common in Colorado and often tested during inspections (cdphe.colorado.gov radon pages).
"""
from hv_copy import CAL, utm, page
from hv_monthly_copy import M, TOP, CREN


def pg(code, sig, head=None, text=None):
    return dict(head=head or ('Your property page is still here.' if sig else 'Your home’s page is still here.'),
                text=text or 'It keeps up with sales around you, so it’s worth a look now and then.',
                href=page(code), label='View my property page' if sig else 'See YOUR home’s page')


def cal(code, head, text, label):
    return dict(kind='calendly', head=head, text=text, href=utm(CAL, code), label=label)


L, S = 'little', 'signature'

EMAILS = [
    # ───────────── HV1 year 2, The Little Lady Sells Homes ─────────────
    M('hv1y2', L, 1, 'hv1y2-01', 'Another year in your home', 'Year two',
      'What changed on your street, and what it means for you.', ('Another year,', 'another look.'),
      'A year is long enough for the homes around you to tell a new story.',
      ['It’s been a year of these notes, and I hope a few of them were useful.',
       'In a year, homes near you have sold, prices have moved and buyers have changed what they ask for. Your home has changed too, even if it’s only a new furnace filter.',
       'This year I’ll keep sending one note a month, with something practical in each.'],
      action=dict(kind='page', head='Start with where it stands.', text='Your home’s page keeps up with sales around you. Take a look, and if something’s off, tell me.',
                  href=page('hv1y2-01'), label='See YOUR home’s page'),
      ask=('What would you like to hear about?', 'Reply with a question about your home or the market. I’ll answer it, and it may shape what I write next.'),
      proof=TOP, close=dict(head='Nothing to decide.', text='These notes are here to keep you informed. When a question comes up, I’m a reply away.')),

    M('hv1y2', L, 2, 'hv1y2-02', 'Your Notice of Value is coming', 'Property taxes',
      'The county’s number and a buyer’s number are not the same thing.', ('The county’s', 'number.'),
      'Every spring the county mails a value for your home. Here’s how to read it.',
      ['Each spring, usually around the first of May, your county assessor mails a Notice of Value. It’s the number your property taxes start from.',
       'It isn’t an appraisal and it isn’t what a buyer would pay. It comes from sales during a set period in the past, so it can run behind the market or ahead of it.',
       'If it looks wrong, there is a short window to protest, and the notice tells you the deadline.'],
      list=('What I’d check', [
          ('1', 'The facts.', 'Square feet, bedrooms, basement finish. Mistakes happen.'),
          ('2', 'The sales they used.', 'Homes like yours, nearby, in the study period.'),
          ('3', 'The deadline.', 'It’s printed on the notice. Late protests usually aren’t heard.')],
           'I’m not a tax advisor. For tax questions, the assessor’s office or a CPA is the right call.'),
      ask=('Want a second look when it comes?', 'Reply with your notice when it arrives. I’ll pull the sales near you so you can compare.'),
      close=pg('hv1y2-02', False, 'See the sales near you now.', 'Your home’s page shows what has sold around you, so you’re ready when the notice comes.')),

    M('hv1y2', L, 3, 'hv1y2-03', 'Projects that pay you back, and ones that don’t', 'Projects',
      'Some updates add value. Some only add cost.', ('Worth it', 'or not?'),
      'Before you call a contractor, it helps to know how a buyer will see it.',
      ['Every owner has a project list. Some of those projects make your home easier to sell. Others mostly make it nicer to live in, which is a perfectly good reason too.',
       'The difference usually comes down to what buyers in your price range expect to find.'],
      list=('How I think about it', [
          ('1', 'Fix before you upgrade.', 'A sound roof and furnace matter more to a buyer than new countertops.'),
          ('2', 'Fresh beats fancy.', 'Paint, lighting and clean flooring tend to go further than a big remodel.'),
          ('3', 'Match the street.', 'The nicest house on the block rarely gets paid for every upgrade.'),
          ('4', 'Do it for you.', 'If you’ll enjoy it for years, the payback matters less.')], None),
      ask=('Thinking about a project?', 'Reply and tell me what it is. I’ll tell you honestly how buyers near you tend to see it, before you spend a dollar.'),
      close=pg('hv1y2-03', False)),

    M('hv1y2', L, 4, 'hv1y2-04', 'Have you tested for radon?', 'Radon',
      'It’s common in Colorado, and buyers often test for it.', ('Test it', 'first.'),
      'You can’t see or smell it, and a test kit is inexpensive.',
      ['Radon is a natural gas that comes up from the ground, and it’s common in Colorado homes.',
       'Many buyers test for it during their inspection. If the level comes back high, it usually turns into a request to install a mitigation system.',
       'Knowing your number ahead of time is good for your family, and it means no surprise later if you ever sell.'],
      list=('What to know', [
          ('1', 'Testing is simple.', 'Short-term kits are inexpensive, and your county health department has information.'),
          ('2', 'High levels can be fixed.', 'A mitigation system is a common, licensed install.'),
          ('3', 'Keep the paperwork.', 'Test results and any system install belong in your home file.')], None),
      ask=('Already have a system?', 'Reply and let me know. It’s one of the things a buyer likes to hear about.'),
      close=pg('hv1y2-04', False)),

    M('hv1y2', L, 5, 'hv1y2-05', 'Your home’s first showing happens online', 'First look',
      'Most buyers see the photos before they see the house.', ('The first', 'showing.'),
      'Long before anyone walks in, they’ve already decided whether to come.',
      ['Today the first showing is a phone screen. Buyers scroll, and the photos and video decide who books a tour.',
       'That’s why I care so much about how a home is shown: the light, the order of the rooms and what the camera leads with.'],
      list=('What makes a strong first look', [
          ('1', 'Light.', 'Blinds open, bulbs matched, shot at the right time of day.'),
          ('2', 'Space.', 'Fewer things on counters and floors so rooms read bigger.'),
          ('3', 'The best part first.', 'If it’s the backyard, lead with the backyard.')], None),
      ask=('What would you lead with?', 'Reply with the one room or view you’d want buyers to see first. I’ll tell you how I’d show it.'),
      close=pg('hv1y2-05', False)),

    M('hv1y2', L, 6, 'hv1y2-06', 'What an appraiser looks at', 'Appraisal',
      'Buyers fall in love. Appraisers check the numbers.', ('The appraiser’s', 'view.'),
      'When a buyer has a loan, the lender sends an appraiser, and that number matters.',
      ['A buyer can love your home and agree to a price. If they’re borrowing, the lender still wants an appraiser to confirm it.',
       'Appraisers lean on recent sales of similar homes nearby, then adjust for differences like size, condition and updates.',
       'When the appraisal comes in low, the price often gets renegotiated. Preparing for it before a sale helps.'],
      list=('What helps', [
          ('1', 'A list of updates.', 'With dates and costs. Appraisers can only count what they know about.'),
          ('2', 'A realistic price.', 'Grounded in what has actually sold near you.'),
          ('3', 'A plan if it’s low.', 'Knowing your options before it happens keeps you calm.')],
           'I’m a Certified Real Estate Negotiator (CREN). A low appraisal is one of the moments that training is for.'),
      ask=('Curious how yours might appraise?', 'Reply and I’ll pull the recent sales an appraiser would likely look at.'),
      close=pg('hv1y2-06', False)),

    M('hv1y2', L, 7, 'hv1y2-07', 'Reading the sales on your street', 'Comps',
      'A neighbor’s price tells you something. Not everything.', ('What your neighbor’s', 'sale means.'),
      'When the house down the street sells, it’s natural to wonder what yours would bring.',
      ['A nearby sale is useful information. It’s also easy to read too much into it.',
       'Two homes on the same street can sell far apart because of condition, layout, lot and timing.'],
      list=('Before you compare', [
          ('1', 'Size and layout.', 'A finished basement and an extra bath change the math.'),
          ('2', 'Condition.', 'Updated or original makes a real difference.'),
          ('3', 'Timing.', 'A sale from last spring may not tell you much about this winter.'),
          ('4', 'The lot.', 'Backing to open space or a busy road changes who wants it.')], None),
      ask=('Saw a sale that surprised you?', 'Reply with the address. I’ll tell you what likely drove the price, and what it means for yours.'),
      close=pg('hv1y2-07', False, 'Your nearby sales are on your page.', 'Your home’s page shows what has sold around you. Take a look and tell me what stands out.')),

    M('hv1y2', L, 8, 'hv1y2-08', 'Your seasonal home checklist', 'Upkeep',
      'A little each season saves a big repair later.', ('A little', 'each season.'),
      'Colorado weather is hard on homes. A short list keeps it in hand.',
      ['Most big repairs start as small ones nobody noticed. A few minutes each season catches them early, and it keeps your home in shape for whenever you decide to sell.'],
      list=('My short list', [
          ('1', 'Spring.', 'Check the roof after hail, clean gutters, turn the sprinklers on slowly.'),
          ('2', 'Summer.', 'Look at caulk and paint on the sunny side, trim plants away from the house.'),
          ('3', 'Fall.', 'Blow out the sprinklers before the first hard freeze, change the furnace filter.'),
          ('4', 'Winter.', 'Watch for ice dams, keep heat on in unused rooms, test smoke detectors.')], None),
      ask=('Need a name?', 'Reply with what you need done. I know good local people and I’m happy to share.'),
      close=pg('hv1y2-08', False)),

    M('hv1y2', L, 9, 'hv1y2-09', 'What happens after you accept an offer', 'Under contract',
      'The offer is the start of the negotiating, not the end of it.', ('After', 'the yes.'),
      'Most of the real negotiating happens in the weeks after an offer is signed.',
      ['It surprises people: accepting an offer isn’t the finish line. It starts a set of deadlines where things can change.'],
      list=('What usually comes next', [
          ('1', 'Inspection.', 'The buyer’s inspector reports, and a repair request often follows.'),
          ('2', 'Appraisal.', 'If the buyer has a loan, the lender checks the price.'),
          ('3', 'Loan and title.', 'Paperwork, conditions and dates to meet.'),
          ('4', 'Closing.', 'Final walk-through, signing and keys.')],
           'This is where I spend a lot of my time for my sellers, and where my CREN training comes in.'),
      ask=('Have a question about any of these?', 'Reply with it. I’ll answer in plain English.'),
      proof=CREN, close=dict(head='You’d never have to chase me.', text='Every seller of mine gets a written update every Friday, and a call the same day anything happens.')),

    M('hv1y2', L, 10, 'hv1y2-10', 'Hail, insurance and your roof', 'Your roof',
      'A roof claim can matter when you sell. Keep the paperwork.', ('About', 'your roof.'),
      'In Colorado, the roof is one of the first things a buyer asks about.',
      ['Hail is part of life here, and many homes have had a roof claim at some point.',
       'When you sell, buyers and their inspectors usually ask about the roof’s age and condition, and whether there was a claim.',
       'Having the details ready makes those questions easy.'],
      list=('What to keep', [
          ('1', 'The date.', 'When the roof was replaced or repaired.'),
          ('2', 'The paperwork.', 'Contractor invoice, warranty and any permit.'),
          ('3', 'The claim.', 'What was covered and what was done.')],
           'For coverage questions, your insurance agent is the right person to ask.'),
      ask=('Do you know your roof’s age?', 'Reply and tell me. If you don’t know, I can usually help you find out.'),
      close=pg('hv1y2-10', False)),

    M('hv1y2', L, 11, 'hv1y2-11', 'If you ever want to sell quietly', 'Privacy',
      'Not every sale needs a sign in the yard.', ('A quiet', 'sale.'),
      'Some owners want a sale without the whole neighborhood watching. There are ways to do that.',
      ['There are good reasons to keep a sale low key: privacy, a family situation, or simply not wanting a parade of strangers.',
       'There are also trade-offs. Fewer people seeing a home can mean fewer offers.',
       'The right balance is different for every owner, and it’s worth talking through before anything goes public.'],
      ask=('Is privacy important to you?', 'Reply and tell me. I’ll walk you through the options and what each one gives up, so you can choose.'),
      action=cal('hv1y2-11', 'Want to talk it through?', 'Pick a time and we’ll go over your options privately. Nothing goes public without your say.', 'Talk with me privately'),
      close=pg('hv1y2-11', False)),

    M('hv1y2', L, 12, 'hv1y2-12', 'Looking back on two years in your home', 'Two years',
      'Two years of sales near you, and what they add up to.', ('Two years', 'of your home.'),
      'A good time to look at the bigger picture.',
      ['Over the past two years, homes around you have sold, the market has shifted and your home has had another stretch of everyday life.',
       'Looking at two years together shows the trend better than any single month can.',
       'I’ll keep writing every month. If there’s a topic you’d like, tell me.'],
      action=dict(kind='page', head='See the bigger picture.', text='Your home’s page shows recent sales around you. Take a look, and if something’s off, tell me.',
                  href=page('hv1y2-12'), label='See YOUR home’s page'),
      ask=('What has changed for you?', 'Reply with anything new: a project, a plan or a question. I read every reply.'),
      proof=TOP, close=dict(head='Here whenever you need me.', text='Whether it’s a question about a project or a plan years away, I’m a reply away.')),

    # ───────────── HV2 year 2, Signature ─────────────
    M('hv2y2', S, 1, 'hv2y2-01', 'Another year at your property', 'Year two',
      'What changed nearby, and what it means for you.', ('Another year,', 'another look.'),
      'A year is long enough for the properties around you to tell a new story.',
      ['It’s been a year of these notes, and I hope a few of them were useful.',
       'In a year, properties near you have sold, prices have moved and buyers have changed what they ask about. Yours has changed too, even if it’s only a new fence line.',
       'This year I’ll keep sending one note a month, with something practical in each.'],
      action=dict(kind='page', head='Start with where it stands.', text='Your private property page keeps up with sales around you. Take a look, and if something’s off, tell me.',
                  href=page('hv2y2-01'), label='View my property page'),
      ask=('What would you like to hear about?', 'Reply with a question about your property or the market. I’ll answer it, and it may shape what I write next.'),
      proof=TOP, close=dict(head='Nothing to decide.', text='These notes are here to keep you informed. When a question comes up, I’m a reply away.')),

    M('hv2y2', S, 2, 'hv2y2-02', 'Your Notice of Value is coming', 'Property taxes',
      'The county’s number and a buyer’s number are not the same thing.', ('The county’s', 'number.'),
      'Every spring the county mails a value for your property. Here’s how to read it.',
      ['Each spring, usually around the first of May, your county assessor mails a Notice of Value. It’s the number your property taxes start from.',
       'On larger properties it can be split into land and improvements, and agricultural land may be classified differently from residential land.',
       'If it looks wrong, there is a short window to protest, and the notice tells you the deadline.'],
      list=('What I’d check', [
          ('1', 'The facts.', 'Acres, square feet, outbuildings and how each is classified.'),
          ('2', 'The sales they used.', 'Properties like yours, in the study period.'),
          ('3', 'The deadline.', 'It’s printed on the notice. Late protests usually aren’t heard.')],
           'I’m not a tax advisor. For classification and tax questions, the assessor’s office or a CPA is the right call.'),
      ask=('Want a second look when it comes?', 'Reply with your notice when it arrives. I’ll pull the sales near you so you can compare.'),
      close=pg('hv2y2-02', True, 'See the sales near you now.', 'Your property page shows what has sold around you, so you’re ready when the notice comes.')),

    M('hv2y2', S, 3, 'hv2y2-03', 'Improvements that add value to land', 'Improvements',
      'Fencing, water and access usually matter more than finishes.', ('Worth it', 'or not?'),
      'On a property like yours, the best investments are often outside the house.',
      ['Every owner has a project list. On acreage and larger properties, buyers often weigh the land’s usefulness as heavily as the house.',
       'The improvements that tend to matter most make the property easier to use from day one.'],
      list=('How I think about it', [
          ('1', 'Water first.', 'A reliable well, documented water rights or irrigation.'),
          ('2', 'Fences and gates.', 'Sound, functional and easy to show.'),
          ('3', 'Access.', 'A driveway that works in winter is worth more than people expect.'),
          ('4', 'Do it for you.', 'If you’ll enjoy it for years, the payback matters less.')], None),
      ask=('Thinking about a project?', 'Reply and tell me what it is. I’ll tell you honestly how buyers tend to see it, before you spend a dollar.'),
      close=pg('hv2y2-03', True)),

    M('hv2y2', S, 4, 'hv2y2-04', 'Have you tested for radon?', 'Radon',
      'It’s common in Colorado, and buyers often test for it.', ('Test it', 'first.'),
      'You can’t see or smell it, and a test kit is inexpensive.',
      ['Radon is a natural gas that comes up from the ground, and it’s common in Colorado homes, in town and out of it.',
       'Many buyers test for it during their inspection. If the level comes back high, it usually turns into a request to install a mitigation system.',
       'Knowing your number ahead of time is good for your family, and it means no surprise later if you ever sell.'],
      list=('What to know', [
          ('1', 'Testing is simple.', 'Short-term kits are inexpensive, and your county health department has information.'),
          ('2', 'High levels can be fixed.', 'A mitigation system is a common, licensed install.'),
          ('3', 'Keep the paperwork.', 'Test results and any system install belong in your property file.')], None),
      ask=('Already have a system?', 'Reply and let me know. It’s one of the things a buyer likes to hear about.'),
      close=pg('hv2y2-04', True)),

    M('hv2y2', S, 5, 'hv2y2-05', 'How a property like yours is first seen', 'First look',
      'Most buyers see the photos and video before they see the land.', ('The first', 'showing.'),
      'For a special property, the setting has to come through on a screen.',
      ['Today the first showing is a phone screen. Buyers scroll, and the photos and video decide who drives out.',
       'For land and larger homes, that means showing the setting first: the views, the acreage and how the house sits on it.'],
      list=('What makes a strong first look', [
          ('1', 'The setting.', 'Aerial video shows what a single photo can’t.'),
          ('2', 'The light.', 'Golden hour does a lot for pasture and mountains.'),
          ('3', 'The best part first.', 'If it’s the view, lead with the view.')], None),
      ask=('What would you lead with?', 'Reply with the one view or feature you’d want buyers to see first. I’ll tell you how I’d show it.'),
      close=pg('hv2y2-05', True)),

    M('hv2y2', S, 6, 'hv2y2-06', 'What an appraiser looks at on a unique property', 'Appraisal',
      'Fewer close comparisons means more judgment.', ('The appraiser’s', 'view.'),
      'When there aren’t many sales like yours, the appraisal takes more care.',
      ['If a buyer is borrowing, the lender sends an appraiser to confirm the price.',
       'For a property with acreage, outbuildings or a view, there may be few recent sales that truly compare. The appraiser has to adjust for more differences, and the result can vary.',
       'Preparing for that before a sale protects your price.'],
      list=('What helps', [
          ('1', 'A list of improvements.', 'Wells, outbuildings, fencing and updates, with dates and costs.'),
          ('2', 'The right comparisons.', 'Sales that really match your property, not just your zip code.'),
          ('3', 'A plan if it’s low.', 'Knowing your options before it happens keeps you calm.')],
           'I’m a Certified Real Estate Negotiator (CREN). A low appraisal is one of the moments that training is for.'),
      ask=('Curious how yours might appraise?', 'Reply and I’ll pull the sales an appraiser would likely consider.'),
      close=pg('hv2y2-06', True)),

    M('hv2y2', S, 7, 'hv2y2-07', 'Reading the sales around you', 'Comps',
      'A nearby price tells you something. Not everything.', ('What a nearby', 'sale means.'),
      'When a property near you sells, it’s natural to wonder what yours would bring.',
      ['A nearby sale is useful information. With larger properties, it’s especially easy to read too much into it.',
       'Two properties a mile apart can sell far apart because of water, access, usable acres and the house itself.'],
      list=('Before you compare', [
          ('1', 'Usable land.', 'Flat, irrigated pasture and steep ground are valued differently.'),
          ('2', 'Water.', 'Wells, rights and taps change the picture.'),
          ('3', 'Improvements.', 'Barns, shops and arenas add more to some buyers than others.'),
          ('4', 'Timing.', 'A sale from last summer may not tell you much about this winter.')], None),
      ask=('Saw a sale that surprised you?', 'Reply with the address. I’ll tell you what likely drove the price, and what it means for yours.'),
      close=pg('hv2y2-07', True, 'Your nearby sales are on your page.', 'Your property page shows what has sold around you. Take a look and tell me what stands out.')),

    M('hv2y2', S, 8, 'hv2y2-08', 'Your seasonal property checklist', 'Upkeep',
      'A little each season saves a big repair later.', ('A little', 'each season.'),
      'More land means more to keep up with. A short list keeps it in hand.',
      ['Most big repairs start as small ones nobody noticed. A few minutes each season catches them early, and it keeps your property in shape for whenever you decide to sell.'],
      list=('My short list', [
          ('1', 'Spring.', 'Walk the fences, check the roof after hail, start irrigation slowly.'),
          ('2', 'Summer.', 'Mow firebreaks around buildings, check the well and pump.'),
          ('3', 'Fall.', 'Winterize water lines and irrigation, service the furnace.'),
          ('4', 'Winter.', 'Keep heat in the well house, watch outbuilding roofs under snow.')], None),
      ask=('Need a name?', 'Reply with what you need done. I know good local people and I’m happy to share.'),
      close=pg('hv2y2-08', True)),

    M('hv2y2', S, 9, 'hv2y2-09', 'What happens after you accept an offer', 'Under contract',
      'The offer is the start of the negotiating, not the end of it.', ('After', 'the yes.'),
      'On a larger property there are more inspections and more dates to manage.',
      ['Accepting an offer isn’t the finish line. It starts a set of deadlines where things can change, and on a property like yours there are usually more of them.'],
      list=('What usually comes next', [
          ('1', 'Inspections.', 'House, well, septic and sometimes outbuildings.'),
          ('2', 'Survey and title.', 'Boundaries, easements and water rights.'),
          ('3', 'Appraisal and loan.', 'If the buyer is borrowing, the lender checks the price.'),
          ('4', 'Closing.', 'Final walk-through, signing and keys.')],
           'This is where I spend a lot of my time for my sellers, and where my CREN training comes in.'),
      ask=('Have a question about any of these?', 'Reply with it. I’ll answer in plain English.'),
      proof=CREN, close=dict(head='You’d never have to chase me.', text='You’d hear from me in writing every week without asking, and right away when something changes.')),

    M('hv2y2', S, 10, 'hv2y2-10', 'Wildfire readiness and your property', 'Wildfire',
      'Buyers and insurers ask. Mitigation helps with both.', ('Ready', 'for fire season.'),
      'In Colorado, wildfire is part of owning land. Preparation shows.',
      ['More buyers ask about wildfire risk than they used to, and so do insurance companies.',
       'Work you do around the house, like clearing brush and keeping space between trees and buildings, can make a property safer and easier to insure.',
       'It also gives a buyer something reassuring to hear.'],
      list=('What to keep in mind', [
          ('1', 'Defensible space.', 'Clear brush and limbs close to the house and outbuildings.'),
          ('2', 'Records.', 'Keep receipts and photos of mitigation work.'),
          ('3', 'Local help.', 'Your county and the Colorado State Forest Service have guidance.')],
           'For coverage questions, your insurance agent is the right person to ask.'),
      ask=('Done any mitigation already?', 'Reply and tell me. It’s worth noting in your property file.'),
      close=pg('hv2y2-10', True)),

    M('hv2y2', S, 11, 'hv2y2-11', 'If you ever want to sell quietly', 'Privacy',
      'Not every sale needs to be public.', ('A quiet', 'sale.'),
      'Some owners want a sale without the attention. There are ways to do that.',
      ['There are good reasons to keep a sale private: privacy, a family situation, or simply not wanting strangers driving up the lane.',
       'There are also trade-offs. Fewer people seeing a property can mean fewer offers.',
       'The right balance is different for every owner, and it’s worth talking through before anything goes public.'],
      ask=('Is privacy important to you?', 'Reply and tell me. I’ll walk you through the options and what each one gives up, so you can choose.'),
      action=cal('hv2y2-11', 'Want to talk it through?', 'Pick a time and we’ll go over your options privately. Nothing goes public without your say.', 'Talk with me privately'),
      close=pg('hv2y2-11', True)),

    M('hv2y2', S, 12, 'hv2y2-12', 'Looking back on two years at your property', 'Two years',
      'Two years of sales near you, and what they add up to.', ('Two years', 'of your property.'),
      'A good time to look at the bigger picture.',
      ['Over the past two years, properties around you have sold, the market has shifted and your property has had another stretch of everyday life.',
       'Looking at two years together shows the trend better than any single month can.',
       'I’ll keep writing every month. If there’s a topic you’d like, tell me.'],
      action=dict(kind='page', head='See the bigger picture.', text='Your private property page shows recent sales around you. Take a look, and if something’s off, tell me.',
                  href=page('hv2y2-12'), label='View my property page'),
      ask=('What has changed for you?', 'Reply with anything new: a project, a plan or a question. I read every reply.'),
      proof=TOP, close=dict(head='Here whenever you need me.', text='Whether it’s a question about a project or a plan years away, I’m a reply away.')),
]
