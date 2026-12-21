# 增长精度下的真实报告与匹配高斯几乎完全分离

取三维临界 XY 自由态及半径列，写
$$
       X=X_R,\quad A_R=2+\max_{j\le R}X_j/j^{3/2},\quad
       \Gamma_R=A_R^4\log^{3/2}(2+R).
$$
要求
$$
        X_j/X\le C_0(j/R)^{3/2}\quad(1\le j\le R),\qquad
        H\le R,\qquad \log\Gamma_R=o(\log H),\qquad H\to\infty .
                                                                    \tag{1}
$$
$D$ 为固定有内点的宏观长方体放大 $R$ 倍后的格点，$S=(s_i)_{i\in D}/\sqrt X$，$A=\mathbb E SS^\top$。$P_H$ 是 $\sqrt H S+Z$ 的真实报告律，$Q_H=\mathcal N(0,B)$，$B=I+HA$。$Z$ 为独立标准实高斯。不要求磁场高斯极限，也不用预测差。

## 结论

有确定事件 $E_R$，使得
$$
          \boxed{\quad
             P_H(E_R)\to1,\qquad Q_H(E_R)\le \exp(-H^{2-o(1)}).
                \quad}                                              \tag{2}
$$
特别地，对数似然比在真实报告下以趋一概率至少为 $H^{2-o(1)}$。两律的总变差趋于一，且
$$
           \boxed{\quad D_{\rm KL}(P_H\Vert Q_H)\ge H^{2-o(1)},\qquad
                      \int |\nabla\log(P_H/Q_H)|^2\,dP_H
                                         \ge H^{2-o(1)} .\quad}      \tag{3}
$$
得分用标准化报告坐标。即使盒中所有原始自旋只受 $H/X$ 的趋零观测精度，这里也直接用同协方差的高斯作对照。用[固定精度熵估计](../posterior/entropy.md)需要先固定精度倍率后取极限，(2) 说明在 (1) 的范围内不能互换这两个步骤。

证明把许多局部的旋转等变读数放进同一个向量场。先投掉 $B$ 的最大谱段再做一次变量代换。这样既不需要这些读数独立，也不把整盒最大特征值直接付到每个局部导数上。

## 较小盒子的半径

取 $T\to\infty$ 满足 $\log\Gamma_R=o(\log T)$、$\log T=o(\log H)$。例如 $\log T=\sqrt{\log\Gamma_R\log H}$。取二进半径 $L\asymp R(T/H)^{2/3}$，再在不超过 $L$ 的二进半径中取使 $X_j/j^{1/2}$ 最大的 $\ell$。则
$$
      \ell=L T^{o(1)},\qquad
      H_0=H X_\ell/X=T^{1+o(1)},\qquad
      H_0/\Gamma_\ell=T^{1+o(1)}.
                                                                    \tag{4}
$$
事实上[反射下界 (2)](../../os/reflection.md#核心尺度关系)给
$X_L\sum_{j\le L} jG(je_1)\gtrsim L^2$，而位置比较给该和至多 $C A_R\sqrt L$。故 $X_L\gtrsim L^{3/2}/A_R$。由 $\ell$ 的选择及 $X_\ell\le A_R\ell^{3/2}$ 得 $\ell\gtrsim L/A_R^2$，以及 $X_\ell\gtrsim L\sqrt\ell/A_R$。同样的上下界用于 $X_R$ 即得 (4)。这里 $A_R$、$\log R$ 和 $\Gamma_\ell$ 均至多 $T^{o(1)}$。由 $H\le R$ 还有 $\ell\ge R^{1/3-o(1)}$，所以 $H_0\le\ell$ 对充分大 $R$ 成立。

在半径 $\ell$，固定非负非零正时间磁窗的整面预测平方范数有一致正下界。确实这里只需 $X_j/X_\ell\lesssim (j/\ell)^{1/2}$，从而可用[纪录处的轴值下界 (2)](../../large-charge/conedrop.md#纪录处的轴差分)及镜面反射。无需 $\ell$ 本身也是指数 $3/2$ 的上纪录。

## 许多个旋转读数

在半径 $\ell$ 用[厚壳光滑读数](gradient.md)，取该文 $p=1$、精度 $H_0$。原始观测精度 $H_0/X_\ell$ 恰为 $H/X$。写 $n=(H_0/\Gamma_\ell)^{2/3}=T^{2/3+o(1)}$。在总盒 $D$ 内按间距为 $\ell$ 的充分大固定倍数的立方阵列放入这一读数的互不重叠的平移副本
$$
        g_j=u_j+\mathrm i w_j,\qquad
                1\le j\le m,\qquad m\asymp(R/\ell)^3
                                          =H^2 T^{-2+o(1)} .
$$
每个 $g_j$ 只用该局部盒内的报告，视为整盒上的函数。由逼近、荷一等变性和该文 (1)，
$$
 \begin{gathered}
    |g_j|\le C,\qquad \mathbb E_{P_H}|g_j|^2\ge c_0>0,\qquad
             Dg_j(y)\,\Omega y=\mathrm i g_j(y),\\
   \mathbb E_{P_H}\left(\|Dg_j\|_{\rm HS}^2+
                                 \|D^2g_j\|_{\rm HS}^2\right)\le C/n^2,\\
   \sup_y\left(\|Dg_j(y)\|_{\rm HS}^2+
                                 \|D^2g_j(y)\|_{\rm HS}^2\right)\le C/n .
 \end{gathered}                                                       \tag{5}
$$
$\Omega$ 表示每点同时转正直角。最后一行直接用有界截断，单壳平滑后导数平方和至多常数，不同壳导数张量正交，实际壳数至少为 $c n$。

另有
$$
           P_H\left\{\sum_j |g_j|^2\ge c_0 m/2\right\}\to1 .          \tag{6}
$$
对两个不同局部盒先消去独立噪声，各自得到有界局部真自旋函数。由[块最大相关 (1)](../../continuity/maximal.md)，两个测试的协方差绝对值至多 $C/(1+d)$，$d$ 为阵列上的距离。故总和的方差至多 $C m^{5/3}=o(m^2)$。若仅求 (3)，则不需要这一步。

## 投掉最大的协方差方向

令
$$
          V=\Omega^\top\sum_{j=1}^m(u_j\nabla w_j-w_j\nabla u_j).
$$
于是 $V(y)\cdot y=\sum_j |g_j(y)|^2$。各局部向量场互不共用坐标，导数矩阵按块对角。由 (5)，
$$
    \mathbb E_{P_H}\|V\|^2\le C m/n^2,\qquad
          \sup_y\big(\|V\|^2+\|DV\|_{\rm HS}^2\big)\le C m/n,\qquad
                 \sup_y\|DV\|_{\rm op}\le C/\sqrt n.                 \tag{7}
$$

令 $\Pi=\mathbf1_{\{B\le T\}}$ 为谱投影，$B_0=\Pi B$。由于 $B$ 在两实分量上作用相同，$B_0$ 与 $\Omega$ 可交换。由[单尺度平方核行和](renyi.md#单带的条件二次矩)，$\operatorname{tr}A^2\lesssim\log(2R)$。因此
$$
    \mathbb E_{P_H}|(I-\Pi)y|^2
          =\operatorname{tr}((I-\Pi) B)
          \le C H^2\log(2R)/T .
$$
由 Cauchy–Schwarz 及 (4)、(7)，
$$
     m^{-1}\mathbb E_{P_H}|V\cdot(I-\Pi)y|
        \lesssim\left(\frac{H^2\log(2R)}{T m n^2}\right)^{1/2}
        =T^{-1/6+o(1)} .
$$
另一个好处是 $B_0\Omega^\top$ 反对称。因此
$$
       |\operatorname{tr}(B_0 D V)|
            \le C T\sum_j\|Dg_j\|_{\rm HS}^2 .
$$
确实，所有乘二阶导数的项收缩为零，只剩一阶导数的外积。所以上式右侧的真实期望为 $O(T m/n^2)=o(m)$。

定义
$$
            Z(y)=V(y)\cdot\Pi y-\operatorname{tr}(B_0 D V(y)).
$$
由 (5)–(7) 得
$$
    \mathbb E_{P_H}Z\ge c_0 m/2,\qquad
          P_H\{Z\ge c_0 m/4\}\to1 .                                \tag{8}
$$
对 $P_H$ 分部积分，$Z$ 的期望等于
$\mathbb E_{P_H}(B_0 V)\cdot\nabla\log(P_H/Q_H)$。由 (7)，得分平方积分至少为
$$
                       c m n^2/T^2=H^{2-o(1)},
$$
证明 (3) 的第二式。

## 匹配高斯下的指数尾

取 $\delta=c_1 n/T^2$，作空间变换
$$
                       y\longmapsto y-\delta B_0 V(y) .
$$
由 (7)，$\|\delta B_0 D V\|_{\rm op}\le C\delta T/\sqrt n<1/2$ 对充分大 $R$ 成立。因此变换为全局微分同胚，逆可用压缩映射求得。对 $Q_H$ 的高斯密度代换并使用
$\log\det(I-L)\ge-\operatorname{tr} L-C\|L\|_{\rm HS}^2$
（$\|L\|\le1/2$，直接展开对数迹级数），得到
$$
          1\ge
          \mathbb E_{Q_H}\exp\left(
                     \delta Z-C\delta^2 T^2 m/n\right).              \tag{9}
$$
其中高斯一阶项用 $B^{-1}B_0=\Pi$，二次损失至多 $\delta^2 T\|V\|^2/2$，行列式损失用 (7)。取 $c_1$ 充分小，使总损失至多 $\delta c_0m/8$。故 $E_R=\{Z\ge c_0 m/4\}$ 满足
$$
        Q_H(E_R)\le\exp(-c m n/T^2)=\exp(-H^{2-o(1)}).
$$
由 (8) 得 (2)。在 $E_R$ 上再限制对数似然比小于 $c m n/(2T^2)$，其真实概率至多 $e^{-c m n/(2T^2)}$。最后按 $E_R$ 作二值投影得到 (3) 第一式。

在[上纪录和预测秩](../spectrum/rank.md)的全局高斯反设、无纯接触协方差子列情形，可取 $\log H=o(\log R)$ 且满足 (1)。所以这里即使限制在趋零的真实原始精度，也不能把固定精度的整盒总变差结论直接外推到 (1) 的范围。
