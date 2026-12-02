# pdfTemplate
Sample on how to use a PDF as a template and filling it with data

# Prerequisites
 - Python version 3.x

# How to run this sample?
 1. Go to https://www.foxit.com/sdk/pdf/ and click on "Start Free 30-day Trial" 
 2. Fill in the form to get the trial download
 3. Download the "Foxit PDF SDK for Windows (Python)" or "Foxit PDF SDK for Linux (Python)" or "Foxit PDF SDK for Mac (Python)"
 4. The download will be a zip file like foxitpdfsdk_12_0_win_python.zip
 5. Unzip the file and located the gsdk_sn.txt and gsdk_key.txt located at foxitpdfsdk_12_0_win_python\FoxitPDFSDKPython2
 6. Replace the sn value with the sn value found in gsdk_sn.txt where sn=
 7. Replace the sn value with the sign value found in gsdk_sn.txt where sign=  
 *Note: See foxitpdfsdk_12_0_win_python\examples\simple_demo\annotation\annotation.py and the value of sn and key as an example.*
 8. pip install FoxitPDFSDKPython3
 9. python pdf_template.py
 
 # Things you should know
 - template.pdf was created using Foxit PDF Editor
 - name of the field can be set using Foxit PDF Editor (Form->Select->"Select Annotation"->(select field)->right click properties
 - SDK can also set the name when creating the field.  The API is Form.AddControl.  
 - To rename a field call Form.RemoveField to remove the field and re-add the field with Form.AddControl with the new name.

