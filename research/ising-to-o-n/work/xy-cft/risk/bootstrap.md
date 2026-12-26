# 反复使用块差观测的熵界

三维最近邻自由 XY 取 $\beta_\chi$。下面把[两侧高频预测](../channel/alias.md)中的虚拟观测反复用到上一步的二阶界。把单个尺度的读数强度、原格磁二点的上幂和附加资料的信息量作为三个不同参数。以下为研究推导，待复核。

## 参数

$H$ 为格边与 $L$ 同阶的长方体或固定比例立方壳中的原格真表，$N=|H|\asymp L^3$。假设
$$
 \begin{gathered}
       G(i,j)=\mathbb E(s_i\cdot s_j)\le C(1+|i-j|)^{-2b},
                      \quad 1/2<b<3/4,\\
       I(E:H)\le C L^a,\quad 0\le a<3,\qquad
       0<\lambda\le C L^{q-3},\quad 1\le q<3/2 .
 \end{gathered}                                                       \tag{1}
$$
$E$ 为附加资料。第一项的某个 $b>1/2$ 由[无条件磁幂](../../large-charge/magneticpower.md)已得，在非零全格距磁极限下可取任意 $b<\Delta$ 且 $b>1/2$。

令 $Y$ 为逐点独立报告，给定真表后独立于 $E$。要求对每个点有一致有界、维数固定、Haar 均值零的函数 $F_i$，使任意单点先验 $\rho$ 下报告对参考的相对熵至多
$$
                  C(\lambda|\rho F_i|^2+\lambda^2).                 \tag{2}
$$
这是[单点条件](../channel/alias.md#报告和附加记录)，包括独立高斯、稀疏一位及其公开混合。给定先验真表和各点轴向后再独立以 $O(\lambda)$ 概率读真号，也在此列。

若
$$
 \boxed{\quad q<\min\left\{\frac{3(3-a)}5,\,
                          \frac{9(1+b)}{8+3b}\right\},\quad}          \tag{3}
$$
则存在 $\eta>0$，使任意逐点模至多一、没有第 $0,\pm1,\pm2$ 次谐波的 $D_i$ 满足
$$
        \lambda\sum_{i\in H}\mathbb E
                  \left(|\widehat{D_i(s_i)}|^2+|\widehat s_i|^4\right)
                                     \le C L^{-\eta},               \tag{4}
$$
帽号表示给定 $E,Y$ 的预测。结论仍可逐点只用这些资料的一部分。

例如设 $c_L\asymp X_L$，$\lambda=t/c_L$，$1\le t\le L^\xi$，$\xi>0$ 足够小。取有双缓冲的真实两端作 $E$，由[柱曲率的严格上幂](../intersect/stiff.md)和[扭转分片](layer.md#次线性熵)，可用某个固定 $a<1$。因此只要所看尺度有 $X_L\gtrsim L^{9/5}$，无需全列假设即有 (4)。对 $I(E:H)\lesssim1$ 的资料，$X_L\gtrsim L^{30/19}$ 就够，用 $b>1/2$ 的严格性。若另有全格距极限，则 (3) 第二项对 $q=2\Delta$ 自动满足，只需
$$
                          a<3-\tfrac{10}3\Delta .                   \tag{5}
$$
事实上 $2\Delta<9(1+\Delta)/(8+3\Delta)$ 对 $1/2<\Delta<3/4$ 恒成立。由 (5)，$a\le1/2$ 时全部这段 $\Delta$ 可用。关于两端的已知无条件 $a<1$ 不自动给出整个范围的 (5)。

## 任意单点有界函数的迭代

令 $\alpha=b/(1+b)$，写 $\iota=I(E:H)/N$。先暂时允许 $E$ 的信息量任意，不用 (3)。对每个 $\theta<b$、$\theta>0$，任意逐点模至多一、Haar 均值零的 $T_i$ 都有
$$
        N^{-1}\sum_i\mathbb E|\widehat{T_i(s_i)}|^2
                 \le C_\theta\big(L^{-2b}+\iota^\alpha
                                               +\lambda^\theta\big). \tag{6}
$$
用[有限谐波的红外支配](../channel/polynomial.md)和[有界函数的初始预测](../channel/alias.md#任意有界函数的初始预测)。所引估计只用 (1) 的二点界、[弱一臂](location.md)及固定高次尾项的次高斯界。前述初始预测对任何资料 $Z$ 的右端为
$C(L^{-2b}+(I(Z:H)/N)^\alpha)$。给足真表后 (2) 每点代价 $O(\lambda)$，故 $Z=(E,Y)$ 给出 $\theta=\alpha$。

假设 (6) 对某个 $\theta$ 成立。只需处理固定多个频率组成的低次和。具体地，截去 $|k|\ge k_0$ 的尾项，用[白噪声量级的上界 (7)](../channel/alias.md#任意有界函数的初始预测)只需付 $C(\iota+\lambda)$ 的平均平方。$\iota>1$ 时 (6) 平凡，故这项可以吸收。余下先逐个估计共同频率，最后乘各点的有界 Fourier 系数即可。

记 $U_i=(\cos k\theta_i,\sin k\theta_i)$，以 $\theta_i$ 表自旋角。若所用频率的格边 $l$ 块均值的二阶范数至多 $C l^{-d}$，可取 $d=b$。对 $|k|\ge3$ 还可取 $d=3/2$，因为 $G^3$ 可和。$D_l$ 为从边长约 $l$ 的块到其母块的均值差。取独立标准高斯 $W$，令
$$
                     Z=l^{-1}D_l U+W .
$$
同[一次虚拟观测 (9)](../channel/alias.md#给每个高次谐波另读一份块差)，
$$
 \begin{aligned}
     \mathbb E\|D_l\widehat U\|^2
           &\le C l^2 [I(E:H)+I(Z:Y)],\\
     I(Z:Y)&\le C N\lambda^2+
          C\lambda\sum_i\mathbb E|\mathbb E[F_i\mid Z,Y]|^2 .
 \end{aligned}
$$
第二式按任意顺序给出报告，用 (2) 并增到完整预测。关键是此时 (6) 的附加资料可以只取 $Z$，其信息量除以 $N$ 后至多 $C l^{-2-2d}$。故
$$
       N^{-1}\mathbb E\|D_l\widehat U\|^2
               \le C_\theta [A_\theta l^2
                             +\lambda l^{2-(2+2d)\alpha}],\qquad
       A_\theta=\iota+\lambda L^{-2b}+\lambda^{1+\theta}.           \tag{7}
$$
此时没有再为全部 $Y$ 付一次 $N\lambda$。

取 $d=b$，分层相加时还可对每层只付 $C l^{-2b}$，并加上最粗层的 $C L^{-2b}$。按 $A_\theta l^2=l^{-2b}$ 及 $\lambda l^{2-2b}=l^{-2b}$ 分别求和，得
$$
         N^{-1}\mathbb E\|\widehat U\|^2
                   \le C_\theta (L^{-2b}+A_\theta^\alpha+\lambda^b).
$$
按 $\lambda$ 与 $L^{-2}$ 的大小比较，$\lambda L^{-2b}\le\lambda^{1+\theta}+L^{-2-2b}$。故 (6) 中指数可从 $\theta$ 提到 $\alpha(1+\theta)$。从 $\alpha$ 出发，反复应用的指数严格上升到 $b$，证明 (6)。

## 高频与四次项

在 $d=3/2$ 时，对 $l\le l_*$ 用 (7)，以上只用粗块二阶。得
$$
    N^{-1}\mathbb E\|\widehat U\|^2\le
       C_\theta\big[l_*^{-3}+A_\theta l_*^2+
                 \lambda\log(2L)\,l_*^{(2-5\alpha)_+}\big].
$$
令 $l_*$ 为与 $L^{q/3+\epsilon}$ 同阶的二进数。乘以 $N\lambda$。先在 $\epsilon=0$、$\theta=b$ 检查除第一项外的幂，所需为
$$
       5q/3<3-a,\qquad
       5q/3<(3-q)(1+b),\qquad
       2q+\tfrac q3(2-5\alpha)_+<3 .
$$
第一项和第二项即 (3)。第三项在 $2-5\alpha>0$ 时化成第二项，否则由 $q<3/2$ 成立。故可取足够小 $\epsilon>0$、$\theta<b$ 充分近，所有项都节省正幂。尾项仍只须 $C(\iota+\lambda)$ 的平均平方。

对一次磁化取 $d=b$。任取 $\alpha<\gamma<1/2$，在点上均匀概率与真实样本的乘积空间中，将每层 (7) 的二范数与足够高固定阶的 $C_k l^{-b}$ 磁块均值界插值到四阶，使二阶的插值权为 $\gamma$。后一个界由实色 Wick 及 (1) 直接得到。按[原格四次和插值](infrared.md#插值)，
$$
         N^{-1}\sum_i\mathbb E|\widehat s_i|^4
                \le C_{\theta,\gamma}
                        (L^{-4b}+A_\theta^{2\alpha}+\lambda^{2\gamma}).
$$
具体地，均方中的 $A_\theta l^2$ 在四范数给 $A_\theta^{\gamma/2} l^{\gamma-b(1-\gamma)}$，可在超过 $l^{-b}$ 后改用后者。其余幂给 $\lambda^{\gamma/2}l^{\gamma-b}$，可以直接求和。因 $2\alpha>3/5$，乘 $N\lambda$ 后前两项由同样的不等式保证，第三项用 $q<3/2$ 并取 $\gamma$ 足够近 $1/2$。这证明 (4)。
