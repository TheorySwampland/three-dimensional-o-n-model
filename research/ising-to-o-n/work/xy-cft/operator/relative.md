# 从一次小压强开始的正场对数长度

**研究推导，待复核。** 三维临界自由 XY，$\beta_\chi$。不假设 W。记[齐次压强](pressure.md)中的 $\epsilon$ 为 $\sigma$，相应二荷盒和纪录集为 $\mathcal E_\sigma$。以下可取任何 $0<\sigma<1$，不要求这些纪录有正下密度。$s_i=2^i$，$a_s^2=g_s$、$b_s,d_s,H_s$ 沿用该文记法。记
$$
    U(h)=\langle\cos2\theta_0\rangle_h,\qquad
         M(h)=\langle\cos\theta_0\rangle_h .
$$
对 $i\in\mathcal E_\sigma$ 和固定的 $0<\epsilon_-<\epsilon_*<1$，定义 $h_i^\pm$ 使
$$
              M(h_i^+)=\epsilon_* a_{s_i},\qquad
              M(h_i^-)=\epsilon_- a_{s_i}.
$$
取 $\epsilon_*$ 充分小，使[正场磁矩 (2)](envelope.md)、[整行指数尾 (1)](absorb.md)均能在这些上端用，且 $h_i^+\le H_{s_i}$。后两项用[单根纪录](../twoleg/density.md#结论)及[磁窗方差](pressure.md#在磁化的固定倍率上收取对数长度)。再取 $\epsilon_-$ 充分小使 $U(h_i^-)\le U(h_i^+)/2$。这些条件在全部充分大的纪录上成立，有限多项可单独处理。

## 结论

固定 $A,B\ge1$。设 $i\in\mathcal E_\sigma$ 满足
$$
     h_i^+\ge H_{s_i}/A,\qquad \mathcal T_{s_i}\le B.                \tag{1}
$$
则任一 $n\ge i$ 都有
$$
 \boxed{\quad
    \sum_{\substack{i\le j\le n\\j\in\mathcal E_\sigma}}
       \log_2\frac{h_j^+}{h_j^-}
                 \le C_\sigma(n-i)+C_{\sigma,A,B}.
 \quad}                                                            \tag{2}
$$
重要的是乘在长度上的常数与 $A,B$ 无关。此前[从第一格开始的预算](pressure.md#在磁化的固定倍率上收取对数长度)只给 $O(n+1)$。为从任意已有的好尺度出发，下面用真二荷取代全部尺度的普通磁化上界。

## 二荷盒和的相对严格幂

对任意 $i\in\mathcal E_\sigma$、$R\ge s=s_i$，有仅依赖模型和 $\sigma$ 的 $\kappa>0$ 使
$$
       Y_R/Y_s\lesssim (R/s)^{1-2\kappa},\qquad
             b_R/b_s\lesssim (s/R)^{1+\kappa}.                     \tag{3}
$$
先取 $j\ge i$ 也在 $\mathcal E_\sigma$，$R=s_j$。则 $X_R\asymp R^3g_R,\ Y_R\asymp R^3 b_R^2$，起点同理。且 $d_R\lesssim d_s$，由[两历史比 (2)](../drift/ratio.md#任意前两尺度的单向界)在两个纪录处使用，历史指数取二。用[磁谱和二荷增长 (5)](../../large-charge/chargedrop.md#同时控制两个增长量)取 $\gamma=\sigma$，对某固定 $\alpha>0$ 有
$$
   \frac{X_R}{X_s}
      \lesssim (R/s)^2
          \left(\frac{Y_R}{Y_s}(s/R)^\sigma\right)^{-\alpha}.
$$
因此
$$
      \frac{Y_R}{Y_s}\lesssim
            (s/R)^3 (X_R/X_s)^2
       \lesssim (R/s)^{1+2\alpha\sigma} (Y_R/Y_s)^{-2\alpha}.
$$
取 $1-2\kappa=(1+2\alpha\sigma)/(1+2\alpha)$，严格大于 $\sigma$ 而小于一。一般 $j$ 在最后一个纪录之后至多以相应的 $\sigma$ 次幂从该纪录增长。任意整数 $R$ 用上方二进半径即可。由 $b_R^2\lesssim Y_R/R^3$ 及起点的下界得到 (3) 第二式。

## 真二荷的局部压强

固定
$$
     \max\{1+\kappa,(3-\sigma)/2\}<\rho<3/2,\qquad
          B(R)=\max_{1\le l\le R}(l/R)^\rho b_l.
$$
由 (3) 及 $s$ 的纪录历史，
$$
                 B(R)\lesssim b_s(s/R)^{1+\kappa}\qquad(R\ge s).
                                                                    \tag{4}
$$
不要求 $R$ 自己合格。任一 $R\ge1$ 的有限自由子图或全格零场自由态，有
$$
    \log\mathbb E_0\exp\left(
             \frac{c_\rho}{R^3 B(R)}
                      \sum_{x\in Q_R}\cos2\theta_x\right)\lesssim1.   \tag{5}
$$
在[纯二荷一盒真指数矩](../../non-gaussianity/radiallaw/charge.md)中，单盒结论写在 $B(R)\lesssim b_R$ 下。这里只需以 $B(R)$ 自身作单位，说明为什么可去掉该前提。

* 仍取该文的 $D(l)$、$B(l)$ 和逐端权 $W(P)$。零场初值由[首个倍增距离 (1)](../../non-gaussianity/twoplane/envelope.md#分离多点)给出，右边正是 $W(P)$ 的常数倍。全格自由态版本用同一逐端递推，参见[一般分量的逐腿权 (2)](../../large-charge/tensorhardy.md#结论)。只对固定有限个位置先取穷竭。辅助偶极、三端退两端均在原来的 $B(l)$ 上计算，孤立双荷在倾斜后也只付 $B(R)$。
* 对每枚新双荷，权改取 $c/(R^3 B(R))$。该文 (8) 中若新位置到最近旧中心的截断距离为 $d$，一份旧权放大至多 $(R/d)^\rho$，新权至多 $B(R)(R/d)^\rho$。故插入求和只需 $2\rho<3$。其余固定阶交换和连续估计 (3)–(7) 及首次到达论证都不比较 $B(R)$ 与 $b_R$。因此得到 (5)。有限自由子图可由非负 Fourier 展开和 Ginibre 用全格上盖。

写 $U^+_{5R}$ 为 $Q_{5R}$ 外全正时中心的二荷磁化。由[硬外表的密度界](../../large-charge/pinnedcharge.md#正边界)，在 $Q_{4R}$ 外新固定一层全正时，$Q_R$ 上相对自由图的密度至多 $e^{C\mathcal T_R}$。该处只用[全对齐比较](../../ising-ii/annulus/twist.md)和标准柱的六面压缩。也可在全格固定 $Q_{4R}$ 外全部角，取硬场前用[正背景混合压强 (2)](../risk/background.md)直接对 $Q_R$ 相对全格零场取比。对 $x\in Q_R$，有 $Q_{4R}\subset x+Q_{5R}$，故更靠近 $x$ 的边界给 $\cos2\theta_x$ 的均值至少 $U^+_{5R}$。对 (5) 的指数在钉扎态用 Jensen，得到
$$
                 U^+_{5R}\lesssim (1+\mathcal T_R) B(R).           \tag{6}
$$
这里曲率只付一次，所用上包络允许包含比 $R$ 远小的早期峰值。

## 从起点的化学势传到较大半径

在满足 (1) 的 $s$，由[空盒命中 (2)](absorb.md#一次尺度的结论)在 $h_i^+$ 使用，
$$
                  g_{\beta_\chi}(c_A/s)\lesssim s^{-3},
$$
其中 $c_A>0$ 可依赖 $\sigma,A$。由[化学势倍增](../../continuity/cumulant.md)，$g_\beta(2\mu)\ge4g_\beta(\mu)$，故对 $0\le\mu\le c_A/s$ 有 $g_{\beta_\chi}(\mu)\lesssim_A \mu^2/s$。于是全部二进 $R\ge s$ 上
$$
                     \mathcal T_R\lesssim_{A,B} R/s .               \tag{7}
$$
确实在[虚角的长柱和短柱](cylinder.md#虚角的长柱和短柱)取 $\mu=K/R$，$K$ 为足够大固定常数。当 $R\ge K s/c_A$ 且 $R\ge8s$ 时，
$$
             \mathcal T_R\le C K^{-1}\mathcal T_{R/8}
                                      +C_A K R/s .
$$
取 $K$ 使首项系数至多一。初始固定段的 $R\ge2s$ 用一次分片从 $s$ 上盖，因 $2R+2>4s$ 已够把另一端置于四倍盒外。再对二进档归纳即可。由 (4)、(6)、(7) 得
$$
                     U^+_{5R}\lesssim_{A,B} b_s (s/R)^\kappa .
                                                                    \tag{8}
$$

## 从一次较低磁化反读场强

令 $j\ge i$ 为任一纪录，$r=s_j$，$h=h_j^-$。由[正场定标](envelope.md)有 $U(h)\gtrsim b_r$。取任意二进 $R\ge r$。把齐次场分为 $Q_{5R}$ 外部和内部。用[指定两场端](../amplitude/face.md#通过一个中间端换位)的 $U(h)=B_0^h(h,h)$，将两端都在外面的部分逐路撤掉内部场再加硬外端。其余至少一端在内，由 $2B_0^h(h,y)=P_0(y)=\langle\sin 2\theta_0\sin\theta_y\rangle_h$ 得
$$
        U(h)\le U^+_{5R}+ h\sum_{y\in Q_{5R}}P_0(y)
                  \lesssim U^+_{5R} + C h M(h) R^3 b_r .            \tag{9}
$$
确实 $P_0(y)\le\langle z_0^2\bar z_y\rangle_h$，在近区用[带一枚场腿的上盖 (2)](envelope.md#结论)，即 $C M(h)b_r (r/(1\vee|y|))^\rho$，远区至多 $C M(h)b_r$。若 $y=0$ 可直接用 $P_0(0)\le M(h)$。这里 $0<\rho<3$ 保证求和。

由 $Y_r\ge Y_s$ 和两端的纪录性，$b_r\gtrsim b_s(s/r)^{3/2}$。在 (8) 取
$$
        R/s=2^{\lceil C_{\sigma,A,B}+(2/\kappa)(j-i)\rceil},
$$
其中加性常数充分大，使 $U^+_{5R}\le U(h)/2$。由 (9)，$h_j^-\gtrsim [a_r R^3]^{-1}$。又 $h_i^+\le H_s$，所以
$$
             \log_2(h_i^+/h_j^-)\le (6/\kappa)(j-i)+C_{\sigma,A,B}.
$$
对于给定 $n$，只需取 $j$ 为不超过 $n$ 的最后一个纪录。按[固定倍率上的重叠数](pressure.md#在磁化的固定倍率上收取对数长度)，各 $[h_l^-,h_l^+]$ 的重叠数一致有界，仅依赖固定的磁化倍率和轴值下降。它们都在 $[h_j^-,h_i^+]$ 内，故得 (2)。

若 $i$ 是有界小半径，所需预算可直接由[从第一格起的证明](pressure.md#在磁化的固定倍率上收取对数长度)给出，常数项另加 $O(i+1)$。这里没有假设整个 $[i,n]$ 都有纪录。
