from django.shortcuts import render
from django.db import connection
from django.http import HttpResponse

def form_view(request, context=None):
    return render(request, 'formapp/form.html', context or {})

def search_form(request):
    return render(request, 'formapp/search.html')

def fetch_data(request):
    if request.method == 'POST':
        application_no = request.POST.get('application_no')

        with connection.cursor() as cursor:
            cursor.execute("""
                    SELECT DISTINCT
                    a."Application Number",
                    a."Loan Account No",
                    TO_CHAR(a."First Disbursal Date", 'DD-MM-YYYY') AS "First Disbursal Date",
                    ROUND(a."Sanction Loan Amount", 2),
                    a."Product Type",
                    a."Customer Name",
                    TO_CHAR(c."Date Of Birth", 'DD-MM-YYYY') AS "DOB",
                    c."Gender",
                    CASE
                        WHEN c."Resident Type" = 'Non-Resident' THEN 'NRI'
                        WHEN c."Resident Type" = 'Person of Indian Origin' THEN 'Overseas'
                        WHEN c."Resident Type" = 'Resident Indian' THEN 'Indian'
                        ELSE 'Other'
                    END AS "nationality",
                    c."Occupation",
                    CASE 
                        WHEN c."Identification Type" = 'PAN' THEN c."Identification Number"
                        ELSE NULL
                    END AS "Identification Number",
                    d."Full Address",
                    d."landmark",
                    d."city",
                    d."state",
                    d."pincode",
                    com."Mobile No"

                    FROM "sf_neo_cas_lms"."Application Information" a
                    LEFT JOIN "sf_neo_cas_lms"."Customer" c 
                    ON a."Customer Number" = c."Customer Number" AND c."Identification Type" = 'PAN'
                    left join "sf_neo_cas_lms"."Communication Details" com
                    on a."Customer Number" = com."Customer Number" and "Primary Mobile" ='Yes'
                    left join (
                        SELECT *
                        FROM (
                            SELECT 
                                *,
                                RANK() OVER (PARTITION BY "Customer Number" ORDER BY addresstype DESC) AS rnk
                            FROM sf_neo_cas_lms."Address Details"
                        )
                        WHERE rnk = 1
                    ) as d on a."Customer Number" = d."Customer Number"
                    WHERE 1=1
                    and ("Scheme Code" NOT IN ('CONNECTOR') 
                        OR "scheme" NOT IN ('Connector Onboarding') 
                        OR "Product Code" NOT IN ('CONNECTOR'))
                    and a."Application Number" = %s
            """, [application_no])
            row = cursor.fetchone()

        if row:
            context = {
                        "application_no": row[0],
                        "businessloan": "",
                        "msmeloan": "",
                        "smeloan": "",
                        "account_no": row[1] if row[1] else '',
                        "first_disbursement_date": row[2] if row[2] else '',
                        "loan_amount": row[3] if row[3] else '',
                        "product_name": row[4],
                        "applicant_type_borrower": "True",
                        "applicant_type_coborrower": "",
                        "applicant_type_keyperson": "",
                        "applicant_type_guarantor": "",
                        "applicant_type_trustee": "",
                        "share_above50": "",
                        "share_below50": "",
                        "share_nil": "",
                        "applicant_name": row[5],
                        "dob": row[6],
                        "gender_male": "True" if row[7] == 'Male' else "",
                        "gender_female": "True" if row[7] == 'Female' else "",
                        "gender_transgender": "True" if row[7] == 'Transgender' else "",
                        "abha_no": "",
                        "nationality_indian": "True" if row[8] == 'Indian' else "",
                        "nationality_nri": "True" if row[8] == 'NRI' else "",
                        "nationality_overseas": "True" if row[8] == 'Overseas' else "",
                        "nationality_others": "True" if row[8] == 'Others' else "",
                        "occupation_salaried": "True" if row[9] == 'Salaried' else "",
                        "occupation_self": "True" if row[9] == 'Self Employed Professional' else "",
                        "occupation_self_home": "True" if row[9] == 'Self Employed Non Professional' else "",
                        "occupation_agri": "True" if row[9] == 'Agriculture' else "",
                        "occupation_retired": "True" if row[9] == 'Retired' else "",
                        "occupation_student": "True" if row[9] == 'Student' else "",
                        "occupation_houswife": "True" if row[9] == 'Housewife' else "",
                        "occupation_others": "True" if row[9] in ('Others', None) else "",
                        "education_illiterate": "",
                        "education_primary": "",
                        "education_secondary": "True",
                        "education_graduate": "",
                        "education_diploma": "",
                        "pan": row[10] if row[10] else '',
                        "annual_income": "",
                        "mphfinanced_yes": "",
                        "mphfinanced_no": "True",
                        "premium_amount": "",
                        "cheque_no": "",
                        "payee_bank": "",
                        "period": "",
                        "roi": "",
                        "moratoriumperiod_yes": "",
                        "moratoriumperiod_no": "",
                        "interestpayment_yes": "",
                        "interestpayment_no": "",
                        "covertype_level": "",
                        "covertype_reducing": "",
                        "covertype_hybrid": "",
                        "benefit_assured": "",
                        "atpd_assured_yes": "",
                        "cia_yes": "",
                        "cia_no": "",
                        "ci_option_gold": "",
                        "ci_option_silver": "",
                        "ci_period": "",
                        "benefit_formula": "",
                        "max_benefit_amount": "",
                        "promotion_yes": "",
                        "promotion_no": "",
                        "address": row[11],
                        "landmark": row[12],
                        "state": row[14],
                        "pincode": row[15],
                        "city": row[13],
                        "mobile_no": row[16],
                        "landline_no": "",
                        "email": "",
                        "proposer_name": "",
                        "proposer_dob": "",
                        "proposer_relationship": "",
                        "p_gender_male": "",
                        "p_gender_female": "",
                        "p_gender_transgender": "",
                        "nominee1_email": "",
                        "nominee1_address": "",
                        "nominee1_accno": "",
                        "nominee1_ifsc": "",
                        "nominee1_name": "",
                        "nominee1_dob": "",
                        "nominee1_gender": "",
                        "nominee1_relation": "",
                        "nominee1_share": "",
                        "nominee1_mobile": "",
                        "nominee2_email": "",
                        "nominee2_address": "",
                        "nominee2_accno": "",
                        "nominee2_ifsc": "",
                        "nominee2_name": "",
                        "nominee2_dob": "",
                        "nominee2_gender": "",
                        "nominee2_relation": "",
                        "nominee2_share": "",
                        "nominee2_mobile": "",
                        "appointee_name": "",
                        "appointee_dob": "",
                        "appointee_gender": "",
                        "appointee_relation": "",
                        "height_cm": "",
                        "weight_cm": "",
                        "otherinsurance_yes": "",
                        "otherinsurance_no": "",
                        "criminalrecord_yes": "",
                        "criminalrecord_no": "",
                        "criticalmedicalrecord_yes": "",
                        "criticalmedicalrecord_no": "",
                        "medicalconditions_yes": "",
                        "medicalconditions_no": "",
                        "applicationdeclined_yes": "",
                        "applicationdeclined_no": "",
                        "hazardousplans_yes": "",
                        "hazardousplans_no": "",
                        "chainsmoker_alcoholic_yes": "",
                        "chainsmoker_alcoholic_no": "",
                        "narcotics_yes": "",
                        "narcotics_no": "",
                        "masterpolicyholder_lender": "",
                        "declaration1_yes": "",
                        "declaration2_yes": "",
                        "declaration3_yes": ""
                        }
            return render(request, 'formapp/form.html', context)
        else:
            return render(request, 'formapp/not_found.html')

    return HttpResponse("Invalid Request", status=400)
