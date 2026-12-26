# Coupon survey data dictionary

Official schema and credit: https://archive.ics.uci.edu/dataset/603/in+vehicle+coupon+recommendation · DOI 10.24432/C5GS4P · CC BY 4.0. Names below follow the downloaded file, including `passanger` spelling. All are survey/scenario attributes; Y is stated acceptance.

| Field | Interpretation | Analysis handling |
|---|---|---|
| destination | Driving destination category | Descriptive group only |
| passanger | Passenger category | Not used in baseline |
| weather | Scenario weather | Not used in baseline |
| temperature | Scenario temperature numeric code (30,55,80) | No unit conversion assumed |
| time | Scenario time category | Descriptive group only |
| coupon | Coupon venue/type category | Sole baseline predictor |
| expiration | Validity duration (1d or 2h) | Descriptive group only |
| gender | Survey demographic category | No demographic targeting |
| age | Age bands/codes, including below21/50plus | Retain as categories; no numeric age assumption |
| maritalStatus | Marital status category | No demographic targeting |
| has_children | Binary children indicator | Not used in baseline |
| education | Education category | Not used in baseline |
| occupation | Occupation category | Not used in baseline |
| income | Income band | Not used in baseline |
| car | Free-form car category, largely missing | Excluded from baseline |
| Bar | Monthly bar visit frequency category | Not used in baseline |
| CoffeeHouse | Monthly coffeehouse frequency category | Not used in baseline |
| CarryAway | Monthly take-away frequency category | Not used in baseline |
| RestaurantLessThan20 | Monthly lower-price restaurant frequency | Not used in baseline |
| Restaurant20To50 | Monthly mid-price restaurant frequency | Not used in baseline |
| toCoupon_GEQ5min | At least 5-minute driving-distance indicator | Constant in this file |
| toCoupon_GEQ15min | At least 15-minute indicator | Descriptive group only |
| toCoupon_GEQ25min | At least 25-minute indicator | Not used in baseline |
| direction_same | Venue in same direction as destination | Complements direction_opp |
| direction_opp | Opposite direction indicator | Redundant complementary flag |
| Y | 1 accepts / 0 declines in the survey | Prediction target; not an observed purchase |

Missing tokens: empty string, nan, null, NA. No imputation. Full predictor profile is used only as a hashing/grouping key and is not exported. The dataset supplies no respondent ID or calendar timestamps suitable for person-level or chronological validation.
