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
    
            field.widget.attrs.update({"class":"form-control" , "placeholder":name.replace("_" , " ").title()})
    
            field.label_suffix = ""
            
    class Meta:
        model = Order
        exclude = ["user" , "total_price" , "status" , "created_at" , "shipped_at" , "shipping_charge" , "thana"]

class OrderFilterForm(forms.Form):
    date_from = forms.DateField(
        widget = forms.DateInput(attrs = {"type":"date"}),
    )
    date_to = forms.DateField(
        widget = forms.DateInput(attrs = {"type":"date"})
    )

    def __init__(self, *args , **kwargs):
        super().__init__(*args , **kwargs)

        for name , field in self.fields.items():
            field.widget.attrs.update({"class":"form-control" , "id":name})
            field.label_suffix = ""

