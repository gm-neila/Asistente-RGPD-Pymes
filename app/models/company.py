from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any
from datetime import date
from enum import Enum

class LegalForm(str, Enum):
    """Formas jurídicas de empresa en España"""
    SL = "Sociedad Limitada (S.L.)"
    SA = "Sociedad Anónima (S.A.)"
    SLU = "Sociedad Limitada Unipersonal (S.L.U.)"
    AUTONOMO = "Autónomo"
    CB = "Comunidad de Bienes (C.B.)"
    SC = "Sociedad Civil (S.C.)"
    COOP = "Cooperativa"
    ASSOC = "Asociación"
    FUND = "Fundación"
    OTHER = "Otra"

class DataCategory(str, Enum):
    """Categorías de datos según RGPD"""
    IDENTIFICATION = "Datos identificativos básicos"
    CONTACT = "Datos de contacto"
    ECONOMIC = "Datos económicos y financieros"
    ACADEMIC = "Datos académicos y profesionales"
    COMMERCIAL = "Datos de transacciones comerciales"
    SOCIAL = "Datos de circunstancias sociales"
    SPECIAL_HEALTH = "Datos de salud (categoría especial)"
    SPECIAL_BIOMETRIC = "Datos biométricos (categoría especial)"
    SPECIAL_GENETIC = "Datos genéticos (categoría especial)"
    SPECIAL_IDEOLOGY = "Datos de ideología, religión o creencias (categoría especial)"
    SPECIAL_UNION = "Datos de afiliación sindical (categoría especial)"
    SPECIAL_SEX_LIFE = "Datos de vida u orientación sexual (categoría especial)"
    SPECIAL_ETHNIC = "Datos de origen étnico o racial (categoría especial)"
    MINORS = "Datos de menores de edad"

class LegalBasis(str, Enum):
    """Bases legales para tratamiento según RGPD"""
    CONSENT = "Consentimiento del interesado (Art. 6.1.a)"
    CONTRACT = "Ejecución de un contrato (Art. 6.1.b)"
    LEGAL_OBLIGATION = "Cumplimiento de obligación legal (Art. 6.1.c)"
    VITAL_INTEREST = "Protección de intereses vitales (Art. 6.1.d)"
    PUBLIC_INTEREST = "Cumplimiento de misión de interés público (Art. 6.1.e)"
    LEGITIMATE_INTEREST = "Interés legítimo (Art. 6.1.f)"

@dataclass
class Purpose:
    """Finalidad del tratamiento con su base legal y plazo de conservación"""
    description: str = ""
    legal_basis: LegalBasis = LegalBasis.CONSENT
    recipients: List[str] = field(default_factory=list)
    retention_period: str = "Mientras dure la relación contractual y las obligaciones legales aplicables"
    details: str = ""

@dataclass
class SecurityMeasure:
    """Medida técnica u organizativa de seguridad"""
    name: str = ""
    category: str = "técnica"
    description: str = ""

@dataclass
class DPOInfo:
    """Información del Delegado de Protección de Datos"""
    name: str = ""
    email: str = ""
    phone: str = ""
    external: bool = False
    company: str = ""

@dataclass
class Company:
    """Modelo ampliado para almacenar datos completos de una empresa"""
    
    # Identificación básica - todos con valores por defecto
    id: str = ""
    name: str = ""
    legal_name: str = ""
    tax_id: str = ""
    legal_form: LegalForm = field(default=LegalForm.SL)
    
    # Contacto y ubicación - todos con valores por defecto
    address: str = ""
    postal_code: str = ""
    city: str = ""
    province: str = ""
    country: str = "España"
    email: str = ""
    phone: str = ""
    website: str = ""
    
    # Información de actividad - todos con valores por defecto
    sector: str = ""
    activity: str = ""
    cnae_code: str = ""
    employees_count: Optional[int] = None
    founding_date: Optional[date] = None
    
    # Información RGPD - todos con valores por defecto
    has_dpo: bool = False
    dpo_info: Optional[DPOInfo] = None
    data_categories: List[DataCategory] = field(default_factory=list)
    purposes: List[Purpose] = field(default_factory=list)
    international_transfers: bool = False
    transfer_countries: List[str] = field(default_factory=list)
    transfer_safeguards: str = ""
    
    # Seguridad y cumplimiento - todos con valores por defecto
    security_measures: List[SecurityMeasure] = field(default_factory=list)
    certifications: List[str] = field(default_factory=list)
    sector_regulations: List[str] = field(default_factory=list)
    codes_of_conduct: List[str] = field(default_factory=list)
    
    # Metadatos - todos con valores por defecto
    created_at: Optional[date] = None
    updated_at: Optional[date] = None
    
    # Métodos para serializar/deserializar
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el objeto a diccionario"""
        result = {
            "id": self.id,
            "name": self.name,
            "legal_name": self.legal_name,
            "tax_id": self.tax_id,
            "legal_form": self.legal_form.value if isinstance(self.legal_form, LegalForm) else self.legal_form,
            "address": self.address,
            "postal_code": self.postal_code,
            "city": self.city,
            "province": self.province,
            "country": self.country,
            "email": self.email,
            "phone": self.phone,
            "website": self.website,
            "sector": self.sector,
            "activity": self.activity,
            "cnae_code": self.cnae_code,
            "employees_count": self.employees_count,
            "founding_date": self.founding_date.isoformat() if self.founding_date else None,
            "has_dpo": self.has_dpo,
            "international_transfers": self.international_transfers,
            "transfer_countries": self.transfer_countries,
            "transfer_safeguards": self.transfer_safeguards,
            "certifications": self.certifications,
            "sector_regulations": self.sector_regulations,
            "codes_of_conduct": self.codes_of_conduct,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
        
        # Convertir enumeraciones y objetos complejos
        if self.dpo_info:
            result["dpo_info"] = {
                "name": self.dpo_info.name,
                "email": self.dpo_info.email,
                "phone": self.dpo_info.phone,
                "external": self.dpo_info.external,
                "company": self.dpo_info.company
            }
            
        result["data_categories"] = [
            cat.value if isinstance(cat, DataCategory) else cat 
            for cat in self.data_categories
        ]
        
        result["purposes"] = [
            {
                "description": p.description,
                "legal_basis": p.legal_basis.value if isinstance(p.legal_basis, LegalBasis) else p.legal_basis,
                "recipients": p.recipients,
                "retention_period": p.retention_period,
                "details": p.details
            }
            for p in self.purposes
        ]
        
        result["security_measures"] = [
            {
                "name": m.name,
                "category": m.category,
                "description": m.description
            }
            for m in self.security_measures
        ]
        
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        """Crea una instancia desde un diccionario"""
        
        # Convertir datos de fecha
        founding_date = None
        if data.get("founding_date"):
            try:
                founding_date = date.fromisoformat(data["founding_date"])
            except (ValueError, TypeError):
                pass
                
        created_at = None
        if data.get("created_at"):
            try:
                created_at = date.fromisoformat(data["created_at"])
            except (ValueError, TypeError):
                pass
                
        updated_at = None
        if data.get("updated_at"):
            try:
                updated_at = date.fromisoformat(data["updated_at"])
            except (ValueError, TypeError):
                pass
        
        # Convertir enumeraciones
        try:
            legal_form = LegalForm(data.get("legal_form")) if data.get("legal_form") else LegalForm.SL
        except ValueError:
            legal_form = LegalForm.OTHER
        
        # Procesar datos del DPO
        dpo_info = None
        if data.get("has_dpo") and data.get("dpo_info"):
            dpo_data = data["dpo_info"]
            dpo_info = DPOInfo(
                name=dpo_data.get("name", ""),
                email=dpo_data.get("email", ""),
                phone=dpo_data.get("phone", ""),
                external=dpo_data.get("external", False),
                company=dpo_data.get("company", "")
            )
        
        # Procesar categorías de datos
        data_categories = []
        for cat in data.get("data_categories", []):
            try:
                data_categories.append(DataCategory(cat))
            except ValueError:
                data_categories.append(cat)
        
        # Procesar finalidades
        purposes = []
        for p in data.get("purposes", []):
            try:
                legal_basis = LegalBasis(p.get("legal_basis")) if p.get("legal_basis") else LegalBasis.CONSENT
            except ValueError:
                legal_basis = LegalBasis.CONSENT
                
            purposes.append(Purpose(
                description=p.get("description", ""),
                legal_basis=legal_basis,
                recipients=p.get("recipients", []),
                retention_period=p.get("retention_period", ""),
                details=p.get("details", "")
            ))
        
        # Procesar medidas de seguridad
        security_measures = []
        for m in data.get("security_measures", []):
            security_measures.append(SecurityMeasure(
                name=m.get("name", ""),
                category=m.get("category", "técnica"),
                description=m.get("description", "")
            ))
        
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            legal_name=data.get("legal_name", data.get("name", "")),
            tax_id=data.get("tax_id", ""),
            legal_form=legal_form,
            address=data.get("address", ""),
            postal_code=data.get("postal_code", ""),
            city=data.get("city", ""),
            province=data.get("province", ""),
            country=data.get("country", "España"),
            email=data.get("email", ""),
            phone=data.get("phone", ""),
            website=data.get("website", ""),
            sector=data.get("sector", ""),
            activity=data.get("activity", ""),
            cnae_code=data.get("cnae_code", ""),
            employees_count=data.get("employees_count"),
            founding_date=founding_date,
            has_dpo=data.get("has_dpo", False),
            dpo_info=dpo_info,
            data_categories=data_categories,
            purposes=purposes,
            international_transfers=data.get("international_transfers", False),
            transfer_countries=data.get("transfer_countries", []),
            transfer_safeguards=data.get("transfer_safeguards", ""),
            security_measures=security_measures,
            certifications=data.get("certifications", []),
            sector_regulations=data.get("sector_regulations", []),
            codes_of_conduct=data.get("codes_of_conduct", []),
            created_at=created_at,
            updated_at=updated_at
        )
