from db.connection import connect_to_db

def insert_many(collection, dict_list):
    try:
        print(dict_list)
        db = connect_to_db()
        result = db[collection].insert_many(dict_list)
        print(f"Inserted {len(result.inserted_ids)} documents into the collection '{collection}'")
    except Exception as e:
        print(f"An error occurred while inserting documents: {e}")
