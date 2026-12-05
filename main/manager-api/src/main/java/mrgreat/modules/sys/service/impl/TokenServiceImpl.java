package mrgreat.modules.sys.service.impl;

import org.springframework.stereotype.Service;

import lombok.AllArgsConstructor;
import mrgreat.modules.security.oauth2.TokenGenerator;
import mrgreat.modules.sys.service.TokenService;

@AllArgsConstructor
@Service
public class TokenServiceImpl implements TokenService {

    @Override
    public String createToken(long userId) {
 // token
        String token = TokenGenerator.generateValue();
        return token;
    }
}
