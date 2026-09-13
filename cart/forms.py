from django import forms 

from .models import Order
from site_setting.service import DistrictService

class OrderForm(forms.ModelForm):
    thana = forms.CharField(
        
        widget = forms.Select(
            attrs = {
                "type":'select',
                "class":'form-select',
                "id":'thana',
                "onchange":"loadShippingCharge()",
                "required":True
            }
        )
    )
    
    def __init__(self , *args , **kwargs):
        super().__init__(*args , **kwargs)
    
        for name , field in self.fields.items():
    
            field.widget.attrs.update({"class":"form-control" , "placeholder":name.replace("_" , " ").title() , "id":name , "onclick":"loadThanas()" if name == "district" else None})
    
            field.label_suffix = ""
            
    class Meta:
        model = Order
        exclude = ["user" , "total_price" , "status" , "created_at" , "shipped_at" , "shipping_charge" , "thana"]
