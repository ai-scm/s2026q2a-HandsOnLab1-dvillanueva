SELECT * FROM "AwsDataCatalog"."bld_tseed_workshop"."danna_villanueva" limit 10;

SELECT * FROM "AwsDataCatalog"."bld_tseed_workshop"."danna_villanueva" 
    WHERE CAST("age" AS INTEGER) > 30 
    AND "languages" = 'English';

SELECT * FROM "AwsDataCatalog"."bld_tseed_workshop"."danna_villanueva" 
    WHERE "city" = 'Bogotá' 
    AND "education" = 'Bachelor';
