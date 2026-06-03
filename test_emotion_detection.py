from EmotionDetection.emotion_detector import emotion_detector
import unittest


class TestEmotionAnalyzer(unittest.TestCase):

    def test_emotion_analyzer(self):

        result_1 = emotion_detector('I am excited about her results')
        self.assertEqual(
            result_1['dominant_emotion'],
            'joy'
        )

        result_2 = emotion_detector('I am really furious on his actions.')
        self.assertEqual(
            result_2['dominant_emotion'],
            'anger'
        )

        result_3 = emotion_detector(
            'I feel disgusted just hearing about this'
        )
        self.assertEqual(
            result_3['dominant_emotion'],
            'disgust'
        )

        result_4 = emotion_detector('I am feeling sad as my scores are low.')
        self.assertEqual(
            result_4['dominant_emotion'],
            'sadness'
        )

        result_5 = emotion_detector(
            'I am scared to ride this bike.'
        )
        self.assertEqual(
            result_5['dominant_emotion'],
            'fear'
        )


unittest.main()