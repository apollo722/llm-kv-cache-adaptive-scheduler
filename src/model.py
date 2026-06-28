from sklearn.ensemble import RandomForestRegressor

class KVPolicyModel:
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=50)

    def fit(self, X, y):
        self.model.fit(X, y)

    def predict(self, X):
        return self.model.predict(X)
