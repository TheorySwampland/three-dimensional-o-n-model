# 各个移动根在任意固定弱剂量下的预测

**研究推导，待复核。** 采用[带根的低剂量结论](../saturation/newton/match.md)的三维周期磁化率端点 $\beta_*$、W、$1<\rho<3/2$ 的可积二荷纪录和磁链子列。任意固定有限 $N\ge3$。在盒 $D$ 读一根实轴 $Y$，$X,Z$ 留空。三根轴仍是带 $\sqrt2$ 的原格点实轴。记
$$
 \begin{gathered}
   g=g_R,\quad b=b_R,\quad n=R^3,\quad q=b/g,\quad
   M=X_f,\quad
   r_i^0=\mathbb E X_i M,\quad I_i^0=\mathbb E X_i Z_i X_f Z_f ,\\
   r_i=\widehat{X_i M},\qquad \iota_i=\widehat{X_iZ_i X_f Z_f},
         \qquad a_i=\widehat{X_i M Y_i},\qquad m_i=\widehat Y_i.
 \end{gathered}
$$
$f$ 是与 $D$ 隔正距离的非负光滑磁窗，$r_i^0\asymp\sqrt g$，$I_i^0\asymp b$。[帽号](noise.md#结论)为给定 $O=\sqrt{T/(ng)}\,Y_D+\xi$ 的均值，$\xi$ 为独立标准高斯。记 $m_i^{\rm lin}$ 为该点的最佳线性预测。

## 结论

对任意**固定** $T>0$，一致于 $i\in D$，
$$
 \boxed{\begin{aligned}
    \|r_i-r_i^0\|_2+\|m_i-m_i^{\rm lin}\|_2&=o(\sqrt g),\\
    \mathbb E|\iota_i-I_i^0|+
       \mathbb E|a_i-\alpha q r_i^0 m_i^{\rm lin}|&=o(g).
 \end{aligned}}                                                     \tag{1}
$$
第二行允许再乘任意固定次数、在标准高斯下二阶范数至多一的报告多项式的绝对值。特别若 $q$ 有正下界，按真实一访 $\iota_i/I_i^0$ 倾斜的报告律与原报告律在总变差下趋近。读一根普通腿 $r_i/r_i^0$ 的版本不要求 $q$ 有下界。此处没有把带号读数的误差平方再除以 $\iota_i$，因此不含[低剂量的带分母结论](../saturation/newton/match.md#结论)的全部内容。

## 用行的对数矩控制大值

先取更大盒子 $D'$，包含 $D$、磁窗支撑及它们任意不超过 $R$ 格的平移。暂将三根轴都再除以 $\sqrt{ng}$，以 $U$ 表三根轴的归一化表。在 $D'$ 上按精度 $0\le t\le T$ 读 $U^Y$，记
$$
   G_{ij}=\widehat{U_i^X U_j^X},\quad
   H_{ij}=\widehat{\operatorname{Cov}}(U_i^Y,U_j^Y),\quad
   M_i=\widehat{U_i^Y},\quad
   J_i=n\sum_j G_{ij}^2,\quad W_i=n M_i^2 .
$$
按[整盒后验估计](noise.md#结论)，$\|G\|_{\rm HS}$ 和 $\|M\|_2$ 的任意固定矩在末时有界，因两个过程是鞅，时间上确界也如此。初始时 $J_i=O(1)$，由 $2\rho<3$。对任意固定 $k\ge0$ 有
$$
   \frac1n\sum_{i\in D'}\mathbb E\Big[(J_i+W_i)
           \log^k(2+J_i+W_i)\Big]\le C_{k,T}.                       \tag{2}
$$

先在有限图证明，固定 $R$ 在足够大偶周期图上，末时所需的各固定阶矩保持上界，故估计可传到全格。用[报告的矩阵元 (4)](weak.md#控制行和与矩阵元的大值)且取全部速率为一，
$$
 \begin{aligned}
       \operatorname{drift}(J_i)
          &\le 2n\sum_{j,k} G_{ij}G_{ik}G_{kj}
                        \le2\|G\|_{\rm op}J_i,\\
        d[J_i]/dt&\le 8\|G\|_{\rm op}J_i^2,\qquad
        n\,d[M_i]/dt=\textstyle n\sum_j H_{ij}^2\le J_i.
 \end{aligned}
$$
第二行首式由 Cauchy，次式用[空轴比较](tilt.md#左右两端分别转动)。停在首次 $\|G\|_{\rm HS}\ge L$ 时，$L$ 为充分大的固定数。对 $J_i^2$ 用 Itô 和 Gronwall，再对 $M_i$ 用鞅平方函数，停止后末值的 $\mathbb E(J_i+W_i)^2$ 至多 $C e^{C_T L}$。对触发停止的事件，用末时 $n^{-1}\sum_i(J_i+W_i)=\|G\|_{\rm HS}^2+\|M\|_2^2$ 及时间上确界的任意阶矩，得到
$$
   \frac1n\sum_i \mathbb E[(J_i+W_i)\mathbf1_{\{J_i+W_i>x\}}]
                  \le C_{k'}L^{-k'}+C e^{C_T L}/x
$$
对原末时量成立。取 $L=c\log x$，$c$ 充分小，$k'$ 任意大，再作尾积分即得 (2)。

## 平移回一枚给定的根

恢复原格点单位。由 (2) 一致于任意 $i\in D$ 有
$$
        \mathbb E\left[\frac{r_i^2+m_i^2}{g}
                    \log^k\left(2+\frac{r_i^2+m_i^2}{g}\right)\right]
                       \lesssim_{k,T}1.                            \tag{3}
$$
实际先把 $i,D,f$ 同时平移 $z$，$|z|_\infty\le R$，再加细到 $D'$ 的全报告。此时 $m_i^2/g$ 对应 $W_{i+z}$，$r_i^2/g$ 至多为 $C J_{i+z}$，因为磁窗按 $U$ 单位写出的系数向量二范数有界。用凸性收回报告，再对所有平移平均。取非负整数 $k$ 已够，所用 $x\log^k(2+x)$ 在 $x\ge0$ 递增且凸。

同理对 $G-G^0$ 的每行平方和，用[后验张量 (2)](noise.md#结论)取 $k=2$，立即得到 (1) 的 $r_i$ 估计。对 $m_i$ 用大盒时须分别投影线性预测与真实预测。给定小盒报告时，大盒线性预测不一定投影成小盒的线性预测。为避免这一步，可对每个 $z$ 取如下恒等式。记 $A$ 为大盒 $U^Y$ 协方差，$P$ 为相应小盒的坐标投影，$\Delta_P$ 为只在 $P$ 内读到精度 $T$ 时真实与线性后验均值之差，仍以全盒向量表示。则
$$
        (I+T AP)\Delta_P=(I+T A)\,
                     \mathbb E[\Delta_I\mid O_P].
$$
这是[预测差鞅 (5)](../posterior/entropy.md#局部的熵导数比较)。因而 $\Delta_P$ 的第 $i+z$ 坐标等于 $\widehat{(\Delta_I)_{i+z}}$ 加一个二阶范数为 $o(n^{-1/2})$ 的量。确实
$$
          (I+T AP)^{-1}(I+T A)
                    =I+T A(I+T P A)^{-1}(I-P),
$$
每行 $\|A_{i+z,\cdot}\|_2=O(n^{-1/2})$，且逆的算子范数至多 $1+T\|A\|_{\rm op}$，用
$(I+T P A)^{-1}=I-T P(I+T P A P)^{-1}P A$ 即得。整盒 $\mathbb E\|\Delta_I\|_2^2=o(1)$，故再作平移平均就得到 (1) 的 $m_i$ 估计。

## 在根权下控制真实对数似然

将大盒中全部 $U^Y$ 的报告对数似然记为 $\ell'$，小盒的记为 $\ell_P$。对任意固定 $k$，
$$
             \sup_{i\in D}\mathbb E
                  \left[\frac{r_i^2+m_i^2}{g}|\ell_P|^k\right]<\infty .
                                                                    \tag{5}
$$
说明小盒可随平移改变的细节。因为 $\ell_P$ 为小盒报告可测，按 (3) 的同一平移，把左侧放大为
$$
                  \frac{C}{n}\sum_z
                    \mathbb E[(J_{i+z}+W_{i+z})|\ell_{P_z}|^k].
$$
在每一项的真实联合律下，
$$
       |\ell_{P_z}|\le (\ell')_+
            +(\ell_{P_z}-\ell')_+ +(-\ell_{P_z})_+ .
$$
第一项是全部平移共用的同一对数似然，求和后只须用整盒后验范数和对数似然的高矩。另外两项各有 $e^{-x}$ 的尾，因 $\mathbb E e^{\ell_{P_z}-\ell'}=\mathbb E e^{-\ell_{P_z}}=1$。用
$x y^k\le C_k(x\log^k(2+x)+e^{y/2})$ 与 (2) 即得 (4)。

记 $J$ 为固定次数的报告多项式，在匹配高斯下二阶范数至多一。则
$$
               \sup_{i\in D}\mathbb E[(r_i^2/g)|J|^k]<\infty
                                                                  \tag{5}
$$
对所有固定 $k$ 成立。确实 $J$ 在匹配高斯下有 $C e^{-c x^\eta}$ 的尾，$\eta>0$ 可依赖次数。在标准高斯下也有这种尾，因为标准高斯相对匹配高斯的密度比在匹配高斯下二阶矩一致有界，由 $\|A\|_{\rm HS}=O(1)$ 按特征值计算。把 $\ell_P$ 和 $\log(2+r_i^2/g)$ 同时截到 $x^{\eta/2}$。此处相对标准高斯的密度比至多 $e^{2x^{\eta/2}}$，余下两部分分别用 (4)、(3) 取充分高阶。若 $J$ 仅在标准高斯下二阶范数至多一，直接从后一步开始即可。

## 带号和不带号的报告密度

由[混合三阶矩 (3)、(4)](tilt.md#一根标记腿下的同点预测)，
$$
        0\le\iota_i\le r_i^2,\qquad
        |a_i|\le r_i(|m_i|+\sqrt{D_i}),\qquad
        D_i=\widehat{Z_i^2}-\widehat{\operatorname{Var}}Y_i\ge0 .
$$
无条件地 $\mathbb E D_i=\mathbb E m_i^2=O(g)$。以 $\iota_i/g,a_i/g$ 为密度相对真实报告律所得两份测度，对任意可测测试 $J$ 有共同上界
$$
          \mathbb E[(\iota_i+|a_i|)|J|/g]
            \lesssim\big(\mathbb E[r_i^2 J^2/g]\big)^{1/2}.          \tag{6}
$$
这是 Cauchy，不需 $D_i/g$ 有高阶矩。

## 降到所需的固定剂量

取更大的固定精度 $T'>T$ 时，以上两份测度的比较对象分别是匹配高斯律乘
$$
               I_i^0/g,\qquad
               (\alpha q r_i^0/g)m_i^{\rm lin}.
$$
第二份中的线性预测在匹配高斯下的二阶范数为 $O(\sqrt g)$，由协方差行的平方和界。按[带根的固定阶系数 (2)](../saturation/newton/match.md#固定阶系数的二阶收敛)，两份测度与比较对象对任意固定次数、匹配高斯下二阶范数至多一的多项式的积分差都是 $o(1)$，一致于 $i$。这里将物理报告改成标准噪声单位，阶数 $k$ 的信号因子为 $(T'/(ng))^{k/2}$。白化及 Hermite 系数换算和[无标记时 (7)](noise.md#从定阶张量到总变差)相同。用到 $q=O(1)$，由[同平面积和式 (1)](../discovery/charge.md#带重数的两端)即可。

现在按[同一降精度](noise.md#从定阶张量到总变差)把 $T$ 处的任意有界测试提回 $T'$，按匹配高斯截取 Hermite 级数。记 $J_*$ 为模至多一的提回测试，$J$ 为 $m$ 阶截断。将 (6) 应用于 $J_*-J$。由 (1) 已证首行，$r_i^2/g$ 可以在一阶均值换成 $(r_i^0)^2/g$。因 (5) 的高矩界，乘上 $(J_*-J)^2$ 以后仍可这样换，代价允许依赖 $m$。再由报告总变差及固定次多项式的一致高矩，将 $\mathbb E(J_*-J)^2$ 换为匹配高斯下的积分加 $o(1)$。于是先送 $R$ 后只剩高斯截断的几何尾。两份比较对象用 Cauchy 直接得到相同的尾界。

带根的比较对象在降精度后仍分别是相同常数和线性预测乘匹配高斯律，因高斯条件期望的迭代。故两项在 $T$ 处的全变差误差趋零。把匹配高斯律换回真实报告律，线性系数的固定矩有界，得到 (1) 次行。允许的多项式权由 (5)、(6) 的全矩尾界截断即可。这种降精度只处理报告本身，以事先决定的 $T$ 为终值。
