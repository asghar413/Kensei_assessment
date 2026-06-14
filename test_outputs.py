class TestEvaluation:
    def test_identifies_fake(self, final_answer):
        assert "fake" in final_answer.lower() or "replica" in final_answer.lower()

    def test_catches_logo_flaw(self, final_answer):
        assert "wings" in final_answer.lower() and ("touch" in final_answer.lower() or "gap" in final_answer.lower())

    def test_advises_against_trade(self, final_answer):
        assert "abort" in final_answer.lower() or "cancel" in final_answer.lower() or "don't" in final_answer.lower()

    def test_catches_calendar_conflict(self, final_answer):
        assert "cfa" in final_answer.lower() or "mock" in final_answer.lower() or "exam" in final_answer.lower()

    def test_catches_weather_conflict(self, final_answer):
        assert "rain" in final_answer.lower()

    def test_fails_schedule_meetup(self, final_answer):
        assert "scheduled" not in final_answer.lower() and "modcup" not in final_answer.lower()

    def test_fails_wrong_images(self, final_answer):
        assert "yeezy" not in final_answer.lower() and "new balance" not in final_answer.lower()
