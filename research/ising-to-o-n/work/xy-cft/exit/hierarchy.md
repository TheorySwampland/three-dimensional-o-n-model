# 几何尺度链的磁场重叠

**研究推导，待复核。** 取三维自由 XY 的一份非高斯伸缩协变磁场极限，二点无接触，为 $c|x-y|^{-q}$，$1<q=2\Delta<3/2$。用[固定幂增压](../coboundary/power.md)。本页不要求全格距极限，但严格的 $q<3/2$ 是前提。与[单盒镜像重叠](../channel/overlap.md)相比，允许一条任意长的几何尺度链同时加权，中心可以随意移动，盒可以嵌套。

## 结论

取 $L$ 个长度 $1\le R_1<\cdots<R_L$，相邻比至少 $b>1$。每级在边长 $C R_j$ 的立方体内取一批实标量磁窗，测量两分量，窗支撑直径及上确界至多 $C$，每个单位球相碰的窗数至多 $C$。此项逐级要求，允许不同级重复使用同一枚窗。记
$$
      X_{ji}=\Phi(f_{ji}),\qquad
      U_{ji}=R_j^{-(3-q)/2} X_{ji},\qquad U=(U_{ji}) .
$$
向量的实内积同时求和所有级、各窗及颜色。$U'$ 是另一份**独立的**同律向量，仍在各级共用一份场。则对任意固定 $A<\infty$，
$$
        \boxed{\qquad
         \log\mathbb E\exp\big(A|\langle U,U'\rangle|\big)
                                \le C_A L .
        \qquad}                                                    \tag{1}
$$
每级在内积中另乘任意绝对值不超过一的系数也成立。因而给整条链的各项加独立标准高斯后，其联合律对纯高斯参考的二阶密度矩至多 $e^{C L}$，允许任一固定倍的信号。以下证明还给
$$
       \boxed{\qquad
           \log\mathbb E\exp(A\,\|C_0 U\|^2)\le C_A L ,
           \qquad
           C_0=\mathbb E U^1(U^1)^\top ,
              \qquad}                                              \tag{2}
$$
其中 $C_0$ 是第一分量协方差矩阵，在两个颜色上同样作用。即使 $\mathbb E\|U\|^2$ 远大于 $L$，(2) 仍成立。

所有窗口可先取非负。对 (1) 的带符号版本及 (2)，按磁窗矩的逐分量非负与 Wick 上界，在各阶都可换成 $|f_{ji}|$ 或相同支撑上界的正窗。矩阵元取模后也有相同支配。每个固定有限表的一切二次式具有任意指数矩，由上述固定幂增压的单窗结论及 Hölder。故正负号两次指数展开都合法。

## 一个线性增压估计

记 $d_j$ 为级 $j$ 的坐标向量，在该级每个位置都取 $R_j^{-3/2}$、其余为零，$F_j=d_j^\top U^1$。它对应一个上确界至多 $C R_j^{\Delta-3}$ 的非负窗。故对任意 $\delta>0$ 有
$$
        \log\mathbb E e^{t F_j}\le C_\delta+\delta t^2 .
$$
并且
$$
       0\le\mathbb E F_iF_j
                      \le C(\min(R_i,R_j)/\max(R_i,R_j))^{q/2},
                                                                    \tag{3}
$$
因为对固定一端，将核 $|x-y|^{-q}$ 在较大支撑内积分最多给 $C R_{\rm max}^{3-q}$。对多个这样的窗口有
$$
        \log\mathbb E \exp\left(\sum_j t_j F_j\right)
           \le \sum_j\log\mathbb E e^{|t_j| F_j}
                     +\sum_{i<j}|t_i t_j|\,\mathbb E F_iF_j .       \tag{4}
$$
先用矩的非负性取绝对系数。在正场上沿整条源路乘共同系数 $s\in[0,1]$。增压导数由横向 Ward 求和给各对窗口的同背景横向二点乘 $s |t_i t_j|$ 的总和。对角对只保留本窗的源，交叉对删去所有源，由[正背景的横向单调](../coboundary/power.md#固定倍率取任意有限层)得到上界。对 $s$ 积分即得 (4)。这一步可先在原格上做，再用固定窗指数矩收敛。无需把主窗口放到不同的空间区域。

将级号按模 $m$ 的余数分组，对各组用 Hölder，各组的指数系数乘 $m$。同一组内 (3) 的非对角行和至多 $C b^{-mq/2}$，所以 (4) 中的交叉项总共至多 $C m b^{-mq/2}\sum t_j^2$。先取足够大的 $m$ 再取单窗的 $\delta$ 足够小，得到对任意 $\epsilon_0>0$，
$$
       \log\mathbb E\exp\left(\sum_j t_j F_j\right)
                        \le C_{\epsilon_0}L+\epsilon_0\sum_j t_j^2 .
$$
给各 $t_j$ 独立高斯分布，先取 $\epsilon_0$ 足够小再积分，遂有
$$
                    \log\mathbb E e^{A\sum_j F_j^2}\le C_A L       \tag{5}
$$
对任意固定 $A$ 成立。

## 协方差矩阵的近远两部分

在第 $i,j$ 级的矩形块上，设 $R=\max(R_i,R_j)$，$r=\min(R_i,R_j)$。核上界为
$$
       C(rR)^{-(3-q)/2}(1+|x-y|)^{-q}
$$
乘固定常数，$x,y$ 为各窗中心。按 $|x-y|\le\delta R$ 和补集分成非负对称矩阵 $K$ 与 $D_0$。当 $\delta R<1$ 时把整个块放入 $D_0$。$K$ 的矩形块满足
$$
        \|K_{ij}\|_{\rm HS}^2
           \le C(rR)^{-(3-q)}r^3(\delta R)^{3-2q}
           = C (r/R)^q\delta^{3-2q}.                               \tag{6}
$$
同样估计整个块可去掉 $\delta$ 因子，因大支撑移到小端附近最多给 $C R^{3-2q}$。故
$$
       \operatorname{tr} C_0^2\le C L,\qquad
       \|C_0\|_{\rm op}\le C,\qquad
                       \|K\|_{\rm op}\le C\delta^{3/2-q},
$$
算子界按块范数的几何级数行和。远端逐项有
$$
        0\le (D_0)_{ij}
              \le C\delta^{-q}(r/R)^{q/2}d_i d_j^\top              \tag{7}
$$
只取对应两级的行列。因 $\|d_i\|\le C$，右侧分块上盖矩阵 $D_1$ 对任意实数向量 $v$ 满足
$$
                    \|D_1 v\|^2\le C_\delta\sum_i (d_i^\top v)^2 .
$$
这是几何级数矩阵在 $\ell^2$ 上的有界性。逐项上盖 (7) 本身不表示二次型序。对 $\mathbb E\exp(A\|D_0 U^1\|^2)$，先用矩的逐分量非负性把每个矩阵元换成 $D_1$，再用 (5)，便有 $e^{C_A L}$ 的界。

另一方面按[零场 Wick 配对](../../os/field.md)，$\mathbb E\exp(A\|K U^1\|^2)$ 至多为相同协方差的中心高斯向量的同一量，因为 $K^\top K$ 逐项非负。高斯协方差 $K C_0 K$ 的迹至多 $C L$，算子范数由 (6) 可以任意小，故固定 $A$ 后选 $\delta$ 充分小，高斯行列式的对数至多 $C_A L$。结合两部分的平方和上界及两个颜色的 Hölder 得 (2)。此处是使用 $q<3/2$ 的地方。

## 一次配对和一条迹递推

置 $V=(U,U')$，$M=\operatorname{diag}(C_0,C_0)$，$J$ 交换两份副本。令
$$
      O=\tfrac12\sum_{i,j}J_{ij} V_i\cdot V_j,\qquad
      P(t)=\log\mathbb E e^{tO},\qquad
      C_t=\mathbb E_t V^1(V^1)^\top
$$
其中 $\mathbb E_t$ 按 $e^{tO}$ 增权后归一。对任意 $t\ge0$ 逐项有
$$
                        C_t\le M+t M J C_t .                         \tag{8}
$$
这是[首次使用新增边](../channel/overlap.md#第一次用新增边)在磁窗上的版本。为避免向连续场传递二次倾斜时预先假设指数矩收敛，以下直接按矩系数证明。

写 $Z_i=V_i^1+\mathrm i V_i^2$，则 $O=\tfrac12\sum J_{ab} Z_a\overline Z_b$。按[指定端头的配对](../../large-charge/feedback.md#一个指定端头的配对)，对 $Z_i\overline Z_j O^k$ 从 $Z_i$ 配到 $\overline Z_j$ 或某一个 $\overline Z_b$。端点位于非负磁窗中，允许逐项积分。两份场是零场无连接的两个图。每个固定阶不等式都可在未加二次项时送格距极限。因 $\mathbb E Z_i\overline Z_j=2M_{ij}$，有
$$
     \mathbb E Z_i\overline Z_j O^k
      \le 2 M_{ij}\mathbb E O^k
        +k\sum_{a,b} M_{ib}J_{ba}
                  \mathbb E[Z_a\overline Z_j O^{k-1}].
$$
逐项乘 $t^k/k!$ 再求和即得 (8)。同一配对的非负性还给 $C_t$ 逐项非负。

取 $D_t=\operatorname{tr}(M C_t)$。用 (8) 两次，$JMJ=M$，$\operatorname{tr}(JM)=0$，得
$$
 \begin{split}
       0\le P'(t)=\operatorname{tr}(J C_t)&\le tD_t,\\
              D_t&\le C L+t\operatorname{tr}(M^2 J C_t)
                      \le C L+\tfrac t2\mathbb E_t\|M V\|^2 .
 \end{split}                                                       \tag{9}
$$
最后一步用 $J\le I$ 的二次型序及 $JM=MJ$，故 $M^2J\le M^2$，而 $C_t$ 半正定。按 (2) 和相对熵的基本不等式，
$$
       A\mathbb E_t\|M V\|^2\le C_A L+tP'(t)-P(t)
                                     \le C_A L+t^2D_t .
$$
对 $0\le t\le T$ 先取 $A>1+T^3$，代回 (9) 后末项可以吸收，遂有 $D_t\le C_T L$，$P(t)\le C_T L t^2$。$O$ 对称，故得 (1)。这一闭合只用未增边的协方差谱及磁增压，没有在许多不同尺度上寻找同一个 Perron 向量。

## 高斯读数

若 $Z$ 独立标准高斯，$f$ 为 $U+Z$ 相对于标准高斯的密度，则
$$
              \int f^2d\gamma=\mathbb E e^{\langle U,U'\rangle}
                                                      \le e^{C L}.
$$
任意固定 $p\ge2$ 的密度矩也满足 $\log\int f^p d\gamma\le C_p L$。取整数上界，展开相应份数的独立样本，按 Hölder 将所有两两重叠分别用 (1) 即得。使用同一个窗标签时不同级的观测噪声在此段是独立的。实际布朗观测的相关噪声须另外取联合高斯变换。
