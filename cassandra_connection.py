from cassandra.cluster import Cluster

def get_cassandra_session():
    cluster = Cluster(["127.0.0.1"])
    session = cluster.connect("student_analytics")
    return session


if __name__ == "__main__":
    session = get_cassandra_session()
    print("Successfully connected to Cassandra!")