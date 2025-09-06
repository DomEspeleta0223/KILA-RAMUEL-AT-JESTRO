from enum import Enum
# Offices and Sections
#offices

class OfficeEnum(str, Enum):
    SGOD = "SGOD"
    CID = "CID"
    OSDS = "OSDS"
    FBD = "FBD"
    HRDD ="HRDD"
    LRPD = "LRPD"
    ESSD = "ESSD"
    MED ="MED"


class SectionEnum(str, Enum):
    SMMES = 'School Management Monitoring And Evaluation Section'
    HRDS = 'Human Resource Development Section'
    SMNS = 'Social Mobilization And Networking Section'
    EFS = 'Education Facilities Section'  
    DRRMU = 'Disaster Risk Reduction And Management Unit'  
    PR_PLANNING = 'PR Planning'  # pr = planning and research
    PR_RESEARCH = 'PR Research'
    SHS_DENTAL = 'SHS Dental'  # shs = School health section
    SHS_MEDICAL = 'SHS Medical'
    SHS_SBFP = 'SHS SBFP'
    SHS_WINS = 'SHS WINS'
    SHS_NDEP = 'SHS NDEP'
    SHS_RH = 'SHS RH'
    SHS_GPP = 'SHS GPP'



