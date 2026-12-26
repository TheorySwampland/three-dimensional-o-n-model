# 易轴自发磁化的自然剂量

**原格推导，待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)。沿用[正二次场的强轴](order.md)的极限次序。作用加 $h X_i+\lambda\cos2\theta_i$，先取自由穷竭极限，再令 $h\downarrow0$，读强轴自发磁化 $m_+(\lambda)$。写
$$
        g_s=a_s^2,\qquad H_s=(s^3a_s)^{-1},\qquad
                \Gamma_s=s^3 b_s
$$
其中 $a_s,b_s$ 为零场一荷、真二荷点单位。

## 结论

对任意固定正紧区间 $I\subset (0,\infty)$，
$$
  \boxed{\qquad
       m_+(\lambda)\asymp_I a_s
                       \qquad (\lambda\Gamma_s\in I).
  \qquad}                                                           \tag{1}
$$
因而
$$
          m_+(\lambda)=\lambda^{\Delta/(3-D_2)+o(1)}
                         \qquad(\lambda\downarrow0).
$$
这里 $\Delta,D_2$ 分别为[一荷及二荷的衰减指数](../pole/harmonic.md)。在相同剂量，允许再加 $0\le h\lesssim H_s$，正侧的一荷、二荷磁化与压强分别为 $a_s,b_s,s^{-3}$ 量级，弱轴有[指数质量与磁化率](mass.md)的 $1/s$、$s^3g_s$ 量级。第一轴取左右两种单侧极限时一荷符号相反。两个纯剂量上界与这里的下界未给出自发磁化的极限振幅。

## 有限响应的场

固定 $A,C_*>0$。若
$$
       0<h\le H_s,\qquad 0\le\lambda\le A/\Gamma_s,\qquad
       \sum_i\operatorname{Cov}_{h,\lambda}(X_0,\cos2\theta_i)
                              \le C_* m(h,\lambda)\Gamma_s ,        \tag{2}
$$
则
$$
                         m(h,\lambda)\gtrsim_{A,C_*} a_s            \tag{3}
$$
对充分大的 $s$ 成立。否则令 $B=a_s/m(h,\lambda)\to\infty$，取 $R=\lceil sB\rceil$，$K=R/s$。由[强轴二点的远处起伏 (2)](spread.md#结论)，
$$
              \operatorname{Av}_{x\in Q_R}\langle X_0X_x\rangle
                            \lesssim g_s(B^{-2}+K^{-p_*}) .
$$
这里 $p_*>q=2\Delta$，该文对 $a_s/m$ 的幂条件可取指数一。另一方面 Ginibre 及零场的[固定倍率比较](../normalization.md)给同一均值至少 $c g_R$。由正规变化对固定 $q<q'<\min(2,p_*)$ 有 $g_R/g_s\gtrsim K^{-q'}$，矛盾。这一步的 $R/s$ 可随 $s$ 一起增大。

## 去掉响应条件

取 $s_j=2^j$，$\lambda_j=1/\Gamma_{s_j}$，$c_j=m_+(\lambda_j)>0$。$\lambda_{j+1}/\lambda_j\to 2^{D_2-3}$，故对全部充分大 $j$，区间 $[\lambda_{j+1},\lambda_j]$ 的长度与 $\lambda_j$ 同阶。由[无条件幂下界 (1)](order.md#结论)，有固定 $C_0>1$ 使 $c_j\ge C_0^{-j}$ 对所有大 $j$ 成立。

固定任意 $M>1$。存在 $\epsilon_M>0$ 及 $j_M$，若 $j\ge j_M$，
$$
            c_j\le M c_{j+1}\quad\Longrightarrow\quad
                               c_j\ge\epsilon_M a_{s_j}.            \tag{4}
$$
确实先取 $0<h\le H_{s_j}$ 足够小使 $m(h,\lambda_j)\le 2 c_j$。在有限自由图中对中心磁化的对数求导，
$$
       \partial_\lambda\log m_\Lambda
             =\frac{\sum_{i\in\Lambda}
                        \operatorname{Cov}_\Lambda(X_0,\cos2\theta_i)}
                             {m_\Lambda} .
$$
各项均非负。对所选区间积分，取固定有限多项后送穷竭，再取全部项，就有
$$
     \int_{\lambda_{j+1}}^{\lambda_j}
       \frac{\sum_i\operatorname{Cov}_{h,\lambda}(X_0,\cos2\theta_i)}
                         {m(h,\lambda)}\,d\lambda
        \le \log\frac{m(h,\lambda_j)}{m(h,\lambda_{j+1})}
        \le \log(2M).
$$
因而区间中某处满足 (2)，可取 $s=s_j,\ A=1,\ C_*=C\log(2M)$。该处 $m(h,\lambda)\le2 c_j$，用 (3) 证明 (4)。

最后取 $M>C_0$ 也大于所有充分大 $j$ 的 $a_{s_j}/a_{s_{j+1}}$。若某个充分大 $j$ 满足 $c_j<\epsilon_M a_{s_j}$，由 (4) 必有 $c_{j+1}<c_j/M<\epsilon_M a_{s_{j+1}}$，此后一直如此。这与 $c_l\ge C_0^{-l}$ 矛盾。所以在全部二进半径得到 (1) 的下界。任意固定正剂量和一般整数半径，均可用固定倍率的二进半径夹住。上界由[混合场压强](turn.md#结论)直接撤去正的一次场得到。证毕。
