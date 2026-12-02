import os
import sys
import site

if sys.version_info.major == 2:
    _PYTHON2_ = True
else:
    _PYTHON2_ = False

if _PYTHON2_:
    site.addsitedir('../../../')
    from FoxitPDFSDKPython2 import *
else:
    from FoxitPDFSDKPython3 import *

sn = "replace this text sn value in gsdk_sn.txt where sn="
key = "replace this text sign value in gsdk_key.txt where sign="


input_file = "template.pdf"


class SDKLibMgr:

    def __init__(self):
        self.is_initialize_ = False

    def Initialize(self):
        # Initialize library
        error_code = Library.Initialize(sn, key)
        if error_code != e_ErrSuccess:
            print("Library Initialize Error: {}".format(error_code))
            return False
        self.is_initialize_ = True
        return True

    def Release(self):
        if self.is_initialize_:
            Library.Release()


def main():
    err_ret = 0


    doc = PDFDoc(input_file)
    error_code = doc.Load("")
    if error_code != e_ErrSuccess:
        print("The PDFDoc ", input_file, " Error: ", error_code)
        return
    #Page index starts at 0. Call PDFDoc.GetPageCount to get the total count of pages in the PDF
    #This code gets the text of the first page.
    page = doc.GetPage(0)
    page.StartParse(PDFPage.e_ParsePageNormal, None, False)
    form = Form(doc)
    fieldCount = form.GetFieldCount("");
    for i in range(fieldCount):
        field = form.GetField(i,"")
        name = field.GetName()
        if name == "fromName":
            field.SetValue("newFromNameGoesHere")
        if name == "toName":
            field.SetValue("NewToNameGoesHere")
        value = field.GetValue()
        print(name + ": "+value)
    
    doc.SaveAs("invoice1.pdf",PDFDoc.e_SaveFlagNormal)

    return err_ret


if __name__ == '__main__':
    libmgr = SDKLibMgr()
    if libmgr.Initialize():
        main()

    libmgr.Release()
