"""Hinge, from its engineers' paper and from the names that a published teardown found inside its Android app.
Hinge's servers are private. Where the app only holds a name, the text says so."""


def S(name, easy, how, tech, scene, signal, kind='code', eq='', parts=()):
    d = dict(name=name, easy=easy, how=how, tech=tech, signal=signal, kind=kind,
             scene=dict(zip(('kind', 'item', 'to', 'label'), scene)))
    if eq:
        d['eq'] = eq
    if parts:
        d['parts'] = list(parts)
    return d


PAPER = ('Paper by Hinge’s engineers, UMAP 2026', 'https://dl.acm.org/doi/10.1145/3774935.3807906')
APP = ('Teardown of the Android app by A. Beri, 2026', 'https://berispills.substack.com/p/i-decompiled-hinge-the-princess-is')


def L(name, term, line, lit, on, scene, src, note, beats, cut):
    """A part with its own scene. Each beat is (second, plain sentence, technical sentence)."""
    return dict(name=name, term=term, line=line, lit=lit, on=on, beats=[list(b) for b in beats], cut=cut, note=note,
                easy=' '.join(b[1] for b in beats), how=' '.join(b[1] for b in beats), tech=' '.join(b[2] for b in beats),
                signal=src[0], ref=src[1], kind='code', scene=dict(kind=scene))


HINGE = dict(
    v=4, title='Hinge', url='https://hinge.co/',
    what='It scores each pair in both directions, sets the order of your feed on its server, and logs how you look.',
    easy='It guesses who will like each other. Its server sets the order you see.',
    tech='A two-tower model scores both directions. The server ranks each batch, and the client logs exposure and dwell time.',
    model='The people, times and dots are examples.',
    scan=[
        dict(f='From a paper by Hinge’s engineers, 2026', l=['T_R', 'T_P', 'rating', 'like', 'skip', 'p(like)', 'p(recip)', 'p(match) = p(like) × p(recip)']),
        dict(f='From the Android app, version 10.13.0', l=[
            'Enhancements', 'MostCompatible', 'ExploratoryRec', 'CuratedDiscover', 'SecondChance',
            'discover_subject(id, batchId, userId, positionInBatch, ratingToken, recommendationSource)',
            'REC_61_ExploratoryRecsV1', 'isExploratoryRec', 'tailoredProfilePredictionId', 'photoSmartOrder',
            'Profile Viewed, Time Spent on Profile', 'topPhotoContentId', 'LikeWithComment', 'RoseWithComments',
            'likes_you_profile_feeds(userId, feedId, sortOrder)', 'ORDER BY CASE initiatedWith WHEN \'superlike\' THEN 0 ELSE 1 END',
            'all_incoming_likes_view', 'sort_incoming_likes', 'priority_likes_send', 'sorted_hidden_likes_profiles(userId, sortOrder, reason)',
            'RatingLimit', 'OutOfLikes', 'LikesWillReplenish', 'yourTurnMatchLimit', 'isYourType', 'wrongTraits', 'reasonCodes', 'MAT_19_YouPick3',
            'PaywallPlacement, 91 entries', 'PaywallFrequencyDecision', 'MON_110_ContextualPaywalls', 'MON_90_PersonalizeSubDefaults',
            'MON_116_PersonalizedImagery', 'MON_54_ThirdTier', 'OfferEligibilityV2Response(discountReason, offerType)', 'AppLifecycleEvent',
            'ReplyNudge(daysSinceLastMessageReceived)', 'WelcomeBackInterstitial', 'FreshStart', 'DORMANT', 'af_reengagement_window',
            'previousAlcPriorityLikePurchaser', 'MON_115_SignalsStrugglerQualification', 'SignalsStrugglerQualificationImpressionTask',
            'flag/textreview', 'chat_insights_opt_out', 'selfieVerified'])],
    parts=[
        L('Scores a pair both ways', 'Reciprocal two-tower scoring', 'p(match) = p(like) × p(recip)', ['p(like)', 'p(recip)', 'p(match)'], [.3, 3.4, 6.6],
          'hx-score', PAPER, 'The dots are examples.', [
              (0, 'A model guesses if you will like each person.', 'A two-tower model scores p(like). You are the rater, they are the profile.'),
              (3.4, 'The same model swaps sides. It guesses if they will like you.', 'p(recip) reuses both towers with the roles reversed.'),
              (6.6, 'The two chances multiply. The highest scores stay.', 'The product ranks each pair. A dot product makes it cheap to cut a large pool.')],
          'The feed fills with people you like who will not like you back.'),
        L('Sets the order of your feed', 'Server-ordered batch', 'discover_subject(id, batchId, userId, positionInBatch, ratingToken, recommendationSource)',
          ['batchId', 'positionInBatch', 'recommendationSource', 'ratingToken'], [.4, 3.2, 3.3, 6.4], 'hx-batch', APP, 'The five people are examples. The real batch size is not known.', [
              (0, 'Hinge’s server sends people in a batch.', 'Rows land in a local table, discover_subject, under one batchId.'),
              (3.2, 'Each person already has a place in the line.', 'The server writes positionInBatch and the source that picked the row.'),
              (6.4, 'The app only shows the next one. Your answer goes back with their tag.', 'The client does no sort. Each like or skip returns the ratingToken.')],
          'The app has no order of its own. It has no next person to show.'),
        L('Records how you look', 'Exposure and dwell logging', 'Profile Viewed, Time Spent on Profile', ['Profile Viewed', 'Time Spent on Profile'], [.3, 6.6],
          'hx-record', APP, 'The times are examples.', [
              (0, 'You open a profile. A clock starts.', 'The event stores the time you enter the profile.'),
              (2.2, 'The app writes down each photo you see, in order.', 'It logs the photos and prompts you saw and their order.'),
              (6.6, 'You leave. The record keeps your time and the guess that picked them.', 'It stores exit time, Time Spent on Profile and the prediction ID.')],
          'Hinge sees only likes and skips. It cannot tell a long look from a quick one.'),
        L('Puts Roses first', 'Priority sort on like type', 'ORDER BY CASE initiatedWith WHEN \'superlike\' THEN 0 ELSE 1 END',
          ['initiatedWith', '\'superlike\'', '0', '1', 'ORDER BY'], [.4, 2.9, 2.9, 3.6, 6.4], 'hx-likes', APP, 'The six likes are examples.', [
              (0, 'The app reads who liked you, and how.', 'initiatedWith is superlike, standard or priority.'),
              (2.9, 'A Rose gets 0. Every other like gets 1.', 'In the code, a Rose is a superlike.'),
              (6.4, 'Low numbers go first. Roses move to the top.', 'The query runs on the phone, over likes already stored there.')],
          'A Rose waits in line with every other like.'),
        L('Finds moments to sell', 'Paywall placements', 'PaywallPlacement, 91 entries', ['91 entries', 'PaywallPlacement'], [.3, 3.2],
          'hx-paywall', APP, 'The positions on the grid are ours.', [
              (0, 'The app has a list of 91 places to show an offer.', 'PaywallPlacement has 90 named entries and one Unknown.'),
              (3.2, 'The names tell you the moment. You run out of likes. You have no matches.', 'AllLikesUsedDiscoverDirect. MatchListEmptyStateUpsell.'),
              (8.6, 'Two names start with “Churn”. That word means people who leave.', 'ChurnAlcUpsellRose and ChurnAlcUpsellBoost. What triggers them is not in the app.')],
          'The app has no named moments to show an offer.'),
        L('Tests on “strugglers”', 'Server-side experiment', 'MON_115_SignalsStrugglerQualification', ['SignalsStruggler', 'Qualification', 'MON'], [.3, 3.2, 6.6],
          'hx-struggler', APP, 'The people are examples. Dashed parts are not in the app.', [
              (0, 'The app holds a test. Its name is Signals Struggler.', 'MON_115 sits in the app with a task that enrols people.'),
              (3.2, 'Hinge’s server picks who goes in. The rule is not in the app.', 'The qualification rule runs on the server.'),
              (6.6, 'People go into two groups. The app does not say what each group sees.', 'SSQ-C reads as the control and SSQ-T1 as the test. MON is the prefix on money tests.')],
          'Everyone sees the same thing, so there is nothing to compare.') | dict(conf=2),
    ])
