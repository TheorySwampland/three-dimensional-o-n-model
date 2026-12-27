# 一枚局部收缩到零能荷态的最大保真度

**研究定理，推导待复核。** 取[单侧真空的有序制备](coherent.md#结论)及其全部输入。$b\in\mathcal P\setminus\{0\}$，$\psi_b=Z_b\Omega$ 是固定相位的零能荷态，$\lambda$ 为[共同横向系数](transverse.md#结论)，$w>0$ 为这份真空的 Maxwell 留数。

## 圆盘的数值

对双锥 $D_R=\{|s|+|x|<R\}$，定义
$$
       p_b(R)=\sup_{\substack{V\in\mathfrak F(D_R),\ \|V\|\le1\\
                                   V\ \text{荷为 }b}}
                                |(\psi_b,V\Omega)|^2 .
$$
这里同时计算操作本身的成功概率和成功后的零能纯态概率，两者的乘积恰为平方内积。保留实时间局部支撑，不额外限制 $\|H^{1/2} V\Omega\|$。则
$$
 \boxed{\begin{aligned}
       p_b(R)&\le \frac{8 c_e^2 w R}{8 c_e^2 w R+b^2},\\
       \frac{b^2}{8c_e^2 w}
           &\le\liminf_{R\to\infty}R(1-p_b(R))
             \le\limsup_{R\to\infty}R(1-p_b(R))
             \le\frac{b^2\lambda}{8}.
 \end{aligned}}                                                     \tag{1}
$$
故若[中点横向判据](midpoint.md#结论)取等，最优损失的首项精确。这里不需要纵向项消失。

取[只调法向分量的覆盖荷](causalcharge.md#结论) $Q$，在 $D_R$ 的任意内置紧盒都给确切的荷作用，从而也在整个 $\mathfrak F(D_R)$ 实现总荷自同构。记 $d=(\psi_b,V\Omega)$。对酉群关系求导，因 $Z_b$ 与 $Q$ 交换且 $(\Omega,Q\Omega)=0$，
$$
 \begin{aligned}
       b d
         &=(Q\psi_b,(V-d Z_b)\Omega)
                 -((V^*-\bar d Z_b^*)\psi_b,Q\Omega),\\
       |bd|&\le 2\|Q\Omega\|\sqrt{1-|d|^2}.
 \end{aligned}
$$
第二步只用收缩性。此处 $\psi_b,\Omega$ 都在 $Q$ 的域内，未要求 $V\Omega$ 有限能量。对 $\|Q\Omega\|^2$ 取下确界 $2c_e^2 wR$，得 (1) 首式。

## 可实现的波包

对任意有界开空间域 $S$，取实 $h\in C_c^\infty(S)$，积分一，允许有符号。取窄实时间非负 Gevrey 概率核 $g$ 和更后一步的非负光滑平均 $k$。使用[有界变换和补全](coherent.md#单点场的有界变换)中的 $C_R,N_R$，只将空间窗换成此 $h$。证明中只用空间窗为实且积分一。令 $\widehat l=\widehat k\widehat g$，$E_R$ 表两项总平均能量，则

$$
 \begin{aligned}
  \lim R(1-|(\psi_b,C_R\Omega)|^2)
        &=\frac{b^2\lambda}{2}\int
              |\widehat l(|p|)\widehat h(p)|^2
                                     \frac{d^2p}{(2\pi)^2|p|},\\
  \lim R^2 E_R
        &=\frac{b^2\lambda}{2}\int
              |\widehat l(|p|)\widehat h(p)|^2
                                     \frac{d^2p}{(2\pi)^2}.
 \end{aligned}                                                       \tag{2}
$$
第二行已由能量公式给出。第一行将损失写成
$\|(1-P_*)C_R\Omega\|^2+\|N_R\Omega\|^2$，$P_*=\mathbf1_{\{H=0\}}$。按该处 (3) 第一项的向量主部为一枚去中心横向腿，第二项为 $o(R^{-1})$。用[横向谱积分](orderedpower.md#归一的横向腿)少乘一份 $K$，即多出 $1/\sqrt{|p|^2+R^2M^2}\le1/|p|$，仍可积。这给 (2)。于是可先将两个时间窗都趋于点，得到 $\widehat l=1$ 的右端。对于任何固定的 $h$，按阶梯选窗得到真实 $R$ 列。

取 $S$ 为开单位圆盘，时间半宽与 $R$ 的比小于 $h$ 支撑到圆周的距离，即在 $D_R$ 内。以[圆盘面密度](causalcharge.md#零质量的圆盘容量)
$\sigma_r=(2/\pi)(r^2-|x|^2)^{-1/2}\mathbf1_{|x|<r}$，
 $r<1$，将 $\sigma_r/(4r)$ 用足够窄的光滑概率核平滑成 $h$。积分一，且
$$
      \int|\widehat h(p)|^2\frac{d^2p}{(2\pi)^2|p|}\le\frac1{4r}.
$$
用 (2) 先送时间宽度比至零，再令 $r\uparrow1$，给出 (1) 的最后上界。该面密度本身的 $L^2$ 范数无穷，故 (1) 的上界没有同时保证 $R^2 E_R$ 有界。

## 与平均能量一起优化

以下取 $S$ 为任一有界凸开域，含原点。记 $\mu\ge0,\ \nu>0$。定义
$$
     I_{\mu,\nu}(S)=
       \inf_{\substack{h\in C_c^\infty(S;\mathbb R)\\\int h=1}}
                      \int \left(\frac{\mu}{|p|}+\nu\right)
                               |\widehat h(p)|^2\frac{d^2p}{(2\pi)^2}.
$$
考虑支在 $(-o(R),o(R))\times RS$ 中的荷 $b$ 收缩 $V_R$，考察
$$
       L_R=\mu R(1-|(\psi_b,V_R\Omega)|^2)+\nu R^2 E_R.
$$
这里设 $V_R$ 已完成为[局部保幺通道](inertia.md#薄方片的系数)，总平均荷趋于 $b$，$E_R$ 为通道总平均能量，反向代价 $N=o(R)$。其它各项不必是中性的。则
$$
  \liminf L_R\ \ge\ \frac{b^2}{2 c_e^2 w} I_{\mu,\nu}(S).
                                                                    \tag{3}
$$
反向存在两项通道使
$$
       \lim L_R=\frac{b^2\lambda}{2} I_{\mu,\nu}(S),
                                                                    \tag{4}
$$
直接用 (2) 依次选逼近下确界的 $h$。当 $\mu=0$，$I_{0,\nu}(S)=\nu/|S|$。一般 $\mu,\nu$ 在横向取等时同时给出对应的最优代价。

**下界。** 只需 $L_R$ 有界。用[薄方片的交叉项证明](inertia.md#薄方片的系数)，将方片换成 $S$，取空间窗 $a$ 在 $\overline S$ 的邻域恒一，时间窗固定。设 $Q_R=Q(g_0,a(\cdot/R))$，$\eta_i$ 为各输出的正能部分。于是
$$
       b+o(1)=2\Re\sum_i(d_i Z_{b_i} Q_R\Omega,\eta_i),
$$
其中 $d_i$ 为各自零能振幅，子群外仍按零处理。左边取绝对值，右边以权 $\mu R+\nu R^2 H$ 作 Cauchy。因 $\sum_i|d_i|^2\le1$ 且 $\sum_i\|\eta_i\|^2\le1-|(\psi_b,V_R\Omega)|^2$，
$$
       |b|+o(1)\le
                2\sqrt{L_R}\|(\mu R+\nu R^2 H)^{-1/2}Q_R\Omega\|.
$$
由法向流谱公式和支配收敛，末项范数平方趋于
$$
        \frac{c_e^2w}2
             \int \frac{|\widehat a(p)|^2}{\mu/|p|+\nu}
                                      \frac{d^2p}{(2\pi)^2}.
$$

末积分对 $a$ 的下确界是 $1/I_{\mu,\nu}(S)$。写 $T(p)=\mu/|p|+\nu$，两个 Fourier 加权范数分别记作 $\|\cdot\|_{T}$ 和 $\|\cdot\|_{1/T}$。在 $\|\cdot\|_{1/T}$ 中取所有允许 $a$ 的闭仿射包的最小范数元 $a_*$。它非零，因为对一枚固定容许 $h$，$1=\int h a\le\|h\|_T\|a\|_{1/T}$。令
$$
           \widehat h_*=
           \frac{\widehat a_*}{T\|a_*\|_{1/T}^2}.
$$
因最小范数元正交于所有平移方向，$\int h_* a=1$ 对全部允许的 $a$ 成立。这还说明 $h_*$ 支在 $\overline S$，因为加上任一外部紧支测试不改配对。$\nu>0$ 使 $h_*\in L^2$，故它在有界支撑上可积，积分一。以保持积分的空间伸缩将它略微缩入 $S$，再作光滑卷积，得到允许的 $h$ 在 $\|\cdot\|_T$ 中逼近 $h_*$。伸缩连续性可在常数权和 $1/|p|$ 权上分别先用稠密的环带连续函数，再用有界倍率费用。故 $I_{\mu,\nu}(S)\le\|h_*\|_T^2=\|a_*\|_{1/T}^{-2}$，反向正是 Cauchy。这证明 (3)。

## 大正质量下两界合一

固定 $e>0$，先对每份真实连续律送 $R\to\infty$，再送 $t\to+\infty$。各任意单侧真空同时有
$$
             \lambda_t\longrightarrow c_e^{-2},
                 \qquad w_t\longrightarrow1 .
$$
确实，由[点腿的正交分解](photon.md#从严格投影到余项)，对每个固定 $r>0$，
$$
        c_e^{-2}\le (c_e^2w_t)^{-1}
               \le\lambda_t
               \le 4\pi r\,\big(S_{1,t}(r)/a_1(t)^2-1\big).
$$
用[高质量平台和固定距离的极限 (2)–(3)](plateau.md#结论)，最后一项趋于 $4\pi r(\exp(\pi/(e^2r))-1)$。再送 $r\to\infty$ 即得。单位荷有平台以后，平台子群是整个 $\mathbb Z$。故对**任一**固定非零 $b$，(1) 的两个渐近界最后都给 $b^2/(8 c_e^2)$，(3)–(4) 都给 $b^2 I_{\mu,\nu}(S)/(2 c_e^2)$。这里只断言先送方片大小所得的上下极限在大质量端合并，不要求对每个有限质量已有极限。
