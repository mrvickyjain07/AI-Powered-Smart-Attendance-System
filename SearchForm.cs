public partial class SearchForm : Form
{
    public SearchForm()
    {
        InitializeComponent();
    }

    private void btnSearch_Click(object sender, EventArgs e)
    {
        // ...existing code...
        string query = "SELECT * FROM Students WHERE Student_Id = @StudentId";
        // ...existing code...

        using (SqlConnection conn = new SqlConnection(connectionString))
        {
            SqlCommand cmd = new SqlCommand(query, conn);
            cmd.Parameters.AddWithValue("@StudentId", txtSearch.Text);

            conn.Open();
            SqlDataReader reader = cmd.ExecuteReader();
            if (reader.Read())
            {
                // Ensure all fields are correctly mapped
                txtDep.Text = reader["Dep"].ToString();
                txtCourse.Text = reader["Course"].ToString();
                txtYear.Text = reader["Year"].ToString();
                txtSemester.Text = reader["Semester"].ToString();
                txtStudentId.Text = reader["Student_Id"].ToString();
                txtStudentName.Text = reader["Student_Name"].ToString();
                txtDivision.Text = reader["Division"].ToString();
                txtRollNo.Text = reader["Roll_No"].ToString();
                txtGender.Text = reader["Gender"].ToString();
                txtDOB.Text = reader["DOB"].ToString();
                txtContactNo.Text = reader["Contact_No"].ToString();
                txtAddress.Text = reader["Address"].ToString();
                txtEmail.Text = reader["Email"].ToString();
                txtTeacher.Text = reader["Teacher"].ToString();
                txtPhotoSample.Text = reader["PhotoSample"].ToString();
            }
            conn.Close();
        }
    }

    private void btnShowAll_Click(object sender, EventArgs e)
    {
        // ...existing code...
        string query = "SELECT * FROM Students";
        // ...existing code...

        using (SqlConnection conn = new SqlConnection(connectionString))
        {
            SqlCommand cmd = new SqlCommand(query, conn);

            conn.Open();
            SqlDataReader reader = cmd.ExecuteReader();
            DataTable dt = new DataTable();
            dt.Load(reader);
            dataGridView1.DataSource = dt;
            conn.Close();
        }
    }
}
