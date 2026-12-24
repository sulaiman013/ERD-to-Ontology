-- Schema of the pilot database. Table and column names follow the upstream DDL
-- (upstream/ACME_Insurance/DDL/ACME_small.ddl). For the tables that the upstream DDL
-- mentions but never defines, they follow the header row of the upstream CSV file.
--
-- Differences from upstream:
--   datetime is TIMESTAMP, and ASC inside a key is dropped (DuckDB syntax).
--   Three columns are NOT NULL upstream but empty in the upstream CSV files. They allow NULL here:
--     Policy_Amount.Geographic_Location_Identifier
--     Policy_Coverage_Detail.Coverage_Identifier and Policy_Coverage_Detail.Coverage_Part_Code
--   Seven upstream foreign keys cannot be declared, because the table they point to was
--   never published: Claim_Offer, Claim_Payment, Claim_Reserve, Coverage, Policy_Coverage_Part.
--     The four amount subtypes point to Claim_Amount instead.
--   Claim(Claim_Identifier) pointing to itself is dropped. It is always true.

CREATE TABLE Party_Role (
    Party_Role_Code varchar(20) PRIMARY KEY,
    Party_Role_Name varchar(100),
    Party_Role_Description varchar(2000)
);
CREATE TABLE Party (
    Party_Identifier bigint PRIMARY KEY,
    Party_Name varchar(200),
    Begin_Date timestamp,
    End_Date timestamp,
    Party_Type_Code varchar(20)
);
CREATE TABLE Person (
    Person_Identifier bigint PRIMARY KEY REFERENCES Party(Party_Identifier),
    First_Name varchar(100),
    Middle_Name varchar(100),
    Last_Name varchar(100),
    Full_Legal_Name varchar(200),
    Nickname varchar(100),
    Suffix_Name varchar(20),
    Birth_Date timestamp,
    Birth_Place_Name varchar(100),
    Gender_Code varchar(5),
    Prefix_Name varchar(20)
);
CREATE TABLE Location_Address (
    Location_Address_Identifier int PRIMARY KEY,
    Line_1_Address varchar(200),
    Municipality_Name varchar(100),
    Line_2_Address varchar(200),
    Postal_Code varchar(20),
    Country_Code varchar(5),
    State_Code varchar(5),
    Begin_Date timestamp,
    End_Date timestamp
);
CREATE TABLE Physical_Location (
    Physical_Location_Identifier int PRIMARY KEY,
    Physical_Location_Name varchar(200),
    Latitude_Value double,
    Longitude_Value double,
    Altitude_Value double,
    Altitude_Mean_Sea_Level_Value double,
    Horizontal_Accuracy_Value double,
    Vertical_Accuracy_Value double,
    Travel_Direction_Description varchar(200),
    Location_Address_Identifier int REFERENCES Location_Address(Location_Address_Identifier)
);
CREATE TABLE Geographic_Location (
    Geographic_Location_Identifier int PRIMARY KEY,
    Parent_Geographic_Location_Identifier int,
    Geographic_Location_Type_Code varchar(20),
    Location_Code varchar(20),
    Location_Name varchar(100),
    Location_Number varchar(20),
    State_Code varchar(5),
    Location_Address_Identifier int REFERENCES Location_Address(Location_Address_Identifier),
    Physical_Location_Identifier int REFERENCES Physical_Location(Physical_Location_Identifier)
);
CREATE TABLE Catastrophe (
    Catastrophe_Identifier int PRIMARY KEY,
    Catastrophe_Type_Code varchar(20),
    Catastrophe_Name varchar(100),
    Industry_Catastrophe_Code varchar(20),
    Company_Catastrophe_Code varchar(20)
);
CREATE TABLE Insurable_Object (
    Insurable_Object_Identifier int PRIMARY KEY,
    Geographic_Location_Identifier int REFERENCES Geographic_Location(Geographic_Location_Identifier),
    Insurable_Object_Type_Code varchar(20)
);
CREATE TABLE Occurrence (
    Occurrence_Identifier int PRIMARY KEY,
    Catastrophic_Event_Indicator char(1),
    Geographic_Location_Identifier int REFERENCES Geographic_Location(Geographic_Location_Identifier),
    Occurrence_Begin_Date timestamp,
    Occurrence_End_Date timestamp,
    Occurrence_Begin_Time varchar(20),
    Occurrence_End_Time varchar(20),
    Occurrence_Name varchar(100)
);
CREATE TABLE Agreement (
    Agreement_Identifier int PRIMARY KEY,
    Agreement_Name varchar(100),
    Agreement_Original_Inception_Date timestamp,
    Product_Identifier int,
    Agreement_Type_Code varchar(20)
);
CREATE TABLE Policy (
    Policy_Identifier int PRIMARY KEY REFERENCES Agreement(Agreement_Identifier),
    Effective_Date timestamp,
    Expiration_Date timestamp,
    Policy_Number varchar(50),
    Status_Code varchar(20),
    Geographic_Location_Identifier int REFERENCES Geographic_Location(Geographic_Location_Identifier)
);
CREATE TABLE Policy_Coverage_Detail (
    Effective_Date timestamp NOT NULL,
    Policy_Coverage_Detail_Identifier int NOT NULL,
    Coverage_Identifier int,
    Insurable_Object_Identifier int NOT NULL REFERENCES Insurable_Object(Insurable_Object_Identifier),
    Policy_Identifier int NOT NULL REFERENCES Policy(Policy_Identifier),
    Coverage_Part_Code varchar(20),
    Coverage_Description varchar(2000),
    Expiration_Date timestamp,
    Coverage_Inclusion_Exclusion_Code char(1),
    PRIMARY KEY (Effective_Date, Policy_Coverage_Detail_Identifier)
);
CREATE TABLE Policy_Amount (
    Policy_Amount_Identifier bigint PRIMARY KEY,
    Geographic_Location_Identifier int REFERENCES Geographic_Location(Geographic_Location_Identifier),
    Policy_Identifier int REFERENCES Policy(Policy_Identifier),
    Effective_Date timestamp,
    Amount_Type_Code varchar(5),
    Earning_Begin_Date timestamp,
    Earning_End_Date timestamp,
    Policy_Coverage_Detail_Identifier int,
    Policy_Amount decimal(15,2),
    Insurable_Object_Identifier int REFERENCES Insurable_Object(Insurable_Object_Identifier),
    Insurance_Type_Code char(1),
    FOREIGN KEY (Effective_Date, Policy_Coverage_Detail_Identifier)
        REFERENCES Policy_Coverage_Detail(Effective_Date, Policy_Coverage_Detail_Identifier)
);
CREATE TABLE Premium (
    Policy_Amount_Identifier bigint PRIMARY KEY REFERENCES Policy_Amount(Policy_Amount_Identifier)
);
CREATE TABLE Agreement_Party_Role (
    Agreement_Identifier int NOT NULL REFERENCES Agreement(Agreement_Identifier),
    Party_Identifier bigint NOT NULL REFERENCES Party(Party_Identifier),
    Party_Role_Code varchar(20) NOT NULL REFERENCES Party_Role(Party_Role_Code),
    Effective_Date timestamp NOT NULL,
    Expiration_Date timestamp,
    PRIMARY KEY (Agreement_Identifier, Party_Identifier, Party_Role_Code, Effective_Date)
);
CREATE TABLE Claim (
    Claim_Identifier int PRIMARY KEY,
    Catastrophe_Identifier int REFERENCES Catastrophe(Catastrophe_Identifier),
    Claim_Description varchar(5000),
    Claims_Made_Date timestamp,
    Company_Claim_Number varchar(20),
    Company_Subclaim_Number varchar(5),
    Insurable_Object_Identifier int REFERENCES Insurable_Object(Insurable_Object_Identifier),
    Occurrence_Identifier int REFERENCES Occurrence(Occurrence_Identifier),
    Entry_Into_Claims_Made_Program_Date timestamp,
    Claim_Open_Date timestamp,
    Claim_Close_Date timestamp,
    Claim_Reopen_Date timestamp,
    Claim_Status_Code varchar(5),
    Claim_Reported_Date timestamp
);
CREATE TABLE Claim_Coverage (
    Claim_Identifier int NOT NULL REFERENCES Claim(Claim_Identifier),
    Effective_Date timestamp NOT NULL,
    Policy_Coverage_Detail_Identifier int NOT NULL,
    PRIMARY KEY (Claim_Identifier, Effective_Date, Policy_Coverage_Detail_Identifier),
    FOREIGN KEY (Effective_Date, Policy_Coverage_Detail_Identifier)
        REFERENCES Policy_Coverage_Detail(Effective_Date, Policy_Coverage_Detail_Identifier)
);
CREATE TABLE Claim_Amount (
    Claim_Amount_Identifier bigint PRIMARY KEY,
    Claim_Identifier int NOT NULL REFERENCES Claim(Claim_Identifier),
    Claim_Offer_Identifier int,
    Amount_Type_Code varchar(20),
    Event_Date timestamp,
    Claim_Amount decimal(15,2),
    Insurance_Type_Code char(1)
);
CREATE TABLE Loss_Payment (
    Claim_Amount_Identifier bigint PRIMARY KEY REFERENCES Claim_Amount(Claim_Amount_Identifier)
);
CREATE TABLE Loss_Reserve (
    Claim_Amount_Identifier bigint PRIMARY KEY REFERENCES Claim_Amount(Claim_Amount_Identifier)
);
CREATE TABLE Expense_Payment (
    Claim_Amount_Identifier bigint PRIMARY KEY REFERENCES Claim_Amount(Claim_Amount_Identifier)
);
CREATE TABLE Expense_Reserve (
    Claim_Amount_Identifier bigint PRIMARY KEY REFERENCES Claim_Amount(Claim_Amount_Identifier)
);
