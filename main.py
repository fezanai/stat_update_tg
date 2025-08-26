from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

# Database configuration
#DATABASE_URL = "mysql://root:b8$uG4Eqh0o6HXJY@rm-2evzlbv4cg41r53h0mo.mysql.rds.aliyuncs.com:3306/aylab"
DATABASE_URL = "mysql+pymysql://root:b8$uG4Eqh0o6HXJY@rm-2evzlbv4cg41r53h0mo.mysql.rds.aliyuncs.com:3306/aylab"
engine = create_engine(DATABASE_URL, pool_recycle=3600)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

app = FastAPI()

@app.post("/delete_and_insert/{telegram_chat_id}")
async def delete_and_insert(telegram_chat_id: int):
    db = SessionLocal()
    try:
        # Step 1: Delete from `drive_combined`
        delete_drive_combined_query = text("""
            DELETE FROM aylab.drive_combined WHERE telegram_chat_id = :telegram_chat_id
        """)
        db.execute(delete_drive_combined_query, {"telegram_chat_id": telegram_chat_id})
        
        # Step 2: Delete from `campaignstatemanagement`
        delete_campaignstatemanagement_query = text("""
            DELETE FROM aylab.campaignstatemanagement WHERE telegram_chat_id = :telegram_chat_id
        """)
        db.execute(delete_campaignstatemanagement_query, {"telegram_chat_id": telegram_chat_id})

        # Step 3: Insert records into `drive_combined`
        insert_drive_combined_query = text("""
            INSERT INTO aylab.drive_combined (
                telegram_user, id, site_id, app_id, app_name, app_version, campaign, campaign_id,
                andriod_device_id, ios_device_id, country_code, download_time, event_time, event_value, type, createdAt,
                updatedAt, ad, ad_id, appsflyer_id, attributed_touch_type, blocked_reason, blocked_reason_value,
                event_name, is_rejected, is_retargeting, partner_event_id, platform, postback_id, retargeting_conversion_type,
                user_id, utm_id, data_source, ad_set, ad_set_id, att_status, att_0_1, blocked_sub_reason, bundle_id,
                customer_user_id, event_true_revenue, event_true_revenue_usd, idfv, install_time, is_lat, 
                is_primary_attribution, language, oaid, sub_site_id, click_id, cost_currency, cost_model, 
                cost_value, event_revenue, event_revenue_usd, event_revenue_currency, telegram_chat_id, Label
            )
            SELECT 
                NULL AS telegram_user, id, site_id, app_id, app_name, app_version, campaign, campaign_id,
                andriod_device_id, ios_device_id, country_code, download_time, event_time, event_value, type, createdAt, 
                updatedAt, ad, ad_id, appsflyer_id, attributed_touch_type, blocked_reason, blocked_reason_value, 
                event_name, is_rejected, is_retargeting, partner_event_id, platform, postback_id, retargeting_conversion_type,
                user_id, utm_id, 'Bybit' AS data_source, NULL AS ad_set, NULL AS ad_set_id, NULL AS att_status, 
                NULL AS att_0_1, NULL AS blocked_sub_reason, NULL AS bundle_id, NULL AS customer_user_id, NULL AS event_true_revenue, 
                NULL AS event_true_revenue_usd, NULL AS idfv, NULL AS install_time, NULL AS is_lat, NULL AS is_primary_attribution, 
                NULL AS language, NULL AS oaid, NULL AS sub_site_id, NULL AS click_id, NULL AS cost_currency, NULL AS cost_model, 
                NULL AS cost_value, NULL AS event_revenue, NULL AS event_revenue_usd, NULL AS event_revenue_currency, 
                telegram_chat_id, 
                CASE
                    WHEN type = 'install' THEN 1
                    WHEN event_name = 'signup' THEN 2
                    WHEN event_name = 'ftd' THEN 4
                    WHEN event_name = 'eftd' THEN 4
                    ELSE 0
                END AS Label
            FROM aylab.appFlyerPostbackInfo
            UNION ALL
            SELECT 
                NULL AS telegram_user, id, site_id, app_id, app_name, app_version, campaign, campaign_id, 
                andriod_device_id, ios_device_id, country_code, download_time, event_time, event_value, type, createdAt, 
                updatedAt, ad, ad_id, appsflyer_id, attributed_touch_type, blocked_reason, blocked_reason_value, 
                event_name, is_rejected, is_retargeting, partner_event_id, platform, postback_id, retargeting_conversion_type,
                user_id, utm_id, 'Crypto.com' AS data_source, ad_set, ad_set_id, att_status, att_0_1, blocked_sub_reason, 
                bundle_id, customer_user_id, event_true_revenue, event_true_revenue_usd, idfv, install_time, is_lat, 
                is_primary_attribution, language, oaid, sub_site_id, click_id, cost_currency, cost_model, cost_value,
                event_revenue, event_revenue_usd, event_revenue_currency, telegram_chat_id,
                CASE
                    WHEN type = 'install' THEN 1
                    WHEN event_name = 'growth:defi_wallet_created' THEN 2
                    WHEN event_name = 'growth:defi_wallet_first_deposit' THEN 3
                    WHEN event_name = 'growth:defi_wallet_first_txn_broadcasted' THEN 4
                    ELSE 0
                END AS Label
            FROM aylab.AppsFlyerPostbackPartnerInfo
            UNION ALL
            SELECT 
                NULL AS telegram_user, id, NULL AS site_id, app_id, NULL AS app_name, NULL AS app_version, campaign_name AS campaign, 
                binance.campaign_id AS campaign_id, NULL AS andriod_device_id, NULL AS ios_device_id, ref_customer_country AS country_code, 
                utm.createdAt AS download_time, event_date AS event_time, action_tracker_name AS event_value, 
                action_tracker_name AS type, binance.createdAt AS createdAt, binance.updatedAt AS updatedAt, NULL AS ad, utm.ad_id,
                binance.id AS appsflyer_id, NULL AS attributed_touch_type, NULL AS blocked_reason, NULL AS blocked_reason_value, 
                event_name AS event_name, NULL AS is_rejected, NULL AS is_retargeting, media_partner_id AS partner_event_id, 
                NULL AS platform, NULL AS postback_id, NULL AS retargeting_conversion_type, utm.browser_device_id AS user_id, 
                utm.event_id AS utm_id, 'Binance' AS data_source, NULL AS ad_set, NULL AS ad_set_id, NULL AS att_status, NULL AS att_0_1, 
                NULL AS blocked_sub_reason, NULL AS bundle_id, NULL AS customer_user_id, NULL AS event_true_revenue, 
                NULL AS event_true_revenue_usd, NULL AS idfv, NULL AS install_time, NULL AS is_lat, NULL AS is_primary_attribution, 
                NULL AS language, NULL AS oaid, NULL AS sub_site_id, click_id, NULL AS cost_currency, NULL AS cost_model, 
                NULL AS cost_value, NULL AS event_revenue, NULL AS event_revenue_usd, NULL AS event_revenue_currency, 
                NULL AS telegram_chat_id,
                CASE
                    WHEN event_name = 'Account Creation' THEN 1
                    WHEN event_name = 'Verified Registration' THEN 2
                    WHEN event_name = 'First Deposit' THEN 3
                    WHEN event_name = 'First Trade' THEN 4
                    ELSE 0
                END AS Label
            FROM aylab.impactpostbackpartnerinfo binance
            INNER JOIN aylab.utmadsevents utm ON (
                utm.createdAt BETWEEN DATE_SUB(binance.createdAt, INTERVAL 1 SECOND) 
                AND DATE_ADD(binance.createdAt, INTERVAL 1 SECOND)
            )
            WHERE telegram_chat_id = :telegram_chat_id
        """)
        
        db.execute(insert_drive_combined_query, {"telegram_chat_id": telegram_chat_id})


        # Step 4: Insert records into `campaignstatemanagement`
        insert_campaignstatemanagement_query = text("""
            INSERT INTO aylab.campaignstatemanagement
            (
                    utm_id,
                    telegram_chat_id,
                    andriod_device_id,
                    user_id,
                    start,
                    install,
                    sign_up,
                    deposit,
                    first_trade)

                    SELECT
                    utm_id,
                    telegram_chat_id,
                        andriod_device_id,
                        user_id,
                        1 as `start`,
                            CASE
                            WHEN MAX(label) >= 1 THEN 1
                        else null
                        END AS `install`, 
                                CASE
                            WHEN MAX(label) >= 2 THEN 1 
                        else null
                        END AS `sign_up`, 
                        CASE
                            WHEN MAX(label) >= 3 THEN 3 
                        else null
                        END AS `deposit`, 
                                CASE
                            WHEN MAX(label) >= 4 THEN 4 
                        else null
                        END AS `first_trade` 
                        




                    FROM
                        aylab.drive_combined


                    GROUP BY
                    utm_id,
                    telegram_chat_id,
                        andriod_device_id,
                        user_id
                    having telegram_chat_id= :telegram_chat_id
        """)
        
        db.execute(insert_campaignstatemanagement_query, {"telegram_chat_id": telegram_chat_id})
        
        db.commit()
        
        return {"message": "Records deleted and inserted successfully for telegram_chat_id: {}".format(telegram_chat_id)}
    
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")
    finally:
        db.close()
