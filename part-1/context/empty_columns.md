
# Columns that hold no values

These columns exist, but every row is empty:

- Agreement: Product_Identifier, Agreement_Type_Code
- Catastrophe: Catastrophe_Type_Code, Industry_Catastrophe_Code, Company_Catastrophe_Code
- Location_Address: Line_2_Address, Begin_Date, End_Date
- Party: Party_Name, Begin_Date, End_Date, Party_Type_Code
- Party_Role: Party_Role_Description
- Agreement_Party_Role: Expiration_Date
- Person: Nickname, Suffix_Name, Birth_Place_Name, Gender_Code, Prefix_Name
- Physical_Location: Physical_Location_Name, Altitude_Value, Altitude_Mean_Sea_Level_Value, Horizontal_Accuracy_Value, Vertical_Accuracy_Value, Travel_Direction_Description
- Geographic_Location: Parent_Geographic_Location_Identifier, Geographic_Location_Type_Code, Location_Code, Location_Number
- Insurable_Object: Insurable_Object_Type_Code
- Occurrence: Catastrophic_Event_Indicator, Occurrence_Begin_Time, Occurrence_End_Time, Occurrence_Name
- Policy: Status_Code
- Policy_Coverage_Detail: Coverage_Identifier, Coverage_Part_Code, Coverage_Description, Coverage_Inclusion_Exclusion_Code
- Claim: Claim_Description, Claims_Made_Date, Company_Subclaim_Number, Entry_Into_Claims_Made_Program_Date, Claim_Reopen_Date, Claim_Status_Code, Claim_Reported_Date
- Claim_Amount: Claim_Offer_Identifier, Amount_Type_Code, Insurance_Type_Code
- Policy_Amount: Earning_Begin_Date, Earning_End_Date, Insurance_Type_Code
- duckdb_constraints: expression
- duckdb_columns: comment, column_default, character_maximum_length
- duckdb_databases: comment, cipher
- duckdb_tables: comment
- duckdb_types: comment, labels
