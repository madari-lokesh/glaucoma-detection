class Model:
    def __init__(self,title,description,result_yes,result_no,attributes):
        self.title = title
        self.description = description
        self.result_yes = result_yes
        self.result_no = result_no
        self.attributes = attributes


models = {

      "Glaucoma" : Model("Glaucoma Predictor",
                      "Our Glaucoma predictor is a tool designed to provide individuals with a preliminary risk assessment of having a Glaucoma.Our predictor is easy to use, and its results are presented in a clear and easy-to-understand format",
                      "Having Glaucoma",
                      "Not having Glaucoma",
                      ['mri_image']
      )
}