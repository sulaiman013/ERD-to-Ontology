# Tables and columns

Agreement
  Agreement_Identifier integer
  Agreement_Name varchar
  Agreement_Original_Inception_Date timestamp
  Product_Identifier integer
  Agreement_Type_Code varchar

Catastrophe
  Catastrophe_Identifier integer
  Catastrophe_Type_Code varchar
  Catastrophe_Name varchar
  Industry_Catastrophe_Code varchar
  Company_Catastrophe_Code varchar

Location_Address
  Location_Address_Identifier integer
  Line_1_Address varchar
  Municipality_Name varchar
  Line_2_Address varchar
  Postal_Code varchar
  Country_Code varchar
  State_Code varchar
  Begin_Date timestamp
  End_Date timestamp

Party
  Party_Identifier bigint
  Party_Name varchar
  Begin_Date timestamp
  End_Date timestamp
  Party_Type_Code varchar

Party_Role
  Party_Role_Code varchar
  Party_Role_Name varchar
  Party_Role_Description varchar

Agreement_Party_Role
  Agreement_Identifier integer
  Party_Identifier bigint
  Party_Role_Code varchar
  Effective_Date timestamp
  Expiration_Date timestamp

Person
  Person_Identifier bigint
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
  Physical_Location_Identifier integer
  Physical_Location_Name varchar
  Latitude_Value double
  Longitude_Value double
  Altitude_Value double
  Altitude_Mean_Sea_Level_Value double
  Horizontal_Accuracy_Value double
  Vertical_Accuracy_Value double
  Travel_Direction_Description varchar
  Location_Address_Identifier integer

Geographic_Location
  Geographic_Location_Identifier integer
  Parent_Geographic_Location_Identifier integer
  Geographic_Location_Type_Code varchar
  Location_Code varchar
  Location_Name varchar
  Location_Number varchar
  State_Code varchar
  Location_Address_Identifier integer
  Physical_Location_Identifier integer

Insurable_Object
  Insurable_Object_Identifier integer
  Geographic_Location_Identifier integer
  Insurable_Object_Type_Code varchar

Occurrence
  Occurrence_Identifier integer
  Catastrophic_Event_Indicator varchar
  Geographic_Location_Identifier integer
  Occurrence_Begin_Date timestamp
  Occurrence_End_Date timestamp
  Occurrence_Begin_Time varchar
  Occurrence_End_Time varchar
  Occurrence_Name varchar

Policy
  Policy_Identifier integer
  Effective_Date timestamp
  Expiration_Date timestamp
  Policy_Number varchar
  Status_Code varchar
  Geographic_Location_Identifier integer

Policy_Coverage_Detail
  Effective_Date timestamp
  Policy_Coverage_Detail_Identifier integer
  Coverage_Identifier integer
  Insurable_Object_Identifier integer
  Policy_Identifier integer
  Coverage_Part_Code varchar
  Coverage_Description varchar
  Expiration_Date timestamp
  Coverage_Inclusion_Exclusion_Code varchar

Claim
  Claim_Identifier integer
  Catastrophe_Identifier integer
  Claim_Description varchar
  Claims_Made_Date timestamp
  Company_Claim_Number varchar
  Company_Subclaim_Number varchar
  Insurable_Object_Identifier integer
  Occurrence_Identifier integer
  Entry_Into_Claims_Made_Program_Date timestamp
  Claim_Open_Date timestamp
  Claim_Close_Date timestamp
  Claim_Reopen_Date timestamp
  Claim_Status_Code varchar
  Claim_Reported_Date timestamp

Claim_Amount
  Claim_Amount_Identifier bigint
  Claim_Identifier integer
  Claim_Offer_Identifier integer
  Amount_Type_Code varchar
  Event_Date timestamp
  Claim_Amount decimal
  Insurance_Type_Code varchar

Claim_Coverage
  Claim_Identifier integer
  Effective_Date timestamp
  Policy_Coverage_Detail_Identifier integer

Expense_Payment
  Claim_Amount_Identifier bigint

Expense_Reserve
  Claim_Amount_Identifier bigint

Loss_Payment
  Claim_Amount_Identifier bigint

Loss_Reserve
  Claim_Amount_Identifier bigint

Policy_Amount
  Policy_Amount_Identifier bigint
  Geographic_Location_Identifier integer
  Policy_Identifier integer
  Effective_Date timestamp
  Amount_Type_Code varchar
  Earning_Begin_Date timestamp
  Earning_End_Date timestamp
  Policy_Coverage_Detail_Identifier integer
  Policy_Amount decimal
  Insurable_Object_Identifier integer
  Insurance_Type_Code varchar

Premium
  Policy_Amount_Identifier bigint
