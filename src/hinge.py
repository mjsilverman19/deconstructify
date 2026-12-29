"""Hinge, taken apart from its own pages and interviews. Hinge's code is private."""


def S(name, easy, how, tech, scene, signal, kind='code', eq='', parts=()):
    d = dict(name=name, easy=easy, how=how, tech=tech, signal=signal, kind=kind,
             scene=dict(zip(('kind', 'item', 'to', 'label'), scene)))
    if eq:
        d['eq'] = eq
    if parts:
        d['parts'] = list(parts)
    return d


HOW = 'Hinge, “How we connect daters”'
TC = 'TechCrunch interview with Hinge’s CEO, 2018'
NEWS = 'Hinge newsroom, 2025'
HELP = 'Hinge Help Center'
ALG = 'The published algorithm, not Hinge’s code'

HINGE = dict(
    v=4, title='Hinge', url='https://hinge.co/how-we-connect-daters',
    what='It predicts who will like each other, then shows you to each other.',
    easy='It learns who you like, and finds people who may like you back.',
    tech='It filters candidates by mutual constraints, predicts two-way interest with deep learning, and draws on stable matching for a daily pick.',
    model='The animations are sketches of each idea, so their numbers are made up. Hinge’s own code is private.',
    parts=[
        S('Collects your profile', 'You add photos, answer fun questions and say who you’re looking for.',
          'You add photos or videos, answer prompts and set preferences such as age, distance and religion.',
          'Inputs are profile media, prompt answers and structured preferences: age, distance, ethnicity, religion and relationship type. Subscribers can add more, such as height and politics.',
          ('collect', 'heart', 'person', 'answers'), HOW, parts=[
              S('Marks your dealbreakers', 'You pick the things you won’t budge on.',
                'You can turn a preference into a dealbreaker. Hinge then treats it as a rule.',
                'A dealbreaker changes a soft preference into a hard constraint on the candidate set.',
                ('lock', 'heart', 'key', 'rules'), HOW)]),
        S('Rules people out', 'It hides anyone who breaks your rules, or whose rules you break.',
          'It shows two people to each other only if each one meets the other’s dealbreakers.',
          'The candidate set is the intersection of both people’s hard constraints, so the filter is symmetric.',
          ('filter', 'person', 'person', 'people'), HOW,
          eq='shown = you pass their rules and they pass yours'),
        S('Learns your taste', 'It watches who you like and who you skip.',
          'Each like and match teaches it what you’re drawn to. A quick skip may count as “not a match”.',
          'Likes, matches and skips are implicit feedback. Hinge names all three as signals and doesn’t publish their weights.',
          ('swipe', 'person', 'heart', 'profiles'), HOW, parts=[
              S('Adjusts after every like', 'Every like makes the next guess a bit better.',
                'New activity updates its picture of your taste, so later recommendations fit better.',
                'Hinge says recommendations align with behavior over time. The update schedule isn’t public.',
                ('learn', 'heart', 'star', 'likes'), HOW),
              S('Finds shared patterns', 'It notices when people with your taste like the same person.',
                'It looks for patterns in who you and other people tend to like.',
                'This probably works like collaborative filtering: overlap between users’ like histories helps predict new likes.',
                ('nearest', 'person', 'person', 'tastes'), HELP + ' names the shared patterns, not the method', 'guess')]),
        S('Predicts a mutual like', 'It guesses whether you’d like them and they’d like you.',
          'A deep learning system, updated in 2025, predicts whether interest will go both ways.',
          'A deep learning recommender estimates mutual compatibility. Match Group reported over 15% more matches and contact exchanges after its global launch.',
          ('score', 'heart', 'person', 'signals'), NEWS + ', and Match Group’s Q1 2025 remarks', parts=[
              S('Scores both directions', 'One yes isn’t enough. It needs two.',
                'It probably estimates your interest in them and their interest in you, then combines the two.',
                'Reciprocal recommenders often multiply the two one-way probabilities, so one low value sinks the pair. Hinge hasn’t published its formula.',
                ('merge', 'heart', 'heart', 'guesses'), 'Common method for two-sided recommendations', 'guess',
                'chance of a match = you like them × they like you')]),
        S('Orders your feed', 'The people it thinks you’ll click with come up in Discover.',
          'It fills Discover with people who fit your preferences and whose preferences you fit.',
          'Discover ranks candidates by predicted mutual interest. The ranking function is private.',
          ('rank', 'person', 'person', 'people'), HELP + ', Discover feed'),
        S('Pairs you once a day', 'Each day it picks one person for you, and picks you for them.',
          'Most Compatible pairs two people, so the person you see also sees you.',
          'In 2018, Hinge said it adapted the Gale-Shapley algorithm for this. It isn’t clear whether the 2025 system still uses it.',
          ('pair', 'person', 'person', 'people'), TC, parts=[
              S('Makes offers in order', 'Everyone asks their favorite first.',
                'In the published method, each person proposes to their top choice, then moves down the list after a no.',
                'Gale-Shapley deferred acceptance: free proposers propose in preference order, and each receiver holds the best offer so far.',
                ('pair', 'person', 'heart', 'people'), ALG),
              S('Swaps for a better offer', 'You can trade up if someone better asks.',
                'A person who holds an offer drops it when a better one arrives. The rejected person proposes again.',
                'Acceptance is provisional. The process ends after at most n² proposals and leaves no blocking pair.',
                ('compare', 'person', 'heart', 'offers'), ALG, eq='most proposals = n × n'),
              S('Puts everyone in one pool', 'It works for everyone, not only men paired with women.',
                'For people who don’t date across two fixed groups, it uses a version with one shared pool.',
                'The stable roommates problem drops the two-sided split. Unlike stable marriage, a stable solution may not exist.',
                ('network', 'person', 'person', 'people'), TC)]),
        S('Asks how the date went', 'After you meet, it asks if you’d see them again.',
          'A “We Met” survey asks about the date, so it can learn from what happens in real life.',
          'We Met adds an outcome label from outside the app. Likes alone can’t supply it.',
          ('loop', 'heart', 'person', 'dates'), HELP + ' and Bustle'),
    ])
