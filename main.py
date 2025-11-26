from ctypes import c_int16


class Agent:
    def __init__(self,code_name:str,clearance_level:int):
        self.code_name = code_name
        self.__clearance_level = clearance_level


    def report(self) -> None:
        print(f"Agent {self.code_name} reporting. Clearance Name: {self.clearance_level} ")

    def get_clearance_level(self):
        return self.__clearance_level

    def set_clearance_level(self,level):
        if level <1 or level > 5:
            print("ERROR -No such agent found.")
            return
        self.__clearance_level=level
        return self.__clearance_level

class Mission:
    def __init__(self,mission_name:str,target_location:str,agent:Agent):
        self.mission_name = mission_name
        self.target_location = target_location
        self.assigned_agent = agent

    def assigned_agent(self,agent):
        self.assigned_agent = agent

    def brief(self)->None:
        if self.assigned_agent:
            print(f"Mission: {self.mission_name}, "
                  f"Target: {self.target_location}, "
                  f"Agent: {self.assigned_agent.code_name}")

        else:
            print(f"Mission: {self.mission_name}, Target: {self.target_location}, Agent: No agent assigned")





class IntelTools:
    @staticmethod
    def encrypt_message(msg:str):
        return msg[::-1]
    @staticmethod
    def log_transmission(agent_name,massage:str):
        encrypted = IntelTools.encrypt_message(massage)
        print(f"{agent_name} sent encrypted message: {encrypted}")



class Report:
    def __init__(self,summary,urgency_level,submitted_by:Agent):
        self.summary = summary
        self.urgency_level = urgency_level
        self.submitted_by = submitted_by


class MissionControl:

    def analyze_report(self, report:Report):
        if report.urgency_level >= 4:
            print("Immediate response required.")
        elif report.urgency_level == 3:
            print("High priority. Monitor closely.")
        else:
            print("Routine analysis.")


if __name__ == '__main__':

    ag = Agent("shalom",3)
    miss = Mission("aaa","asdfg",ag)
    miss.brief()


    level = ag.set_clearance_level(4)
    print(level)
    d = ag.get_clearance_level()
    print(d)
    m = IntelTools.encrypt_message("hello")
    print(m)
    IntelTools.log_transmission("yair","hello_world")



    print("="*80)
    agent = Agent("yair",8200)
    print(f"{agent.code_name}_unit 8200")
    report = Report("Immediate extraction needed",4,agent)

    repo = MissionControl()
    repo.analyze_report(report)




























