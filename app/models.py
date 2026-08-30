class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(default="", max_length=1000)
    due_date: Optional[date] = None
    priority: Priority = "Medium"
    status: TaskStatus = "To Do"


class TaskUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(default="", max_length=1000)
    due_date: Optional[date] = None
    priority: Priority
    status: TaskStatus