class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        i = j = 0
        merged = ""

        while i < len(word1) or j < len(word2):
            if i < len(word1):
                merged+=word1[i]
                i+=1
            if j < len(word2):
                merged+=word2[j]
                j+=1
        return merged


        # for a, b in zip(word1, word2):
        #     merged.append(a + b)
        # print("first",merged)
        
        # merged.append(word1[len(word2):])
        # print(merged)
        # merged.append(word2[len(word1):])
        # print(merged)

        # len1 = len(word1)
        # len2 = len(word2)
        # print(len1,len2)
        # merged = ""
        # w1 = 0
        # w2=0
        # n = 1
        # for i in range(len1):
        #     for j in range(len2):
        #         if n%2==1 and w1!=len1:
        #             merged +=word1[w1]
        #             w1+=1
        #             n+=1
        #         elif n%2==0 and w2!=len2:
        #             merged+=word2[w2]
        #             w2+=1
        #             n+=1
        #         else:
        #             if len(merged)==len1+len2:
        #                 break
        #             else:
        #                 if len1>len2:
        #                     merged+=word1[w1:len(word1)]
        #                 else:
        #                     merged+=word2[w2:len(word2)]          

        # print(merged)
        return merged
