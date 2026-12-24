# Page-level content: search titles, descriptions, images, extra sections, new cover pages and guides.
# Wording rules: general information only. No promise that cover suits a client or satisfies a contract,
# no premium figures, and none of the restricted words listed in README.md.

IMAGES = {
    "sydney": "Sandstone and glass buildings at dusk, looking up from street level",
    "construction": "Timber house frame and scaffolding on a building site, with a ute parked in front",
    "transport": "Prime mover and trailer on an outback highway at dawn",
    "hospitality": "Restaurant dining room set for service, with linen tablecloths and brass wall lights",
    "office": "Meeting table with leather folders and a brass lamp",
    "workshop": "Metalworking lathe and racked steel in a fabrication workshop",
    "farm": "Corrugated iron shed beside a wheat paddock at first light",
    "clinic": "Medical consulting room with an examination couch and timber desk",
    "terraces": "Row of terrace houses with iron lace balconies at dusk",
    "servers": "Aisle between server cabinets in a data room",
    "classroom": "Empty classroom with timber desks and tall windows",
    "warehouse": "Distribution warehouse with cartons stacked on pallet racking",
    "boardroom": "Panelled boardroom with a long timber table",
    "hall": "Community hall with timber floorboards and stacked chairs",
    "ledger": "Navy ledger, folded paper and fountain pen on linen",
    "home": "Weatherboard house with a verandah after rain",
    "tanks": "Steel storage tanks inside a concrete bund at dusk",
    "apartments": "Brick apartment building with lit balconies at dusk",
}

# New cover entries, in the same shape as COVER_GROUPS in content.py, added to the group named by the key.
NEW_COVER = {
    "industry": [
        ("wholesale-distribution", "Wholesale and distribution",
         "Stock, products liability, marine transit, business interruption",
         "Wholesalers, importers, distributors and online sellers that hold stock.",
         "A distributor’s value sits in its stock, wherever that stock happens to be. It may be on the water, on a truck or on a rack, and each place is usually insured differently.",
         [("Stock", "Goods you own, at your premises or at a third party’s warehouse, against fire, storm, theft and other insured events."),
          ("Public and products liability", "Injury or damage caused by your operations or by the goods you sell, including goods you import."),
          ("Marine and inland transit", "Goods moving between suppliers, your premises and your customers, by sea, air, road or rail."),
          ("Business interruption", "Lost income while you cannot supply after an insured loss, including, where it is selected, a loss at a key supplier.")],
         "Stock levels often rise before a busy season. A policy can allow for a seasonal increase, but the insurer needs to know the peak figure and not only the average."),
        ("not-for-profit", "Not-for-profits and associations",
         "Association liability, public liability, volunteer accident, property",
         "Charities, clubs, incorporated associations and community organisations.",
         "A community organisation runs on volunteers and a committee. Both take on responsibility for other people, usually without pay, and both can be named in a claim.",
         [("Association liability", "Claims against the organisation, its committee and its officers arising from how it is managed."),
          ("Public liability", "Injury to members of the public, or damage to their property, at your premises, events and activities."),
          ("Volunteer personal accident", "Set benefits for volunteers who are injured while working for you. Volunteers are generally outside workers compensation."),
          ("Property and money", "Buildings, equipment and contents, and cash held on the premises or carried to the bank.")],
         "Councils and venue owners often ask for evidence of public liability cover before they hire out a space. Keep a list of your regular activities and events, because insurers rate on what you do and not on your legal structure."),
    ],
    "class": [
        ("public-liability", "Public liability",
         "Injury to others, damage to property, legal defence costs, products liability",
         "Almost any business that deals with the public, visits client sites or occupies premises.",
         "Public liability insurance responds when someone outside your business is injured, or their property is damaged, and you are said to be legally responsible.",
         [("Injury to other people", "Compensation claimed by a customer, visitor or passer-by who is injured because of your business activities."),
          ("Damage to property", "The cost of loss or damage to property that belongs to someone else."),
          ("Legal defence costs", "The cost of investigating and defending a claim, whether or not you are found liable."),
          ("Products liability", "Injury or damage caused by goods you have sold, supplied or installed. It is usually part of the same policy.")],
         "The limit of liability is commonly set by what your contracts, landlord or licence ask for. Send us those requirements and we will put them to insurers when we ask for quotations."),
        ("professional-indemnity", "Professional indemnity",
         "Breach of professional duty, defence costs, past work, contractual requirements",
         "Consultants, designers, engineers, accountants, health practitioners and anyone paid for advice or a professional service.",
         "Professional indemnity insurance responds when a client says that your advice, design or service was wrong and that it cost them money.",
         [("Breach of professional duty", "Claims alleging negligence, error or omission in the professional services described in the policy."),
          ("Defence costs", "Legal costs of answering a claim. Check whether they are paid in addition to the limit or form part of it."),
          ("Past work", "Work done before the policy began, back to the retroactive date shown in the schedule."),
          ("Optional extensions", "Depending on the policy, extensions may include defamation, loss of documents, and costs of attending an inquiry.")],
         "The policy covers only the professional services it describes. If your work has changed, or you have taken on a new kind of engagement, tell us so that the description can be updated."),
        ("management-liability", "Management liability",
         "Directors and officers, employment practices, statutory liability, crime",
         "Private companies of any size, including family companies and those with a single director.",
         "Management liability insurance brings several covers into one policy, for claims that arise from how a private company is run and not from the work it does.",
         [("Directors’ and officers’ liability", "Claims against individuals for alleged wrongful acts in managing the company."),
          ("Employment practices liability", "Allegations by employees of unfair dismissal, discrimination, bullying or harassment."),
          ("Statutory liability", "Defence costs, and certain fines and penalties where the law allows them to be insured, for unintended breaches of legislation."),
          ("Crime", "Direct financial loss from theft or fraud by an employee, and in some policies by an outside party.")],
         "Each section usually has its own limit and its own exclusions. Two policies with the same name can differ a good deal, so the comparison has to be made section by section."),
        ("business-interruption", "Business interruption",
         "Lost gross profit, continuing costs, additional costs, indemnity period",
         "Businesses that depend on their premises, plant or stock in order to trade.",
         "Property cover pays to repair the building. Business interruption insurance addresses the income you lose while that is being done.",
         [("Loss of gross profit", "The reduction in income after an insured event, less the costs you no longer have to pay."),
          ("Continuing costs", "Rent, wages and finance costs that carry on while you cannot trade."),
          ("Additional costs of working", "Extra spending that keeps you operating, such as temporary premises or hired equipment."),
          ("Optional dependencies", "Some policies can extend to damage at a supplier’s or customer’s premises, or to loss of access to your own.")],
         "The indemnity period is the longest time for which the policy will pay. Allow for approvals, rebuilding, replacement of equipment and the time it takes for customers to return."),
        ("contract-works", "Contract works",
         "Works under construction, materials, existing structures, public liability",
         "Builders, developers, principals and owner-builders with a project under way.",
         "Contract works insurance, also called construction works insurance, covers a building or project while it is being built and before it is handed over.",
         [("Works under construction", "Damage to the project itself from fire, storm, theft, vandalism and other insured events."),
          ("Materials", "Building materials on site and, where selected, in transit or stored elsewhere."),
          ("Existing structures", "The building you are adding to or altering. It is usually excluded unless it is asked for."),
          ("Public liability", "Injury to other people, or damage to neighbouring property, arising from the project. It may be a section of the same policy.")],
         "The building contract normally says who must insure the works, the principal or the contractor. Settle this before work starts, because a gap or an overlap is difficult to repair afterwards."),
        ("tools-equipment", "Tools and equipment",
         "Portable tools, mobile plant, hired-in plant, transit",
         "Tradespeople, contractors and businesses that take equipment away from their premises.",
         "Tools and equipment that leave your premises are often outside an ordinary contents policy. This cover follows them to the site and back.",
         [("Portable tools", "Hand and power tools against theft, fire and accidental damage, subject to the policy’s security conditions."),
          ("Mobile plant", "Excavators, loaders, lifts and similar machinery that you own."),
          ("Hired-in plant", "Your responsibility for plant you hire from someone else, where this is selected."),
          ("Transit", "Damage while the equipment is being carried between sites.")],
         "Theft from an unattended vehicle is the usual point of difficulty. Many policies require visible signs of forced entry, or a locked toolbox, so read that condition before relying on the cover."),
        ("commercial-motor", "Commercial motor and fleet",
         "Comprehensive cover, third-party property damage, fleet cover, downtime",
         "Businesses that own or operate utes, vans, trucks, trailers or a fleet of cars.",
         "A vehicle used for work needs to be insured for work. Commercial motor cover is written for the way the vehicle is used, what it carries and who drives it.",
         [("Comprehensive", "Damage to your own vehicle, and damage it causes to other people’s property."),
          ("Third-party property damage", "Damage your vehicle causes to other people’s property, without cover for the vehicle itself."),
          ("Fleet", "Several vehicles under one policy with one renewal date, usually with a process for adding and removing vehicles."),
          ("Optional benefits", "Hire of a replacement vehicle, signwriting, and finance shortfall, depending on the policy.")],
         "Compulsory third-party cover for injury to people is a separate statutory scheme linked to registration. It does not cover damage to vehicles or other property."),
        ("strata", "Strata and body corporate",
         "Building and common property, legal liability, office bearers, voluntary workers",
         "Owners corporations, bodies corporate, community associations and the managers who act for them.",
         "In a strata scheme the owners insure the building together. One policy covers the structure and common property, and individual owners insure what is their own.",
         [("Building and common property", "The structure, shared areas and common contents against fire, storm and other insured events."),
          ("Legal liability", "Injury to visitors, or damage to their property, on common property."),
          ("Office bearers’ liability", "Claims against committee members for alleged wrongful acts in that role."),
          ("Voluntary workers", "Set benefits for people injured while doing unpaid work for the scheme.")],
         "Strata legislation in each state and territory sets what a scheme must insure, and the requirements differ. A current replacement valuation is usually the starting point. Contents, and in many schemes internal fittings, remain the responsibility of the individual owner."),
    ],
    "personal": [
        ("landlord", "Landlord insurance",
         "Building, landlord’s contents, loss of rent, tenant damage, liability",
         "Owners of residential investment property.",
         "An ordinary home policy is written for people who live in the home. Landlord insurance is written for a property that someone else lives in.",
         [("Building", "The structure and fixtures. For a strata lot, the building is normally insured by the owners corporation."),
          ("Landlord’s contents", "Carpets, blinds, appliances and other items you provide for the tenant."),
          ("Loss of rent", "Rent lost while the property cannot be lived in after an insured event. Rent default by a tenant is often a separate option."),
          ("Legal liability", "Injury to a tenant or visitor for which you are legally responsible as the owner.")],
         "Policies differ most in how they treat damage by a tenant. Deliberate, malicious and accidental damage are often dealt with separately, and ordinary wear is not covered."),
        ("home-contents", "Home and contents",
         "Building, contents, valuables, legal liability",
         "Home owners and people who rent.",
         "Home insurance covers the building, contents insurance covers what you keep in it, and the two can be held together or separately.",
         [("Building", "The house and its fixtures against fire, storm, escape of liquid, theft and other insured events."),
          ("Contents", "Furniture, clothing, appliances and personal belongings inside the home."),
          ("Valuables", "Jewellery, art and collections, which often have to be listed individually above a set value."),
          ("Legal liability", "Injury to other people, or damage to their property, for which you are legally responsible.")],
         "Sums insured should reflect the cost of rebuilding and replacing at today’s prices, and not the market value of the property. Check how the policy treats flood, storm surge and rainwater run-off, because they are defined separately."),
    ],
}

# slug: search title, meta description, image, what insurers ask, what is commonly left out, questions, related pages
EXTRA = {
    "trades-construction": dict(
        h1="Trades and construction insurance",
        title="Trades and Construction Insurance | Biltmore",
        desc="Insurance for builders, electricians, plumbers and contractors: public liability, contract works, tools and equipment. Arranged by a Sydney broker.",
        img="construction",
        ask=["The trades you carry out, and the share of work in each", "Annual turnover and the number of people on site", "Your use of subcontractors, and whether they hold their own cover", "Work at height, hot work, excavation or demolition", "The largest single contract you expect in the year"],
        out=["The cost of redoing your own faulty workmanship", "Work above a height, or below a depth, stated in the policy", "Asbestos, unless it is specifically included", "Contractual promises that go further than the general law"],
        faq=[("Do subcontractors need their own insurance?", "Often, yes. A head contractor’s policy may not cover a subcontractor’s own liability, and many head contracts require subcontractors to show their own certificate of currency."),
             ("Is workers compensation included?", "No. Workers compensation is a statutory scheme in each state and territory and is arranged separately from general insurance.")],
        rel=["public-liability", "contract-works", "tools-equipment", "commercial-motor"]),
    "transport-logistics": dict(
        h1="Transport and logistics insurance",
        title="Transport and Logistics Insurance | Biltmore",
        desc="Insurance for carriers, couriers, removalists and warehouse operators: commercial motor, goods in transit, goods in storage and public liability.",
        img="transport",
        ask=["The vehicles and trailers you operate, and their values", "The goods you carry, and the highest value on one load", "The distances and regions you travel", "Driver ages, licences and driving history", "Your conditions of carriage and main customer contracts"],
        out=["Goods that were poorly packed before you received them", "Delay, and loss of market", "Theft from an unattended vehicle that was not secured", "Dangerous goods, unless they are declared and accepted"],
        faq=[("Is a customer’s freight covered by my truck insurance?", "Usually not. Commercial motor cover is for the vehicle and the damage it causes. The goods on board are insured under a carrier’s or goods in transit policy."),
             ("What is the difference between carrier’s liability and marine transit cover?", "Carrier’s liability responds to your legal responsibility for goods you carry for others. Marine transit cover insures the goods themselves and is usually held by whoever owns them.")],
        rel=["commercial-motor", "public-liability", "wholesale-distribution", "environmental-liability"]),
    "hospitality-retail": dict(
        h1="Hospitality and retail insurance",
        title="Hospitality and Retail Insurance | Biltmore",
        desc="Insurance for restaurants, cafés, bars, hotels and shops: property and stock, public liability, business interruption and liquor liability cover.",
        img="hospitality",
        ask=["The construction and age of the building", "Cooking methods, including deep frying, and how ducts are cleaned", "Trading hours, entertainment and the share of turnover from alcohol", "Fire protection, alarms and other security", "The value of fit-out, equipment and stock at its peak"],
        out=["Wear, gradual deterioration and lack of maintenance", "Flood, unless it is selected", "Theft with no sign of forced entry", "Closure because of infectious disease, which most policies now exclude or limit"],
        faq=[("Who insures the fit-out, the tenant or the landlord?", "The lease decides. Many leases make the tenant responsible for the fit-out and for glass, while the landlord insures the building. Check the insurance clause before you settle the sum insured."),
             ("Does public liability cover food poisoning?", "Illness caused by food you sell is normally a products liability matter. It is usually included with public liability, but confirm that the policy schedule shows products liability.")],
        rel=["business-interruption", "commercial-property", "public-liability", "product-liability"]),
    "professional-services": dict(
        h1="Insurance for professional services firms",
        title="Professional Services Insurance | Biltmore",
        desc="Insurance for consultants, accountants, engineers, architects and other firms: professional indemnity, cyber, management liability and office cover.",
        img="office",
        ask=["The services you provide, and the fees earned from each", "Your largest contracts and the limits they require", "Qualifications and experience of the principals", "Past claims, complaints and circumstances you know about", "Work done outside Australia or for overseas clients"],
        out=["Claims or circumstances you knew about before the policy began", "Fee disputes and refunds of fees", "Guarantees of a result, or liability accepted only by contract", "Services not described in the policy schedule"],
        faq=[("Do I still need cover after I stop practising?", "Possibly. Because these policies respond to claims made while they are in force, a claim about past work can arrive after the last policy has ended. Run-off cover is designed for that period, and some professional bodies require it."),
             ("Is public liability included with professional indemnity?", "They are different covers. Professional indemnity is mainly for financial loss arising from advice or services, and public liability is for injury and property damage. Some insurers offer both together.")],
        rel=["professional-indemnity", "cyber-liability", "management-liability", "technology-it"]),
    "manufacturing-industrial": dict(
        h1="Manufacturing and industrial insurance",
        title="Manufacturing Insurance Brokers | Biltmore",
        desc="Insurance for manufacturers, fabricators and processors: machinery breakdown, stock, products liability and business interruption cover, explained.",
        img="workshop",
        ask=["What you make, and where it is sold, including exports", "A list of plant with age and replacement cost", "The construction of the building, including any insulated panel", "Fire protection, housekeeping and hot work controls", "Quality control, batch records and recall procedures"],
        out=["Wear, corrosion and gradual deterioration of plant", "The cost of repairing or replacing the faulty product itself", "Product recall, unless it is added", "Exports to North America, unless they are declared and accepted"],
        faq=[("How should plant be valued?", "Most policies settle on replacement cost, so the figure should be the cost of buying and installing equivalent plant today. The written-down value in your accounts is usually much lower."),
             ("Does property insurance cover a machine that breaks down?", "Not usually. Fire or storm damage to a machine is a property matter, while internal mechanical or electrical failure is insured under a machinery breakdown section or policy.")],
        rel=["product-liability", "business-interruption", "commercial-property", "environmental-liability"]),
    "agriculture-farming": dict(
        h1="Farm and agriculture insurance",
        title="Farm and Agriculture Insurance | Biltmore",
        desc="Farm insurance for graziers, growers and rural contractors: property, machinery, livestock, crops and farm liability, arranged in sections.",
        img="farm",
        ask=["The size and location of each property", "Enterprises on the farm, and any contracting work for others", "Buildings, fencing and machinery with replacement values", "Water, firebreaks and fire-fighting equipment", "Farm stays, events or other visitors"],
        out=["Drought, and gradual loss of condition or yield", "Disease in stock or crops, unless it is specifically insured", "Vehicles used on public roads without suitable cover", "Fencing or hay above the limits in the schedule"],
        faq=[("Is the homestead insured with the farm?", "It can be. Farm policies commonly have a domestic section for the house and its contents, alongside sections for farm buildings, machinery and liability."),
             ("Does farm liability cover contracting on other properties?", "Only if the insurer knows about it. Contract harvesting, spraying and earthmoving are often treated as separate activities, so tell us about any work you do away from your own land.")],
        rel=["commercial-motor", "public-liability", "business-interruption", "environmental-liability"]),
    "healthcare-medical": dict(
        h1="Healthcare and medical practice insurance",
        title="Healthcare and Medical Insurance | Biltmore",
        desc="Insurance for medical and allied health practices: professional indemnity, regulatory defence costs, cyber cover for patient records, public liability.",
        img="clinic",
        ask=["Each practitioner’s registration and scope of practice", "Procedures performed, including any cosmetic work", "Who employs whom, and who holds their own cover", "How patient records are stored and backed up", "Past complaints, notifications and claims"],
        out=["Treatment outside your registration or the declared scope", "Claims or incidents known before the policy began", "Intentional or criminal conduct", "Practitioners who are not named or described in the policy"],
        faq=[("If each practitioner has cover, does the practice need its own?", "The practice can be sued as well as the practitioner, for example over its systems, staff or premises. A practitioner’s own policy may not extend to the company that runs the clinic."),
             ("Who sets the minimum level of indemnity cover?", "Each National Board publishes a registration standard for professional indemnity insurance arrangements. Your Board’s current standard is the document to rely on.")],
        rel=["professional-indemnity", "cyber-liability", "public-liability", "management-liability"]),
    "real-estate-property": dict(
        h1="Real estate agency and property insurance",
        title="Real Estate Agency Insurance | Biltmore",
        desc="Insurance for real estate agents, property managers and strata managers: professional indemnity, theft of trust money, public liability and cyber.",
        img="terraces",
        ask=["The split between sales, leasing, and strata or commercial management", "The number of properties under management", "How trust money is authorised and reconciled", "Your process for verifying changes to bank details", "Past claims and complaints"],
        out=["Claims or circumstances known before the policy began", "Property development or finance activity that was not declared", "Loss from payment fraud, unless it is specifically covered", "Fines that the law does not allow to be insured"],
        faq=[("Must a real estate agent hold professional indemnity insurance?", "In several states and territories it is a condition of the licence, and the regulations set what the policy must contain. The licensing body in your state is the place to confirm the current rule."),
             ("Is payment redirection fraud covered?", "It depends on the policy. Losses caused by a false email or altered bank details may fall under a crime or cyber section, often with a lower limit, and they may not be covered at all.")],
        rel=["professional-indemnity", "cyber-liability", "landlord", "strata"]),
    "technology-it": dict(
        h1="Technology and IT insurance",
        title="Technology and IT Insurance | Biltmore",
        desc="Insurance for software developers, IT providers and consultants: technology errors and omissions, cyber liability, IP and public liability cover.",
        img="servers",
        ask=["What you build or support, and for which industries", "Whether a failure could stop a client from trading or cause injury", "Contract terms, including liability caps", "Your development, testing and change controls", "Revenue from outside Australia, especially North America"],
        out=["The cost of finishing or correcting the work itself", "Service credits and penalties agreed by contract", "Patent infringement, unless it is included", "Outages at a utility or internet provider"],
        faq=[("Is cyber cover the same as technology errors and omissions cover?", "No. Cyber cover is centred on an incident affecting systems and data. Errors and omissions cover is centred on your product or service failing a client. Some insurers combine them in one policy."),
             ("My contract asks for cover for several years after the work ends. Is that usual?", "It is common, because claims about professional work can appear later. It usually means renewing professional indemnity cover each year for the period stated.")],
        rel=["cyber-liability", "professional-indemnity", "management-liability", "professional-services"]),
    "education-training": dict(
        h1="Education and training insurance",
        title="Education and Training Insurance | Biltmore",
        desc="Insurance for schools, training organisations, tutors and early-learning providers: professional indemnity, public liability and management liability.",
        img="classroom",
        ask=["Student numbers and age groups", "Excursions, camps, sport and practical training", "Child-safety policies and staff screening", "The courses you deliver, and any accreditation", "Arrangements with host employers or partner organisations"],
        out=["Abuse claims, unless cover is specifically arranged", "Higher-risk activities that were not declared", "Refunds of course fees", "Injury to employees, which belongs with workers compensation"],
        faq=[("Are students covered if they injure themselves?", "Public liability responds where the organisation is legally responsible. A separate student personal accident policy pays set benefits for an injury without the need to show fault."),
             ("Do training organisations need cover for work placements?", "The placement agreement usually says who insures what. Send us the agreement so that its requirements can be put to insurers.")],
        rel=["professional-indemnity", "public-liability", "management-liability", "not-for-profit"]),
    "wholesale-distribution": dict(
        h1="Wholesale and distribution insurance",
        title="Wholesale and Distribution Insurance | Biltmore",
        desc="Insurance for wholesalers, importers and distributors: stock, products liability, marine transit and business interruption, explained by a broker.",
        img="warehouse",
        ask=["The goods you hold, and where they come from", "Average and peak stock values at each location", "Racking, storage height and fire protection", "Who carries the risk under your purchase and sale terms", "Your main suppliers and customers"],
        out=["Stock shortages found only at a stocktake", "Goods with a defect that was there from the start", "Stock at a location not shown in the schedule", "Product recall, unless it is added"],
        faq=[("Is stock at a third-party warehouse covered by the warehouse operator?", "Do not assume so. The operator’s liability is often limited by its storage terms, and it may respond only where the operator is at fault. Many owners insure their stock at every location."),
             ("When does an importer become responsible for goods at sea?", "The sale terms decide. The Incoterm in your purchase contract states where risk passes from the seller to you, and that tells you when your own transit cover needs to begin.")],
        rel=["product-liability", "transport-logistics", "business-interruption", "commercial-property"]),
    "not-for-profit": dict(
        h1="Insurance for not-for-profits and associations",
        title="Not-for-Profit Insurance | Biltmore",
        desc="Insurance for charities, clubs and incorporated associations: association liability, public liability, volunteer accident and property cover.",
        img="hall",
        ask=["Your activities and events across the year", "The number of volunteers, and what they do", "Work with children or vulnerable people", "Annual income and how money is handled", "Property you own, lease or borrow"],
        out=["Abuse claims, unless cover is specifically arranged", "Activities or events that were not declared", "Volunteers’ own vehicles", "Medical costs that the law does not allow a general insurer to pay"],
        faq=[("Can committee members be personally liable?", "In some circumstances, yes. Incorporation gives a measure of protection, but it does not remove every personal duty. Association liability cover is written with committee members in mind."),
             ("Does public liability cover injured volunteers?", "It may respond if the organisation is legally responsible. Volunteer personal accident cover is separate, and pays set benefits whether or not anyone was at fault.")],
        rel=["public-liability", "management-liability", "directors-officers", "education-training"]),
    "commercial-property": dict(
        h1="Commercial property insurance",
        title="Commercial Property Insurance Broker | Biltmore",
        desc="Commercial property insurance for owners and occupiers: buildings, contents, stock, loss of rent and natural perils, and how sums insured are set.",
        img="sydney",
        ask=["Construction, age and occupancy of the building", "Replacement value, and when it was last assessed", "Fire protection, security and electrical condition", "The location’s exposure to flood, bushfire and storm", "Leases, mortgagees and other interested parties"],
        out=["Wear, rust, rot and gradual deterioration", "Flood, unless it is selected", "Property left vacant beyond the period the policy allows", "Faulty design or workmanship"],
        faq=[("Should I insure for market value or replacement value?", "Policies written on a replacement basis need the full cost of rebuilding, including demolition, debris removal and professional fees. Market value includes land and can be very different."),
             ("Does the landlord’s policy cover a tenant’s contents?", "Generally not. A landlord insures the building and the landlord’s own fixtures. A tenant insures stock, equipment and any fit-out for which the lease makes the tenant responsible.")],
        rel=["business-interruption", "landlord", "strata", "public-liability"]),
    "public-liability": dict(
        h1="Public liability insurance",
        title="Public Liability Insurance Brokers Sydney | Biltmore",
        desc="What public liability insurance covers, what it commonly leaves out and what insurers ask. Arranged for Australian businesses by a Sydney broker.",
        img="construction",
        ask=["What your business does, and where", "Annual turnover and staff numbers", "Use of contractors, labour hire or volunteers", "The limits your contracts, landlord or licence require", "Past claims and incidents"],
        out=["Injury to your own employees", "The cost of redoing your own work", "Damage to property in your care, beyond a stated limit", "Financial loss with no injury or property damage"],
        faq=[("Is public liability insurance compulsory?", "There is no single law that requires every business to hold it. Certain licences and occupations do require it, and landlords, principals and event organisers often make it a condition of doing business."),
             ("What limit do businesses usually hold?", "Limits of $5 million, $10 million and $20 million are commonly offered. The figure for your business depends on your contracts and the nature of your activities.")],
        rel=["product-liability", "professional-indemnity", "trades-construction", "hospitality-retail"]),
    "professional-indemnity": dict(
        h1="Professional indemnity insurance",
        title="Professional Indemnity Insurance Broker | Biltmore",
        desc="How professional indemnity insurance works: claims-made cover, retroactive dates, defence costs and run-off. Arranged by a Sydney insurance broker.",
        img="office",
        ask=["A clear description of your professional services", "Fee income for the past, current and coming year", "Your largest engagements and their value", "Any claim, complaint or circumstance you know about", "Existing cover, including the retroactive date"],
        out=["Matters known before the policy began", "Work done before the retroactive date", "Injury and property damage unrelated to your professional services", "Dishonest or fraudulent acts by the person who committed them"],
        faq=[("What is a retroactive date?", "It is the date in the schedule before which your past work is not covered. When you change insurers, check that the date is carried across, because a later one can leave earlier work uninsured."),
             ("Should I report a problem if nobody has made a claim?", "Tell us promptly. Under the Insurance Contracts Act, written notice given to the insurer during the policy period about facts that might lead to a claim can protect your position if the claim arrives later.")],
        rel=["professional-services", "technology-it", "healthcare-medical", "public-liability"]),
    "management-liability": dict(
        h1="Management liability insurance",
        title="Management Liability Insurance | Biltmore",
        desc="Management liability insurance for private companies: directors and officers, employment practices, statutory liability and crime, section by section.",
        img="boardroom",
        ask=["Ownership structure and subsidiaries", "Recent financial statements and solvency", "Staff numbers, turnover and recent terminations", "Workplace safety and human resources procedures", "Controls over payments and bank details"],
        out=["Claims or investigations known before the policy began", "Wages, leave and entitlements that are simply owed", "Insolvency, where the policy carries that exclusion", "Professional services, which belong with professional indemnity"],
        faq=[("Does a company with one director need to think about this?", "Regulators, employees and creditors can pursue a sole director just as they can a larger board. Whether to insure against that is a decision for you, and we can show you what the policies cover."),
             ("How is this different from directors’ and officers’ insurance?", "Directors’ and officers’ cover protects individuals. Management liability normally includes it and adds sections for the company itself, for employment claims, for statutory breaches and for crime.")],
        rel=["directors-officers", "professional-services", "cyber-liability", "not-for-profit"]),
    "business-interruption": dict(
        h1="Business interruption insurance",
        title="Business Interruption Insurance | Biltmore",
        desc="How business interruption insurance works: gross profit, additional costs, indemnity periods and what triggers cover after a fire, storm or other loss.",
        img="hospitality",
        ask=["Turnover, and the costs that vary with it", "Seasonal peaks", "How long it would take to rebuild and re-equip", "Reliance on one site, supplier or customer", "Your continuity plan and alternative premises"],
        out=["Closure without physical damage, unless an extension applies", "Infectious disease, which most policies now exclude or limit", "Losses beyond the indemnity period", "Damage that the property policy itself does not cover"],
        faq=[("What triggers a business interruption claim?", "Usually physical damage of a kind insured under your property policy, which then interrupts the business. Some extensions respond to events elsewhere, such as damage nearby that prevents access."),
             ("Is gross profit the same figure as in my accounts?", "Often not. Policies define gross profit in their own way, by deducting only the costs that fall when sales fall. Ask your accountant to work from the policy definition.")],
        rel=["commercial-property", "hospitality-retail", "manufacturing-industrial", "cyber-liability"]),
    "contract-works": dict(
        h1="Contract works insurance",
        title="Contract Works Insurance Brokers | Biltmore",
        desc="Contract works insurance for builders, developers and owner-builders: what it covers during construction, existing structures and who should insure.",
        img="construction",
        ask=["The contract value, including materials supplied by others", "Start and completion dates, with an allowance for delay", "Location, ground conditions and neighbouring buildings", "Method of construction, and any excavation or piling", "The builder’s licence and experience"],
        out=["The cost of correcting defective design or workmanship", "Existing structures, unless they are included", "Penalties for late completion", "Works after handover, apart from any defects liability cover"],
        faq=[("Does it suit a single project or a year of work?", "Both forms exist. A single-project policy covers one named job. An annual policy covers all contracts that start in the year, up to a stated value for each."),
             ("Is this the same as home building compensation cover?", "No. Home building compensation, known by other names outside New South Wales, protects home owners in defined circumstances such as a builder’s insolvency. It is a statutory product and is arranged separately.")],
        rel=["trades-construction", "tools-equipment", "public-liability", "commercial-property"]),
    "tools-equipment": dict(
        h1="Tools and equipment insurance",
        title="Tool and Equipment Insurance for Trades | Biltmore",
        desc="Tool and equipment insurance for tradespeople and contractors: portable tools, mobile plant, hired-in plant and the security conditions to check.",
        img="workshop",
        ask=["A list of tools and plant with replacement values", "Where items are kept overnight", "Locks, alarms and tracking devices", "Whether plant is hired in or hired out", "Past theft and damage claims"],
        out=["Theft without signs of forced entry", "Wear, breakdown and electrical failure", "Unexplained loss, or items that are simply missing", "Items above a set value that were not listed"],
        faq=[("Do I need to list every tool?", "Usually only items above a value stated in the policy. Smaller tools are normally insured as a group. Keep receipts, photographs and serial numbers for all of them."),
             ("Are hired tools covered?", "Not automatically. The hire agreement usually makes you responsible for loss or damage, so ask for hired-in plant to be included if you rely on it.")],
        rel=["trades-construction", "commercial-motor", "contract-works", "public-liability"]),
    "commercial-motor": dict(
        h1="Commercial motor and fleet insurance",
        title="Commercial Motor and Fleet Insurance | Biltmore",
        desc="Commercial motor and fleet insurance for utes, vans, trucks and trailers: levels of cover, what insurers ask and what is commonly excluded.",
        img="transport",
        ask=["Registration, value and use of each vehicle", "Drivers’ ages, licence classes and history", "Where vehicles are kept overnight", "The radius of operation, and the goods carried", "Claims over recent years"],
        out=["Drivers who are unlicensed or affected by alcohol or drugs", "Unroadworthy or overloaded vehicles, where that contributed to the loss", "Tools and goods carried in the vehicle", "Mechanical breakdown and tyre damage"],
        faq=[("Can I use a private car policy for work?", "It depends on the use declared to the insurer. Carrying tools, visiting sites or making deliveries may be treated as business use, so tell the insurer how the vehicle is really used."),
             ("How many vehicles make a fleet?", "Insurers set their own threshold. A fleet policy usually brings a common renewal date and a simpler way to add and remove vehicles.")],
        rel=["transport-logistics", "tools-equipment", "trades-construction", "agriculture-farming"]),
    "strata": dict(
        h1="Strata and body corporate insurance",
        title="Strata Insurance Brokers | Biltmore",
        desc="Strata insurance for owners corporations and bodies corporate: building and common property, legal liability, office bearers and voluntary workers.",
        img="apartments",
        ask=["The latest replacement valuation", "Age, construction, cladding and number of lots", "Known defects, and the maintenance plan", "Commercial tenants and short-stay letting", "Claims over the past five years"],
        out=["Lot owners’ contents and improvements", "Building defects and lack of maintenance", "Wear, mould and gradual water damage", "Flood, unless it is selected"],
        faq=[("What does an individual owner still need to insure?", "Contents, and in many schemes some internal fittings. An owner who leases out the lot may also wish to look at landlord cover for rent and the landlord’s own contents."),
             ("Who pays the excess on a strata claim?", "The policy sets the amount. Whether the owners corporation or a lot owner bears it depends on the by-laws, the legislation in your state and what caused the loss.")],
        rel=["landlord", "commercial-property", "real-estate-property", "home-contents"]),
    "cyber-liability": dict(
        h1="Cyber liability insurance",
        title="Cyber Insurance Brokers for Business | Biltmore",
        desc="Cyber liability insurance for Australian businesses: breach response, extortion, legal costs and lost income, and the security questions insurers ask.",
        img="servers",
        ask=["Whether multi-factor authentication is used for email and remote access", "How often backups are made, tested and kept offline", "The number and type of personal records you hold", "How changes to bank details are verified", "Staff training and incident response plans"],
        out=["Incidents known before the policy began", "The cost of improving systems beyond their earlier state", "Payment redirection fraud, unless it is selected", "Failure of power, telecommunications or other infrastructure"],
        faq=[("Do small businesses hold cyber insurance?", "Many do. A business of any size can be affected if it relies on email, online payments or stored customer records. Policies for smaller businesses usually have shorter proposal forms."),
             ("What should we do first in an incident?", "Call the incident response number in the policy before you engage your own specialists, because insurers usually require their consent for response costs. Then tell us.")],
        rel=["technology-it", "management-liability", "professional-services", "business-interruption"]),
    "directors-officers": dict(
        h1="Directors’ and officers’ liability insurance",
        title="Directors and Officers Insurance | Biltmore",
        desc="Directors’ and officers’ liability insurance: who is covered, defence costs, regulatory investigations and how D&O fits with management liability.",
        img="boardroom",
        ask=["Current directors and officers, and recent changes", "Financial statements and any audit qualifications", "Capital raising, mergers or restructuring", "Disputes with shareholders, creditors or regulators", "Any deed of indemnity and existing run-off arrangements"],
        out=["Fraud and deliberate wrongdoing, once established", "Claims or circumstances known before the policy began", "Fines that the law does not allow to be insured", "Injury and property damage"],
        faq=[("Are former directors covered?", "Many policies include past directors for acts done while in office, provided that the policy is in force when the claim is made. Directors who resign should ask how cover will continue."),
             ("Who counts as an officer?", "The policy definition decides. It normally extends beyond appointed directors to senior managers who take part in decisions, and sometimes to employees named in the same claim.")],
        rel=["management-liability", "not-for-profit", "professional-indemnity", "cyber-liability"]),
    "environmental-liability": dict(
        h1="Environmental liability insurance",
        title="Environmental Liability Insurance | Biltmore",
        desc="Environmental liability insurance for businesses that store or carry fuels, chemicals or waste: clean-up costs, third-party claims and legal defence.",
        img="tanks",
        ask=["Substances stored, used or carried, and the quantities", "Bunding, tank age and inspection records", "Past use of the land, and any site reports", "Licences, and dealings with the environmental authority", "Spill response procedures"],
        out=["Contamination known before the policy began", "Deliberate breach of environmental law", "Routine maintenance and compliance upgrades", "Fines that the law does not allow to be insured"],
        faq=[("Does public liability cover pollution?", "Many public liability policies cover only pollution that is sudden and accidental, and exclude anything gradual. They may also exclude clean-up of your own site."),
             ("Can a site with past contamination be insured?", "Sometimes. Insurers will want recent environmental reports and may exclude what is already known while covering new events.")],
        rel=["manufacturing-industrial", "transport-logistics", "agriculture-farming", "public-liability"]),
    "product-liability": dict(
        h1="Product liability insurance",
        title="Product Liability Insurance Brokers | Biltmore",
        desc="Product liability insurance for manufacturers, importers, wholesalers and retailers: injury and damage claims, defence costs and product recall.",
        img="warehouse",
        ask=["What each product is, and how it is used", "Country of manufacture, and the markets you sell into", "Testing, standards and labelling", "Agreements with suppliers, and their insurance", "Batch records and recall procedures"],
        out=["The cost of repairing or replacing the product itself", "Recall costs, unless they are added", "Products for aircraft or watercraft, in many policies", "Exports to North America, unless they are declared and accepted"],
        faq=[("I only sell the product. Can I be liable?", "A claim can be brought against others in the supply chain as well as the maker. Under the Australian Consumer Law an importer can be treated as the manufacturer when the maker has no place of business in Australia."),
             ("Does it cover products sold in earlier years?", "Many policies respond to injury or damage that happens during the policy period, whenever the product was sold, but wordings differ. Check this before ending cover when a product line closes.")],
        rel=["public-liability", "manufacturing-industrial", "wholesale-distribution", "hospitality-retail"]),
    "life-insurance": dict(
        h1="Life insurance",
        title="Life Insurance and Income Protection | Biltmore",
        desc="Life cover, income protection, TPD and trauma cover explained. Separate from general insurance and arranged through Oasis Insurance Pty Ltd, AFSL 293770.",
        img="home",
        ask=["Age, occupation and smoking status", "Health and family medical history", "Income, and how it is earned", "Hazardous work or pastimes", "Cover you already hold, including through superannuation"],
        out=["Conditions excluded when the policy was issued", "Illness or injury within a waiting or qualifying period", "Conditions that do not meet the policy’s definition", "Matters that should have been disclosed and were not"],
        faq=[("Can life insurance be held through superannuation?", "Some types can. The ownership of the policy affects who receives the benefit, when it can be released and how it is taxed. Speak to a tax adviser about your own position."),
             ("Should I cancel an existing policy before replacing it?", "Do not cancel existing cover until new cover has been accepted in writing. A new application is assessed on your present health, and waiting periods may begin again.")],
        rel=["home-contents", "landlord", "management-liability", "professional-services"]),
    "landlord": dict(
        h1="Landlord insurance",
        title="Landlord Insurance Brokers | Biltmore",
        desc="Landlord insurance for residential investment property: building, contents, loss of rent, tenant damage and liability, in plain English.",
        img="terraces",
        ask=["Whether the property is a house or a strata lot", "Rebuilding cost and the value of your contents", "Weekly rent and the type of lease", "Who manages the property", "Smoke alarms, pools and the condition of the building"],
        out=["Wear, and lack of maintenance", "Rent owing before the policy began", "Rent default, unless it is included or selected", "Short-stay letting, unless the insurer has accepted it"],
        faq=[("My property is in a strata scheme. What do I insure?", "The owners corporation insures the building. Landlord cover for a strata lot usually deals with your own contents, loss of rent and your liability as owner."),
             ("Is short-stay letting covered?", "Many landlord policies assume a residential tenancy agreement and exclude holiday or short-stay use. Tell us how the property is let, so that the right question is put to insurers.")],
        rel=["strata", "home-contents", "commercial-property", "real-estate-property"]),
    "home-contents": dict(
        h1="Home and contents insurance",
        title="Home and Contents Insurance Brokers | Biltmore",
        desc="Home and contents insurance explained: building and contents sums insured, listed valuables, flood definitions and what policies commonly exclude.",
        img="home",
        ask=["Construction, age and condition of the home", "Rebuilding cost and the value of contents", "Locks, alarms and smoke detectors", "Whether the home is ever unoccupied for long periods", "Claims over recent years"],
        out=["Wear, rust, mould and gradual deterioration", "Damage by pests", "A home left unoccupied beyond the period the policy allows", "Valuables above the limit that were not listed"],
        faq=[("How do I work out the building sum insured?", "Start with the cost of rebuilding to current standards, including demolition, removal of debris and professional fees. A quantity surveyor’s estimate is more reliable than a purchase price."),
             ("Does it cover a business run from home?", "Often only to a small extent. Business stock, equipment and visiting clients may need separate cover, so mention any work you do from the property.")],
        rel=["landlord", "strata", "life-insurance", "tools-equipment"]),
}

# slug, short name, h1, title, description, image, standfirst, body html, related cover slugs
GUIDES = [
    ("certificate-of-currency", "Certificates of currency", "What is a certificate of currency?",
     "What Is a Certificate of Currency? | Biltmore",
     "A certificate of currency confirms that an insurance policy is in force on a given date. What it shows, what it leaves out and how to ask for one.",
     "construction",
     "A certificate of currency is a short document confirming that an insurance policy is in force on the date it is issued. Principals, landlords, councils and lenders ask for one as evidence that you are insured.",
     """<h2>What it shows</h2>
<ul><li>The name of the insured</li><li>The type of policy and the policy number</li><li>The insurer</li><li>The period of insurance</li><li>The limit of liability or sum insured</li><li>Any interested party that has been noted</li></ul>
<h2>What it does not show</h2>
<p>It is a summary. It does not set out the exclusions, conditions, excess or endorsements, and it does not say that the cover meets a particular contract. For that reason some principals ask for the full policy schedule and wording as well.</p>
<p>It also speaks only from its date of issue. A policy can be cancelled or changed the next day.</p>
<h2>Check it before you send it</h2>
<ul><li>The insured name matches the entity that signed the contract. A trading name, or a different company in the same group, may not be enough.</li><li>The policy type is the one requested. A public liability certificate does not answer a request for professional indemnity.</li><li>The limit is at least the figure in the contract.</li><li>The end date is later than the period you need, or you have noted when to send a new one.</li></ul>
<h2>Interested party, principal or additional insured</h2>
<p>These terms do not mean the same thing. Noting an interested party usually records that they have a stake in the policy. Extending cover to a principal, or naming someone as an insured, may give them rights under it. If a contract uses one of these terms, send us the clause as it is written.</p>
<h2>How to ask for one</h2>
<p>If we arranged your policy, <a href="/contact">contact us</a> with the name and address of the person who needs the certificate and any wording they have asked for. If your policy is held directly, ask the insurer.</p>""",
     ["public-liability", "trades-construction", "contract-works"]),
    ("duty-of-disclosure", "What you must tell an insurer", "What you must tell an insurer",
     "Duty of Disclosure in Insurance, Explained | Biltmore",
     "Australian law sets two different duties when you apply for insurance: one for business policies, one for consumer policies. What each asks of you.",
     "ledger",
     "Before an insurer agrees to cover you, the law expects you to be accurate about your risk. The duty differs according to whether the policy is for a business or for personal use.",
     """<h2>Business policies: the duty of disclosure</h2>
<p>For most business insurance, the Insurance Contracts Act 1984 requires you to tell the insurer, before the contract is entered into, every matter you know to be relevant to its decision to insure you and on what terms. It also covers matters that a reasonable person in your circumstances could be expected to know are relevant.</p>
<p>You are not limited to the questions on the form. If something would matter to the insurer, it should be mentioned even if nobody asked.</p>
<p>You do not need to disclose something that reduces the risk, that is common knowledge, that the insurer already knows or ought to know, or that the insurer has said it does not need.</p>
<h2>Consumer policies: reasonable care</h2>
<p>For a policy obtained wholly or mainly for personal, domestic or household purposes, such as home and contents, the duty is to take reasonable care not to make a misrepresentation. In practice that means answering the insurer’s questions honestly, accurately and completely.</p>
<h2>When it applies</h2>
<p>The duty applies when you first take out a policy, and again when you renew, extend, vary or reinstate it. Something that changed during the year is easily forgotten at renewal.</p>
<h2>What is often missed</h2>
<ul><li>Claims or losses that were never lodged</li><li>Insurance that was declined, cancelled or renewed on special terms</li><li>Criminal convictions or insolvency of an owner or director</li><li>New activities, products or locations</li><li>Building work, vacancy or a change of tenant</li></ul>
<h2>If something is left out</h2>
<p>Depending on the circumstances, an insurer may reduce what it pays on a claim to the position it would have been in had it known, or cancel the policy. If the failure was fraudulent, it may treat the policy as though it never existed.</p>
<p>If you are unsure whether something is relevant, tell us and we will raise it with the insurer. The Act is published on the <a href="https://www.legislation.gov.au/C2004A02944/latest/text" target="_blank" rel="noopener">Federal Register of Legislation</a>.</p>""",
     ["commercial-property", "professional-indemnity", "home-contents"]),
    ("underinsurance", "Under-insurance and average", "Under-insurance and the average clause",
     "Under-Insurance and the Average Clause | Biltmore",
     "If property is insured for less than its value, an average clause can reduce even a partial claim. How the calculation works, with an example.",
     "terraces",
     "Property that is insured for less than its full value may be under-insured. Many commercial policies contain an average clause, also called co-insurance, which reduces a claim in proportion to the shortfall.",
     """<h2>How the calculation works</h2>
<p>The clause compares the sum insured with the value of the property. Many policies test against 80% of that value, though the percentage varies. Here is an illustration, before any excess.</p>
<dl class="spec"><div><dt>Value</dt><dd>$1,000,000 to replace</dd></div><div><dt>Tested at</dt><dd>80%, which is $800,000</dd></div><div><dt>Sum insured</dt><dd>$600,000</dd></div><div><dt>Loss</dt><dd>$100,000</dd></div><div><dt>Payable</dt><dd>$600,000 &divide; $800,000 &times; $100,000 = $75,000</dd></div></dl>
<p>The loss was well within the sum insured, but the owner still bears $25,000. This surprises people, because they expect under-insurance to matter only after a total loss.</p>
<h2>What the law requires</h2>
<p>Under section 44 of the Insurance Contracts Act 1984, an insurer cannot rely on an average clause unless it clearly told you in writing, before the contract was entered into, what the clause does. For a home that you or your family live in, and its contents, the clause cannot reduce a claim if the sum insured is at least 80% of the value.</p>
<h2>How sums insured fall behind</h2>
<ul><li>Building costs have risen since the figure was set</li><li>Extensions, fit-out or new equipment were not added</li><li>Demolition, debris removal and professional fees were left out</li><li>The figure was taken from a purchase price or a depreciated value</li><li>Stock was declared at its average and not its peak</li></ul>
<h2>What to do about it</h2>
<p>Have buildings valued for insurance by a qualified valuer or quantity surveyor, and repeat the exercise every few years. Keep an equipment list with current replacement prices. We do not provide valuations, but we can explain how your policy applies the figure you give.</p>""",
     ["commercial-property", "business-interruption", "strata"]),
    ("claims-made-policies", "Claims-made policies", "How claims-made policies work",
     "Claims-Made Policies Explained | Biltmore",
     "Professional indemnity, D&O and cyber policies usually respond when a claim is made, not when the work was done. What that means for you.",
     "office",
     "Some policies respond according to when an event happened. Others respond according to when a claim is made. Professional indemnity, management liability and many cyber policies are of the second kind.",
     """<h2>Two ways a policy can respond</h2>
<p><strong>Occurrence.</strong> The policy in force when the injury or damage happened is the one that responds, even if the claim comes later. Public liability is usually written in this way.</p>
<p><strong>Claims-made.</strong> The policy in force when the claim is first made against you, and notified to the insurer, is the one that responds, even if the work was done years earlier.</p>
<h2>Why continuity matters</h2>
<p>If a claims-made policy lapses, a claim that arrives afterwards may have no policy to answer it, even though you were insured when you did the work.</p>
<h2>The retroactive date</h2>
<p>The schedule may show a retroactive date. Work done before it is not covered. When you change insurers, check that the date does not move forward.</p>
<h2>Telling the insurer early</h2>
<p>If you become aware of facts that might lead to a claim, give the insurer written notice as soon as reasonably practicable and before the policy expires. Section 40(3) of the Insurance Contracts Act 1984 then prevents the insurer from refusing the later claim only because it was made after the policy ended.</p>
<p>A telephone call is not enough for this purpose. The notice has to be in writing and has to reach the insurer during the policy period.</p>
<h2>When you stop work</h2>
<p>Run-off cover continues a claims-made policy for past work after a business closes, is sold or changes direction. Contracts and professional rules may state how long it should be kept.</p>""",
     ["professional-indemnity", "management-liability", "directors-officers"]),
    ("public-liability-or-professional-indemnity", "Public liability or professional indemnity", "Public liability and professional indemnity: the difference",
     "Public Liability vs Professional Indemnity | Biltmore",
     "Public liability is for injury and property damage. Professional indemnity is for loss caused by advice or services. How to tell which is being asked for.",
     "boardroom",
     "The two are often requested together and easily confused. Public liability is about injury and physical damage. Professional indemnity is about loss that flows from advice, design or a professional service.",
     """<h2>Side by side</h2>
<div class="table"><table><thead><tr><th scope="col"></th><th scope="col">Public liability</th><th scope="col">Professional indemnity</th></tr></thead><tbody>
<tr><th scope="row">Responds to</th><td>Injury to other people and damage to their property</td><td>Loss alleged to result from your advice, design or service</td></tr>
<tr><th scope="row">Example</th><td>A visitor trips over a cable at your premises</td><td>An error in a report leads a client to overspend</td></tr>
<tr><th scope="row">Usually written</th><td>On an occurrence basis</td><td>On a claims-made basis</td></tr>
<tr><th scope="row">Often requested by</th><td>Landlords, principals, councils and event organisers</td><td>Clients, professional bodies and licensing authorities</td></tr></tbody></table></div>
<h2>Where they meet</h2>
<p>Some work involves both. An engineer visits sites and also produces calculations. A fitness instructor can injure a client through a dropped weight or through a poor programme. A designer who also supervises installation has a foot in each.</p>
<p>In those cases the two policies need to be read together, because each may exclude what it expects the other to cover.</p>
<h2>Reading a request</h2>
<p>If a contract asks for one of them, send the certificate for that cover and not the other. If the clause is unclear, ask the other party what it needs in writing. For advice on what a contract obliges you to do, speak to a lawyer.</p>""",
     ["public-liability", "professional-indemnity", "professional-services"]),
    ("contract-insurance-clauses", "Insurance clauses in contracts", "Reading the insurance clause in a contract",
     "Insurance Clauses in Contracts, Explained | Biltmore",
     "What to look for in the insurance clause of a contract or lease before you sign: types of cover, limits, named parties, duration and indemnities.",
     "warehouse",
     "Most commercial contracts and leases tell you what insurance to hold. Read that clause before you sign, while there is still time to ask for it to be changed.",
     """<h2>Six things to look for</h2>
<ul><li><strong>The types of cover.</strong> Public liability, professional indemnity, contract works and motor are separate policies.</li><li><strong>The limit.</strong> Note whether it applies to each claim or to all claims in the year.</li><li><strong>Who must be named.</strong> Being noted, being covered as a principal and being a joint insured are different things.</li><li><strong>How long it must last.</strong> Professional indemnity is often required for years after the work ends.</li><li><strong>The evidence.</strong> A certificate of currency may be enough, or the full policy may be requested.</li><li><strong>The start date.</strong> Cover is normally required before you go on site or take possession.</li></ul>
<h2>Watch the indemnity as well</h2>
<p>An indemnity clause can make you responsible for more than the general law would. Liability policies commonly exclude liability that exists only because you agreed to it. The result can be a promise that no policy supports.</p>
<h2>Terms that may be difficult to insure</h2>
<ul><li>Unlimited liability, or liability for the other party’s own fault</li><li>Penalties and liquidated damages</li><li>A promise that work will be fit for every purpose</li><li>A requirement to keep a particular policy for many years at a fixed limit</li></ul>
<h2>What we can do, and what we cannot</h2>
<p>Send us the clause and we will put its requirements to insurers and show you how the quotations compare with it. We do not give legal advice, and we cannot certify that a policy satisfies a contract. A lawyer can advise on the contract itself.</p>""",
     ["contract-works", "public-liability", "technology-it"]),
    ("changing-insurance-broker", "Changing insurance broker", "How to change insurance broker",
     "How to Change Insurance Broker | Biltmore",
     "Changing insurance broker does not have to mean changing insurer or losing cover. How a letter of appointment works, and what to check first.",
     "sydney",
     "You can usually change broker at any time. Your policies stay with the same insurers, on the same terms, unless you decide otherwise.",
     """<h2>How it works</h2>
<ol class="steps"><li><div><h3>Choose the new broker</h3><p>Ask who will look after you, how they are paid and which licensee they act under.</p></div></li><li><div><h3>Sign a letter of appointment</h3><p>This tells insurers that the new broker now acts for you, and lists the policies concerned.</p></div></li><li><div><h3>The insurers confirm the change</h3><p>They record the new broker and send future documents there. How long this takes depends on the insurer.</p></div></li><li><div><h3>Review before renewal</h3><p>The new broker collects your schedules and claims history, ready for the next renewal.</p></div></li></ol>
<h2>What to check first</h2>
<ul><li>Any agreement with your current broker, including its notice period and fees</li><li>Whether premium funding is in place</li><li>Open claims, and who will manage them</li><li>Policies placed through a scheme that only one broker can access</li></ul>
<h2>When to do it</h2>
<p>Allow plenty of time before renewal. Insurers must give at least 14 days’ written notice of expiry for most general insurance that is usually renewed, but a business with several policies will want longer than that to compare quotations.</p>
<h2>Confirm that a broker is licensed</h2>
<p>Anyone who advises on or arranges insurance needs an Australian Financial Services Licence, or must act as the authorised representative of someone who holds one. You can search the public registers on the <a href="https://asic.gov.au" target="_blank" rel="noopener">ASIC website</a>. Our own details are on the <a href="/about#licence">About page</a>.</p>""",
     ["management-liability", "commercial-property", "public-liability"]),
    ("preparing-for-renewal", "Preparing for renewal", "Preparing for your insurance renewal",
     "Business Insurance Renewal Checklist | Biltmore",
     "A checklist for renewing business insurance: what changed this year, which figures to update, what insurers will ask and when to begin.",
     "workshop",
     "A renewal is a new contract. The information you gave last year may no longer be right, and the duty to give accurate information applies again.",
     """<h2>When to begin</h2>
<p>Six to eight weeks before expiry is a sensible point for most businesses, and earlier if the risk is unusual or there have been claims. Section 58 of the Insurance Contracts Act 1984 requires an insurer to give written notice at least 14 days before renewable general insurance expires. That is a minimum, and not a comfortable working period.</p>
<h2>What has changed</h2>
<ul><li>New services, products, locations or markets</li><li>New premises, building work or a change of tenant</li><li>Vehicles, plant and equipment bought or sold</li><li>Staff numbers and the use of contractors</li><li>Changes of ownership, directors or trading names</li><li>Contracts with new insurance requirements</li><li>Losses and incidents, including those not claimed</li></ul>
<h2>Figures to update</h2>
<ul><li>Turnover, actual and forecast</li><li>Wages and contractor payments</li><li>Building, contents and stock at replacement cost</li><li>Gross profit, using the policy’s own definition</li></ul>
<h2>Reading the renewal offer</h2>
<p>Do not compare the premium alone. Look for changes in excess, limits, exclusions and endorsements, and for any new condition such as an alarm or a security control. Ask for an explanation of anything that was not in last year’s policy.</p>
<h2>Before the old policy ends</h2>
<p>Notify the insurer in writing of any circumstance that could lead to a claim under a claims-made policy. Confirm that the new cover is in place, and ask for fresh certificates of currency where other people rely on them.</p>""",
     ["business-interruption", "commercial-property", "professional-indemnity"]),
]
