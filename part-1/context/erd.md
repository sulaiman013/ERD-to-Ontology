# Entity relationship diagram, as text

PK is a primary key, FK is a foreign key.

Agreement
  Agreement_Identifier integer PK
  Agreement_Name varchar
  Agreement_Original_Inception_Date timestamp
  Product_Identifier integer
  Agreement_Type_Code varchar

Catastrophe
  Catastrophe_Identifier integer PK
  Catastrophe_Type_Code varchar
  Catastrophe_Name varchar
  Industry_Catastrophe_Code varchar
  Company_Catastrophe_Code varchar

Location_Address
  Location_Address_Identifier integer PK
  Line_1_Address varchar
  Municipality_Name varchar
  Line_2_Address varchar
  Postal_Code varchar
  Country_Code varchar
  State_Code varchar
  Begin_Date timestamp
  End_Date timestamp

Party
  Party_Identifier bigint PK
  Party_Name varchar
  Begin_Date timestamp
  End_Date timestamp
  Party_Type_Code varchar

Party_Role
  Party_Role_Code varchar PK
  Party_Role_Name varchar
  Party_Role_Description varchar

Agreement_Party_Role
  Agreement_Identifier integer PK FK
  Party_Identifier bigint PK FK
  Party_Role_Code varchar PK FK
  Effective_Date timestamp PK
  Expiration_Date timestamp

Person
  Person_Identifier bigint PK FK
  First_Name varchar
  Middle_Name varchar
  Last_Name varchar
  Full_Legal_Name varchar
  Nickname varchar
  Suffix_Name varchar
  Birth_Date timestamp
  Birth_Place_Name varchar
  Gender_Code varchar
  Prefix_Name varchar

Physical_Location
  Physical_Location_Identifier integer PK
  Physical_Location_Name varchar
  Latitude_Value double
  Longitude_Value double
  Altitude_Value double
  Altitude_Mean_Sea_Level_Value double
  Horizontal_Accuracy_Value double
  Vertical_Accuracy_Value double
  Travel_Direction_Description varchar
  Location_Address_Identifier integer FK

Geographic_Location
  Geographic_Location_Identifier integer PK
  Parent_Geographic_Location_Identifier integer
  Geographic_Location_Type_Code varchar
  Location_Code varchar
  Location_Name varchar
  Location_Number varchar
  State_Code varchar
  Location_Address_Identifier integer FK
  Physical_Location_Identifier integer FK

Insurable_Object
  Insurable_Object_Identifier integer PK
  Geographic_Location_Identifier integer FK
  Insurable_Object_Type_Code varchar

Occurrence
  Occurrence_Identifier integer PK
  Catastrophic_Event_Indicator varchar
  Geographic_Location_Identifier integer FK
  Occurrence_Begin_Date timestamp
  Occurrence_End_Date timestamp
  Occurrence_Begin_Time varchar
  Occurrence_End_Time varchar
  Occurrence_Name varchar

Policy
  Policy_Identifier integer PK FK
  Effective_Date timestamp
  Expiration_Date timestamp
  Policy_Number varchar
  Status_Code varchar
  Geographic_Location_Identifier integer FK

Policy_Coverage_Detail
  Effective_Date timestamp PK
  Policy_Coverage_Detail_Identifier integer PK
  Coverage_Identifier integer
  Insurable_Object_Identifier integer FK
  Policy_Identifier integer FK
  Coverage_Part_Code varchar
  Coverage_Description varchar
  Expiration_Date timestamp
  Coverage_Inclusion_Exclusion_Code varchar

Claim
  Claim_Identifier integer PK
  Catastrophe_Identifier integer FK
  Claim_Description varchar
  Claims_Made_Date timestamp
  Company_Claim_Number varchar
  Company_Subclaim_Number varchar
  Insurable_Object_Identifier integer FK
  Occurrence_Identifier integer FK
  Entry_Into_Claims_Made_Program_Date timestamp
  Claim_Open_Date timestamp
  Claim_Close_Date timestamp
  Claim_Reopen_Date timestamp
  Claim_Status_Code varchar
  Claim_Reported_Date timestamp

Claim_Amount
  Claim_Amount_Identifier bigint PK
  Claim_Identifier integer FK
  Claim_Offer_Identifier integer
  Amount_Type_Code varchar
  Event_Date timestamp
  Claim_Amount decimal
  Insurance_Type_Code varchar

Claim_Coverage
  Claim_Identifier integer PK FK
  Effective_Date timestamp PK FK
  Policy_Coverage_Detail_Identifier integer PK FK

Expense_Payment
  Claim_Amount_Identifier bigint PK FK

Expense_Reserve
  Claim_Amount_Identifier bigint PK FK

Loss_Payment
  Claim_Amount_Identifier bigint PK FK

Loss_Reserve
  Claim_Amount_Identifier bigint PK FK

Policy_Amount
  Policy_Amount_Identifier bigint PK
  Geographic_Location_Identifier integer FK
  Policy_Identifier integer FK
  Effective_Date timestamp FK
  Amount_Type_Code varchar
  Earning_Begin_Date timestamp
  Earning_End_Date timestamp
  Policy_Coverage_Detail_Identifier integer FK
  Policy_Amount decimal
  Insurable_Object_Identifier integer FK
  Insurance_Type_Code varchar

Premium
  Policy_Amount_Identifier bigint PK FK

# Relationships

- One Agreement has zero, one or many Agreement_Party_Role: Agreement_Party_Role.Agreement_Identifier = Agreement.Agreement_Identifier
- One Party has zero, one or many Agreement_Party_Role: Agreement_Party_Role.Party_Identifier = Party.Party_Identifier
- One Party_Role has zero, one or many Agreement_Party_Role: Agreement_Party_Role.Party_Role_Code = Party_Role.Party_Role_Code
- One Catastrophe has zero, one or many Claim: Claim.Catastrophe_Identifier = Catastrophe.Catastrophe_Identifier
- One Insurable_Object has zero, one or many Claim: Claim.Insurable_Object_Identifier = Insurable_Object.Insurable_Object_Identifier
- One Occurrence has zero, one or many Claim: Claim.Occurrence_Identifier = Occurrence.Occurrence_Identifier
- One Claim has zero, one or many Claim_Amount: Claim_Amount.Claim_Identifier = Claim.Claim_Identifier
- One Claim has zero, one or many Claim_Coverage: Claim_Coverage.Claim_Identifier = Claim.Claim_Identifier
- One Policy_Coverage_Detail has zero, one or many Claim_Coverage: Claim_Coverage.Effective_Date = Policy_Coverage_Detail.Effective_Date, Claim_Coverage.Policy_Coverage_Detail_Identifier = Policy_Coverage_Detail.Policy_Coverage_Detail_Identifier
- One Claim_Amount has at most one Expense_Payment: Expense_Payment.Claim_Amount_Identifier = Claim_Amount.Claim_Amount_Identifier
- One Claim_Amount has at most one Expense_Reserve: Expense_Reserve.Claim_Amount_Identifier = Claim_Amount.Claim_Amount_Identifier
- One Location_Address has zero, one or many Geographic_Location: Geographic_Location.Location_Address_Identifier = Location_Address.Location_Address_Identifier
- One Physical_Location has zero, one or many Geographic_Location: Geographic_Location.Physical_Location_Identifier = Physical_Location.Physical_Location_Identifier
- One Geographic_Location has zero, one or many Insurable_Object: Insurable_Object.Geographic_Location_Identifier = Geographic_Location.Geographic_Location_Identifier
- One Claim_Amount has at most one Loss_Payment: Loss_Payment.Claim_Amount_Identifier = Claim_Amount.Claim_Amount_Identifier
- One Claim_Amount has at most one Loss_Reserve: Loss_Reserve.Claim_Amount_Identifier = Claim_Amount.Claim_Amount_Identifier
- One Geographic_Location has zero, one or many Occurrence: Occurrence.Geographic_Location_Identifier = Geographic_Location.Geographic_Location_Identifier
- One Party has at most one Person: Person.Person_Identifier = Party.Party_Identifier
- One Location_Address has zero, one or many Physical_Location: Physical_Location.Location_Address_Identifier = Location_Address.Location_Address_Identifier
- One Agreement has at most one Policy: Policy.Policy_Identifier = Agreement.Agreement_Identifier
- One Geographic_Location has zero, one or many Policy: Policy.Geographic_Location_Identifier = Geographic_Location.Geographic_Location_Identifier
- One Geographic_Location has zero, one or many Policy_Amount: Policy_Amount.Geographic_Location_Identifier = Geographic_Location.Geographic_Location_Identifier
- One Policy has zero, one or many Policy_Amount: Policy_Amount.Policy_Identifier = Policy.Policy_Identifier
- One Insurable_Object has zero, one or many Policy_Amount: Policy_Amount.Insurable_Object_Identifier = Insurable_Object.Insurable_Object_Identifier
- One Policy_Coverage_Detail has zero, one or many Policy_Amount: Policy_Amount.Effective_Date = Policy_Coverage_Detail.Effective_Date, Policy_Amount.Policy_Coverage_Detail_Identifier = Policy_Coverage_Detail.Policy_Coverage_Detail_Identifier
- One Insurable_Object has zero, one or many Policy_Coverage_Detail: Policy_Coverage_Detail.Insurable_Object_Identifier = Insurable_Object.Insurable_Object_Identifier
- One Policy has zero, one or many Policy_Coverage_Detail: Policy_Coverage_Detail.Policy_Identifier = Policy.Policy_Identifier
- One Policy_Amount has at most one Premium: Premium.Policy_Amount_Identifier = Policy_Amount.Policy_Amount_Identifier
