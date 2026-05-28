def test_check_blacklist_user(prepare_blacklist):
    cursor=prepare_blacklist
    cursor.execute("SELECT reason FROM blacklist WHERE name='bot_clicker'")
    result=cursor.fetchone()
    assert result is not None
    assert result[0] == 'spam'
























