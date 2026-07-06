class AuthService {
  constructor(apiClient) {
    this.api = apiClient;
  }

  async login(email, password) {
    return this.api.post('/auth/login/', {
      username: email,
      password: password,
    });
  }

  async logout() {
    return this.api.post('/auth/logout/');
  }
}