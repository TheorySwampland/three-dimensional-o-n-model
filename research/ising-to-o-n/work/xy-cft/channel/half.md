# 给定整个过去后的真角密度与高频尾

**研究推导，待复核。** 采用[同场镜像重叠](overlap.md)的三维 $\beta_\chi$ 自由 XY 和非零全格距前提，仍记 $B_R=R^3a_R^2$。以 $\vartheta$ 表一张通过整格点的坐标平面反射，$\mathcal A$ 为该面及其全部过去的真自旋。$D$ 是未来侧一枚 $O(R)$ 盒中的任意点集，距该面至少 $uR$，$0<u\le1$，并要求 $D$ 及镜像在同一固定倍数的盒中。按 $p_i\le T/B_R$ 独立选入 $M$，给出 $M$ 和所取全部真角。在给定 $\mathcal A$ 后，记真角相对于乘积 Haar 的密度为 $f_{M,\mathcal A}$。用 $\nu_p$ 表掩膜加独立 Haar 的联合参考，下文 $f$ 同时包含掩膜变量。

## 一整侧资料

任取 $2\Delta<b<3/2$。对任意固定 $T>0$，
$$
 \boxed{\qquad
    \log\mathbb E_{\mathcal A}\int f^2\,d\nu_p
                             \le C_T(1+u^{1-b}).
 \qquad}                                                           \tag{1}
$$
更一般地，对任意固定 $q\ge2$，
$$
 \mathbb E_{\mathcal A}\left[
       \left(\int f^q\,d\nu_p\right)^{2/q}
      +\left(\int f^{-q}\,d\nu_p\right)^{1/q}\right]
                   \le \exp\big[C_{q,T}(1+u^{1-b})\big] .           \tag{2}
$$
固定正 $u$，在 $M$ 上的任一格只保留频率 $0,1,-1$，相应的乘积正交投影为 $\Pi_1$。对某个 $\epsilon>0$ 有
$$
        \boxed{\qquad
         \mathbb E_{\mathcal A}\int |f-\Pi_1 f|^2\,d\nu_p
                                  \le C_{T,u} R^{-\epsilon}.
        \qquad}                                                     \tag{3}
$$
(3) 按各格的频率截断，保留一切阶数的不同格点乘积。整个证明都允许在 $\mathcal A$ 的子事件域上再作条件平均。这里没有将两侧不同的外部资料同时给定。

## 两个相同的报告位置

置 $\psi_i=\theta_i-\theta_{\vartheta i}$，$\delta_i$ 表 $\psi_i=0$ 的单位点质量，归一 Haar 作参考。令
$$
    Z(M)=\left\langle\prod_{i\in M}\delta_i\right\rangle,
       \qquad
    Z(p)=\mathbb E_M Z(M)
        =\left\langle\prod_{i\in D}(1+p_i(\delta_i-1))\right\rangle .
$$
给定整格面时两侧独立同律，故由反射和 Parseval，
$$
      Z(M)=\mathbb E_{\mathcal A}\int f_{M,\mathcal A}^2\,d\theta_M
        =\sum_{m\in\mathbb Z^M}
                    \left\langle e^{\mathrm i\sum m_i\psi_i}\right\rangle .
                                                                    \tag{4}
$$
可先在有反射对称的自由耗尽盒上做。对固定未来点表，有限过去的条件预测在给出整格切面后只读切面。传到无限体积时可用[反射点表的条件预测](../separated/plane.md#格点条件预测的全部分离差分)或[过去与未来的分隔](../../ising-ii/plane.md)，固定支撑的 Fourier 和由[邻强给出的绝对收敛](angle.md#全部非零角荷)控制。$Z(p)$ 作为各 $p_i$ 的多重仿射式，幂系数非负，每个单项式只保留其支持上处处非零的整荷。

逐点在上述乘积中把一项换成 $e^{C p_i\cos\psi_i}$。其余尚未处理的项保留原来的非负混合，即普通边图或把对应镜像两点合并成一点。已经处理的是新增铁磁边。给定这些选择，当前点及其镜像没有被合并，当前点的总邻强仍有界。令 $m_i=\langle\cos\psi_i\rangle$ 取在这张图上，有 $0\le m_i\le1-c$。把镜点作为固定正向的幽灵点，由[同号矩](../../large-charge/ghost.md)得 $\langle e^{\mathrm i n\psi_i}\rangle\le m_i^{|n|}$。故
$$
         \langle\delta_i-1\rangle\le C m_i,\qquad
          1+C p_i m_i\le\left\langle e^{C p_i\cos\psi_i}\right\rangle .
$$
于是 $Z(p)\le\langle e^{C\sum_i p_i\cos\psi_i}\rangle$。镜像交换矩阵配逐点非负权 $B_Rp_i/T\le1$ 的算子范数至多一，原期望沿法向求和至多 $C T u^{1-b}$。由[正剂量的增压 (1)](overlap.md#一般非负权)即得 (1)。

给定 $\mathcal A$ 和其余报告后，每一枚真角的条件密度仍相对于 Haar 有固定正的上下界，因它是单点 Gibbs 密度的条件平均。故[连续答案的擦除比较](angle.md#从平方积分到正负矩)在每份 $\mathcal A$ 上都可使用。以 $C_q p$ 增剂，(2) 中两项各至多为 $\int f^2\,d\nu_{C_q p}$。对 $\mathcal A$ 积分，复用 (1)。若 $C_q p$ 有坐标超过一，只涉及有界的 $R$，可直接用有限能量。

## 高频只需控制孤立的一枚镜像对

固定 $i$，另取独立选点的其余掩膜 $N=M\setminus\{i\}$。在把 $j,\vartheta j$ 对每个 $j\in N$ 合并的图上记 $m_i(N)=\langle\cos\psi_i\rangle_N$。由 (4) 和上面的同号比较，
$$
 \begin{split}
    \mathbb E_{\mathcal A}\int |f-\Pi_1 f|^2\,d\nu_p
     &\le \sum_i p_i\mathbb E_N Z(N)
                       \sum_{|n|\ge2}\langle e^{\mathrm i n\psi_i}\rangle_N\\
     &\le C\sum_i p_i\mathbb E_N[Z(N)m_i(N)^2] .                     \tag{5}
 \end{split}
$$
第一行按至少一格出现高频取并界。整张图的非负系数还给
$$
      2\sum_i p_i\mathbb E_N[Z(N)m_i(N)]
             \le\sum_i p_i\partial_{p_i}Z(p)\le Z(2p).
                                                                    \tag{6}
$$
确实偏导只要求 $i$ 的频率非零，保留 $\pm1$ 两项即可。最后逐个单项式用 $k\le 2^k$。取 $R$ 足够大使 $2p_i\le1$。

令 $d\ge1$，$4d+4<uR$。若 $i$ 距全部 $N$ 的最大范数距离至少 $2d+2$，则以 $i,\vartheta i$ 为心的半径 $d$ 小盒都完整，且其外邻层也没有合并点。用 Ginibre 把两小盒之外的全部点再锁为共同方向，给定该方向后两盒独立。因此
$$
                             m_i(N)\le W_d^2 ,
$$
$W_d$ 是正钉扎盒的中心磁化。在 (5) 的孤立部分用 (6)，总费用至多 $C W_d^2 Z(2p)$。其余部分必有 $j\in N$ 距 $i$ 至多 $2d+2$。固定这样的 $j$，有 $Z(N)\le C Z(N\setminus\{j\})$，由合并前 $\psi_j$ 的条件密度上界。对其余点平均不超过 $C Z(p)$。所以
$$
       \mathbb E_{\mathcal A}\int |f-\Pi_1 f|^2\,d\nu_p
                   \le C_T Z(2p)\left[W_d^2+R^3d^3/B_R^2\right].
                                                                    \tag{7}
$$
由[一臂软上界](../charge/soft.md#一臂与软场)及 $T_d\le C d$，对 $0<\xi<\Delta-\theta$ 有 $W_d\le C d^{-\xi}$，其中 $\theta<1/2$。取 $d=\lfloor R^\eta\rfloor$，$0<3\eta<3-4\Delta$，由 (1)、(7) 得 (3)。若只求趋零，先固定 $d$ 再增大，只需 $W_d\to0$。

上述估计中，(1) 对趋近切面的代价只进入对数。(7) 的平方误差含的是 $Z(2p)$ 本身，因此直接的小量结论要求间隔足够大。
