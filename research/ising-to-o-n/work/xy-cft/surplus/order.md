# 正二次场造成强轴自发磁化

**原格推导，待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$，取自由穷竭，作用中加
$$
                   \sum_i (h X_i+\lambda\cos2\theta_i),
                          \qquad X_i=\cos\theta_i .
$$
沿用[混合场压强](record.md)的一荷磁化 $m(h,\lambda)$。定义
$$
                    m_+(\lambda)=\lim_{h\downarrow0}m(h,\lambda).
$$
这也是单位点压强沿一次场的右导数。先送热力学极限再撤一次场。零一次场的对称自由态本身仍有 $\langle X_0\rangle=0$。

## 结论

无须 W。设零场自由态的点积二点 $G_0(x)\ge c(1+|x|_\infty)^{-p}$，其中 $0<p<2$。则
$$
          \boxed{\qquad
            m_+(\lambda)\gtrsim \min\{1,\lambda^{p/(4-2p)}\}
                       \qquad(\lambda>0).
          \qquad}                                                    \tag{1}
$$
由[逐点严格三半下界](../axis/strict.md)可取 $p<3/2$，故任意正二次场都使强轴有自发磁化。特别在该场下存在纵号相反的两个平移不变 Gibbs 态，分别取一次场从两侧撤去的积聚态即可。

若假设 W，置 $g_s=G_0(s e_1)=a_s^2$，则还有
$$
                  m_+\!\left(\frac{1}{s^2 g_s}\right)
                                  \gtrsim a_s .                     \tag{2}
$$
这里所用剂量大于[混合场上界](turn.md)的 $1/(s^3 b_s)$。在 W 下，接[自然剂量的证明](strong.md)可把此处的下界推进到该剂量。

## 一枚实际场端与相邻两点的行列式

先取有限图，允许任意 $h_i\ge0$、$\lambda_i\ge0$。写 $m_i=\langle X_i\rangle$，$T_{ij}=\langle X_i X_j\rangle$。有
$$
 \begin{aligned}
 \operatorname{Cov}(X_a,X_i X_j)&\ge |m_i T_{aj}-m_j T_{ai}|,\\
 \operatorname{Cov}(X_aX_b,X_i X_j)
                         &\ge |T_{ai}T_{bj}-T_{aj}T_{bi}| .
 \end{aligned}                                                       \tag{3}
$$
位置都允许相同。若 $i,j$ 是相邻点，边强有正下界，度数、边强及所在两点的两种场有固定上界，对 $F=X_a$ 或 $X_a X_b$ 都有
$$
          \operatorname{Cov}(F,X_i X_j)
                         \le C\operatorname{Cov}(F,X_i^2).           \tag{4}
$$
常数只依赖上述局部界。右端可换成 $j$ 处的平方。

取两份独立角 $\theta=\alpha+\delta,\ \theta'=\alpha-\delta$，用
$$
 P=\cos\alpha\cos\delta,\quad Q=\sin\alpha\sin\delta,\qquad
 R=\cos\alpha\sin\delta,\quad S=\sin\alpha\cos\delta .
$$
则 $X=P-Q$、$X'=P+Q$。双份图每条普通边的指数项为
$2J_{ij}(P_iP_j+Q_iQ_j+R_iR_j+S_iS_j)$，点项为
$2h_i P_i+2\lambda_i\cos(2\alpha_i)\cos(2\delta_i)$。积分记作 $E$。给定两角各自的正弦、余弦绝对值，每个点原有四个独立公平号，$P,Q,R,S$ 的号都是其中两个的乘积。展开边和一次场后，任何这些四分量的单项式均有非负积分。二次场因子只含绝对值。

直接展开给
$$
 \begin{aligned}
 4 E[Q_a P_i Q_j]
      &=\operatorname{Cov}(X_a,X_i X_j)+m_i T_{aj}-m_j T_{ai},\\
 4 E[P_a Q_b P_i Q_j+Q_a P_b Q_i P_j]
      &=\operatorname{Cov}(X_a X_b,X_i X_j)+T_{ai}T_{bj}-T_{aj}T_{bi}.
 \end{aligned}
$$
第二行同时保留两项，使单腿乘三腿的项抵消。各式再交换 $i,j$，即得 (3)。

为证 (4)，在每种积分中将 $Q_j$ 换成 $Q_i$，或将 $P_j$ 换成 $P_i$。每次替换后积分至少为原来的固定正倍数。说明 $Q_j$ 的情形。只对所有触及 $i,j$ 的边上四个分量以及这两点的一次场，逐因子使用
$$
              e^{c \sigma u}=\cosh(c u)+\sigma\sinh(cu),
                          \qquad \sigma=\pm1,\quad u\ge0 .
$$
$\sigma$ 为该因子的号，$u$ 为绝对值的乘积。固定这些二选一及外面所有绝对值，余下外图的带号积分仍非负，因为是公平号的乘积在非负单项式耦合中的积分。换腿同时把边 $ij$ 的 $Q_iQ_j$ 这一因子在两项间切换，各点的全部号奇偶完全不变，外图带号积分相同。这个切换对选择是双射。

再对 $i,j$ 两点的绝对值积分。参与的因子数有固定上界，逐个 $\cosh$ 与一可比，$\sinh(cu)$ 与 $cu$ 可比。没有切换的因子中全部外侧绝对值与系数可以共同提出。切换的边强有正下界。归结到两点上的有限种绝对值单项式积分，它们在原先验下都严格正，二次场点权也有双向界。故两种选择的积分之比有统一双向界，共同为零的项直接略去。$P_j$ 同理。于是把上面两行等式各自和交换后的等式相加，将所有 $j$ 处的指定腿移到 $i$，得到 (4)。

## 沿平行射线求和

取 $0<h\le1$，两场齐次。在固定 $h$ 以 $m=m(h,\lambda)$，$T(x)=\langle X_0 X_x\rangle_{h,\lambda}$ 表示全格量。先说明
$$
                 T(x)\longrightarrow m^2\qquad(|x|\to\infty).
$$
事实上 $\operatorname{Cov}(X_0,X_x)\ge0$ 由余弦 Ginibre。由[正一次场的解析性](record.md#正的一次场与连续性)，有限自由盒的单位点压强二阶一次场导数在固定 $h>0$ 时有界，二次场逐点项仍为锥定理允许的形式。该导数为盒内所有纵向协方差之和除体积。保留任意固定有限簇位移并取内部平均极限，得全格的非负协方差行和有限。又 Ginibre 及内部旋转给 $T(x)\ge G_0(x)/2$。

对有限盒中心磁化 $m_\Lambda$ 直接微分，得
$$
           \partial_\lambda\log m_\Lambda
                 =\frac2{m_\Lambda}\sum_{i\in\Lambda}
                                \operatorname{Cov}(X_0,X_i^2).
$$
每个加项非负，且 $m_\Lambda>0$。在 $\lambda\in[0,1]$ 用 (3)、(4)，沿任意固定有限批第一坐标正向边取自由极限，再穷尽全部这些边，有
$$
 \begin{aligned}
 \liminf_{\Lambda}\partial_\lambda\log m_\Lambda
    &\ge c\sum_{i\in\mathbb Z^3}|T(i+e_1)-T(i)|\\
    &\ge c\sum_{w\in\mathbb Z^2}
                            \big[T((0,w))-m^2\big]\\
    &\ge c\sum_{w\in\mathbb Z^2}
                      \big[G_0((0,w))/2-m^2\big]_+ .                 \tag{5}
 \end{aligned}
$$
中间一步只沿每条从 $(0,w)$ 出发的正半射线望远镜求和。第一步的有限图两点磁化可不相同，取极限后它们都等于 $m$，恰好消去分母。下文只对有限图导数用 Fatou，无需断言 $\lambda$ 导数可逐点交换极限。

若 $m$ 小，取 $R=\lfloor c_* m^{-2/p}\rfloor$，$c_*$ 充分小。(5) 在 $|w|\le R$ 就给
$$
      \liminf_{\Lambda}\partial_\lambda\log m_\Lambda
                        \gtrsim m^2 R^2\gtrsim m^{-\gamma},
                            \qquad \gamma=4/p-2>0 .
$$
给定 $\lambda_1\le1$，若 $m(h,\lambda_1)$ 仍小，整段 $[0,\lambda_1]$ 上同样成立。对 $m_\Lambda^\gamma$ 的非负导数积分，再用 Fatou 得
$$
          m(h,\lambda_1)^\gamma-m(h,0)^\gamma\gtrsim \lambda_1 .
$$
若右端点磁化已不小，直接用常数下界。送 $h\downarrow0$ 并用随 $\lambda$ 的单调性，证明 (1)。

## 在 W 下按原磁化单位积分

令 $\Delta$ 为 $a_s$ 的衰减指数。由[普通核正规变化](../normalization.md)，$\Delta<1$，在 $|w|\le r$ 有 $G_0((0,w))\gtrsim g_r$。由 (5)，当 $m\le c_* a_r$ 且 $c_*$ 固定充分小时，
$$
              \liminf_{\Lambda}\partial_\lambda\log m_\Lambda
                         \gtrsim r^2 g_r .
$$
因 $a_{2r}/a_r$ 有正下界，在任意 $0<h\le1$ 下，$\lambda\in[0,1]$ 中 $c_*a_{2r}\le m(h,\lambda)\le c_*a_r$ 的区间长度至多 $C/(r^2g_r)$。在区间任意两端点之间对有限图对数导数积分，再取 Fatou 即可。以 $r=2^j s$、$j\ge0$ 求和，由 $2-2\Delta>0$ 及正规变化，$m(h,\lambda)\le c_* a_s$ 的总长度至多 $C'/(s^2 g_s)$，一致于 $h$。取稍大的常数再撤场即得带常数剂量的 (2)。最后将 $s$ 换成固定充分大倍数吸收剂量常数，$a_s$ 只变固定倍。证毕。
