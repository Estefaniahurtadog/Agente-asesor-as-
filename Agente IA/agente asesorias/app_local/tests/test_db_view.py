import unittest

from db_view import DatabaseViewError, ViewConfig, validate_read_query


class ValidateReadQueryTests(unittest.TestCase):
    def setUp(self):
        self.config = ViewConfig(
            server="qa",
            database="banktrade_qa",
            schema="dbo",
            view="approved_view",
            driver="ODBC Driver 18 for SQL Server",
            auth_mode="windows",
            username="",
            password="",
        )

    def test_select_is_restricted_to_configured_view_and_capped(self):
        sql = validate_read_query(
            "SELECT [ID], [STATUS] FROM [dbo].[approved_view] "
            "WHERE [STATUS] = 'OPEN'",
            self.config,
        )

        self.assertIn("SELECT TOP 100", sql)
        self.assertIn("'OPEN'", sql)

    def test_existing_limit_cannot_exceed_maximum(self):
        sql = validate_read_query(
            "SELECT TOP (500) * FROM [dbo].[approved_view]",
            self.config,
        )

        self.assertIn("TOP 100", sql)

    def test_other_view_is_rejected(self):
        with self.assertRaises(DatabaseViewError):
            validate_read_query("SELECT * FROM [dbo].[other_view]", self.config)

    def test_remote_column_qualifier_is_rejected(self):
        sql = (
            "SELECT [linked].[otherdb].[dbo].[other_view].[ID] "
            "FROM [dbo].[approved_view]"
        )
        with self.assertRaises(DatabaseViewError):
            validate_read_query(sql, self.config)

    def test_join_is_rejected(self):
        sql = (
            "SELECT a.[ID] FROM [dbo].[approved_view] a "
            "JOIN [dbo].[other_view] b ON a.[ID] = b.[ID]"
        )
        with self.assertRaises(DatabaseViewError):
            validate_read_query(sql, self.config)

    def test_subquery_is_rejected(self):
        sql = "SELECT * FROM (SELECT * FROM [dbo].[approved_view]) q"
        with self.assertRaises(DatabaseViewError):
            validate_read_query(sql, self.config)

    def test_non_select_statement_is_rejected(self):
        with self.assertRaises(DatabaseViewError):
            validate_read_query("DELETE FROM [dbo].[approved_view]", self.config)

    def test_unapproved_function_is_rejected(self):
        sql = "SELECT OPENROWSET('provider', 'connection', 'query') FROM [dbo].[approved_view]"
        with self.assertRaises(DatabaseViewError):
            validate_read_query(sql, self.config)

    def test_multiple_statements_are_rejected(self):
        sql = "SELECT * FROM [dbo].[approved_view]; DELETE FROM [dbo].[approved_view]"
        with self.assertRaises(DatabaseViewError):
            validate_read_query(sql, self.config)


if __name__ == "__main__":
    unittest.main()
