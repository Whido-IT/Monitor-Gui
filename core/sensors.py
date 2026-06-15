import wmi
import pythoncom



class TemperatureSensor:


    def cpu_temperature(self):

        try:

            pythoncom.CoInitialize()



            w = wmi.WMI(
                namespace="root\\WMI",
                privileges=["Security"]
            )


            sensors = (
                w.MSAcpi_ThermalZoneTemperature()
            )



            if sensors:


                values = []


                for sensor in sensors:


                    temp = (
                        sensor.CurrentTemperature / 10
                    ) - 273.15


                    values.append(
                        temp
                    )



                if values:

                    return round(
                        max(values),
                        1
                    )



        except Exception as e:


            print(
                "Erro temperatura:",
                e
            )



        finally:

            try:

                pythoncom.CoUninitialize()

            except:

                pass



        return "N/D"