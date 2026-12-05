package mrgreat.modules.sys.service;

public interface TokenService {
    /**
 * token
     *
     * @param userId
     * @return
     */
    String createToken(long userId);
}
