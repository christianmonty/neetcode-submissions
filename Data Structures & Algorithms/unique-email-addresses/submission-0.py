class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        
        # local name @ domain name
        # remove dots from left. Not from right
        # ignore everything after + including plus on left
        # can put everything into a set and return remainder of the set
        endset = set()

        for e in emails:
            islocal = True
            local = ""
            domain = ""
            skip = False
            for char in e:
                if char == "@":
                    islocal = False
                    skip = False
                    continue
                if skip:
                    continue
                if islocal and char == "+":
                    skip = True
                elif islocal and char != ".":
                    local = local + char
                elif not islocal:
                    domain = domain + char
            fulladdr = local + "@" + domain
            endset.add(fulladdr)

        return len(endset)
                
