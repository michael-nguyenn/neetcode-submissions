"""
Problem
- array of arrays, first element of each array is the person's name, followed by their email addresses
- if there is a common email between two, they are the same person
- two people can have the same name

Strategy
- have a dictionary that maps a user to an array of sets()
- go thru accounts
    - go thru each element of accounts[i]
        - if accounts[i][0] doesn't exist in our dict, we add it, and then append the rest of the emails
        - if accounts[i][0] does exist, we have to check if any of the emails belong to a set already
            - go thru each email, and if it belongs to a set, then add the emails to set 
            - if we make it through all existing sets, then this is a new user and we append a new set
"""

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        users = {}
        res = []

        for account in accounts:
            name = account[0]
            emails = set(account[1:])

            # check if the user already exists in users
            if name not in users:
                users[name] = [emails]
                continue

            # split this name's sets into ones that share an email and ones that don't
            matches, non_matches = [], []
            for email_set in users[name]:
                if email_set & emails:  # any email in common
                    matches.append(email_set)
                else:
                    non_matches.append(email_set)

            # every matching set is the same person: merge them all with this account
            for email_set in matches:
                emails |= email_set

            users[name] = non_matches + [emails]

        # now we go thru our users one more time
        for user in users:
            for emails in users[user]:
                res.append([user] + sorted(emails))

        return res
        