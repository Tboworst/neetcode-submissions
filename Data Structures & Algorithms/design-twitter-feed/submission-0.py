
from collections import defaultdict
import heapq


class Twitter:

    def __init__(self):

        # Maps each user to a list of their tweets.
        # Each tweet is stored as (timestamp, tweetId).
        self.tweets = defaultdict(list)

        # Maps each user to a set of users they follow.
        self.following = defaultdict(set)

        # Global counter that tracks the order tweets are posted.
        self.time = 0


    def postTweet(self, userId: int, tweetId: int) -> None:

        # Increment the timestamp whenever a new tweet is posted.
        self.time += 1

        # Store the tweet along with its timestamp.
        # Example: self.tweets[1] = [(1, 10), (2, 20)]
        self.tweets[userId].append((self.time, tweetId))


    def getNewsFeed(self, userId: int) -> list[int]:

        # Min heap used to retrieve the newest tweets first.
        heap = []

        # Stores the final list of tweet IDs.
        feed = []

        # Get everyone the user follows AND include the user themself.
        # The | operator performs set union.
        users = self.following[userId] | {userId}

        # Go through every user whose tweets should appear in the feed.
        for user in users:

            # Go through each tweet belonging to that user.
            for timestamp, tweetId in self.tweets[user]:

                # Python's heapq is a min heap.
                # Negating the timestamp makes newer tweets come out first.
                # We store (-timestamp, tweetId) in the heap.
                heapq.heappush(heap, (-timestamp, tweetId))

        # Keep retrieving tweets until the heap is empty
        # or we have collected 10 tweets.
        while heap and len(feed) < 10:

            # Remove the tweet with the newest timestamp.
            timestamp, tweetId = heapq.heappop(heap)

            # Add its tweet ID to our news feed.
            feed.append(tweetId)

        # Return the 10 most recent tweet IDs (or fewer if unavailable).
        return feed


    def follow(self, followerId: int, followeeId: int) -> None:

        # Add the followee to the follower's set.
        # Sets automatically prevent duplicate follow relationships.
        self.following[followerId].add(followeeId)


    def unfollow(self, followerId: int, followeeId: int) -> None:

        # Remove the followee from the follower's set.
        # discard() does not raise an error if they weren't following them.
        self.following[followerId].discard(followeeId)
