let
    Source = Csv.Document(File.Contents("C:\Portfolio\data\us.csv"), [Delimiter=",", Encoding=65001]),
    Headers = Table.PromoteHeaders(Source),
    Typed = Table.TransformColumnTypes(Headers, {{"Day", type date}, {"Hospital", Int64.Type}, {"ICU", Int64.Type}, {"Admissions7d", Int64.Type}}, "en-US"),
    Month = Table.AddColumn(Typed, "Month", each Date.StartOfMonth([Day]), type date),
    Year = Table.AddColumn(Month, "Year", each Date.Year([Day]), Int64.Type)
in
    Year
