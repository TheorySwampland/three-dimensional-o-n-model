# 平面三次磁迹看见全部连续频谱

**研究推导，待复核。** 采用[平面三次严格增益](cubic.md)的非高斯尺度极限及[球面单腿取等](schur.md#两个单腿对角项)。平面迹对一枚离面磁腿的预测尚未证明无损。以下判明它在一次投影的正交余量上没有任何完全不可见的频带。作用在该余量上的三次投影限制为单射，这比存在一处正增益强，但单射不保证等距。

## 三个子空间

在平面反射正空间中固定第一实分量。$\mathcal L$ 表所有正侧单点向量的闭线性包，$P_1,P_3,P_\infty$ 依次为到平面一次、至多三次、所有磁迹词的闭线性包的投影。可以始终只用第一颜色，也可在平面上允许两种颜色。取上半空间
$$
    p=(t,x)\in\mathbb H^3,\qquad
    \cosh d(p,p')=1+\frac{(t-t')^2+|x-x'|^2}{2tt'} ,
    \qquad v_p=t^\Delta [\Phi^1(t,x)],\qquad r_p=(1-P_1)v_p .
$$
以 $\mathcal R$ 记 $r_p$ 的闭线性包。一次平面迹可从正侧取极限，故 $\mathcal L$ 是第一颜色平面一次空间与 $\mathcal R$ 的正交和。

由二点本身及[平面加一腿的共形律](plane.md#面内共形变换)，对保持上半空间的 Möbius 群有一个共同的酉作用，定义在 $\mathcal L$ 与全部平面磁迹空间的和的闭包上。它同时把 $v_p$ 送到 $v_{g p}$，并对平面读数按权推前。只须比较这两个子空间各自的内积及相互配对。前两者来自二点和全部平面律，相互配对只用一条离面腿。于是 $P_1,P_3,P_\infty$ 都与该作用交换。这里没有把共同酉作用延拓为全场的几何变换。

记 $\alpha=1-\Delta\in(0,1/2)$，取实球函数
$$
          \varphi_\lambda(r)=\frac{\sin(\lambda r)}{\lambda\sinh r},
         \qquad
 w(\lambda)=\frac{(1-2\alpha)\lambda^2}{\pi(\lambda^2+\alpha^2)}
             \frac{|\Gamma(\Delta+i\lambda)|^2}{\Gamma(2\Delta)}
                      \qquad(\lambda>0).
$$
有同一对可测函数 $0<b_3(\lambda)\le b_\infty(\lambda)\le1$（几乎处处），使
$$
 \begin{aligned}
    \langle r_p,r_{p'}\rangle&=\int_0^\infty
                    \varphi_\lambda(d(p,p')) w(\lambda)\,d\lambda,\\
    \langle P_j r_p,P_j r_{p'}\rangle&=\int_0^\infty
              \varphi_\lambda(d(p,p')) b_j(\lambda)w(\lambda)\,d\lambda,
                         \qquad j=3,\infty .                         \tag{1}
 \end{aligned}
$$
特别地 $P_3|_{\mathcal L}$ 单射。由[全阶递推](plane.md)，只要能把 $b_\infty>0$ 加强为 $b_\infty=1$ 几乎处处，即得全磁场共形。所剩亏损正是
$$
                        \delta=\int_0^\infty (1-b_\infty)w\,d\lambda.
$$

## 一次余量的密度

由纯二点，$\langle v_p,v_{p'}\rangle=k(d(p,p'))$，$k(r)=(2\cosh(r/2))^{-2\Delta}$。比较 $o=(1,0)$ 与 $(t,0)$，令 $t=e^r$。用[线性核](cubic.md#线性投影)，
$$
 \langle P_1 v_o,P_1 v_{(t,0)}\rangle
     =\alpha t^\Delta\int_0^\infty (u+t^2)^{-\Delta}(u+1)^{\Delta-2}\,du
     =\frac{\sinh(\alpha r)}{\sinh r}.
$$
对 $((u+t^2)/(u+1))^\alpha$ 求导即可。故第一式中所求核乘 $\sinh r$ 为
$$
           k(r)\sinh r-\sinh(\alpha r)=\frac{h'(r)}{2\alpha},
 \qquad h(r)=(2\cosh(r/2))^{2\alpha}-2\cosh(\alpha r) .
$$
$h$ 与前两阶导数在两端按 $O(e^{-\alpha |r|})$ 衰减，且
$$
       h''-\alpha^2h=2\alpha(1-2\alpha)k,\qquad
       \widehat k(\lambda)=\int e^{-i\lambda r}k(r)dr
                       =\frac{|\Gamma(\Delta+i\lambda)|^2}{\Gamma(2\Delta)} .
$$
末式令 $u=e^r$ 用 Beta 积分。将 $h'$ 作 Fourier 反演即得 (1) 第一行，$w$ 在正半轴严格正，零附近为 $O(\lambda^2)$，无穷端快于任意负幂。

## 只需球面平均

对 $o$ 的旋转稳定群取平均，记 $R_r$ 为半径 $r$ 上 $r_p$ 的均匀平均。$R_r$ 满张成 $\mathcal R$ 中的稳定群不变子空间，因为群平均是投影。双曲余弦公式和一次积分给
$$
 \frac12\int_{-1}^1 \varphi_\lambda\big(
       \operatorname{arcosh}(\cosh r\cosh s-u\sinh r\sinh s)\big)\,du
                   =\varphi_\lambda(r)\varphi_\lambda(s).
$$
故 $R_r\mapsto\varphi_\lambda(r)$ 给该子空间到 $L^2(w\,d\lambda)$ 的等距同构。满性由正弦变换唯一性得到。若 $f$ 与全部像正交，则 $fw/\lambda$ 为可积函数且正弦变换为零。

压缩 $P_j$ 至 $\mathcal R$ 所得正收缩仍然与群交换。在上述不变子空间上，先作把 $o$ 移动距离 $s$ 的等距变换再作群平均，正对应乘以 $\varphi_\lambda(s)$。这由同一积分对每个 $R_r$ 验证。压缩算子与所有这些乘法交换，因而本身是乘以某个 $b_j$。具体地，不同 $\lambda>0$ 对应的 $s=0$ 二次展开系数 $-(1+\lambda^2)/6$ 不同，故这些实函数生成全部 Borel 集，先交换其谱投影，再作用在常数一上即可。因 $R_0=r_o$，得到 (1) 第二行以及 $0\le b_3\le b_\infty\le1$。

## 一枚三次词排除任何正测度盲区

取[严格改进中的三次词](cubic.md#在最小处取得增益)，作一次边界平移和伸缩，使其向量 $F$ 满足 $\langle r_o,F\rangle\ne0$。记 $h_F(s)=\langle R_s,F\rangle$。有
$$
                       |h_F(s)|\le C_F e^{-(2-\Delta)s}.              \tag{2}
$$
先在有限的切向范围内，取 $p=(t,x)$、$t\downarrow0$。以 $u(t,x)$ 表该文的四点连通配对。则
$$
   \langle r_p,F\rangle
       =t^\Delta\big(u(t,x)-(p_t*u(0,\cdot))(x)\big).
$$
其中可先将 $F$ 的一次项任意改变。真实位移由[法向估计 (3)](cubic.md#真实连通核没有这一分数尖点)为 $O(t)$。$u(0,\cdot)$ 有界且 Lipschitz，因为同一证明对切向一阶导数也适用，或同时平移三个窗。故卷积差为 $O(t^{2-2\Delta})$，只须用线性核积分 $\min(1,|x-y|)$。乘上 $t^\Delta$ 给 $O(t^{2-\Delta})$。

在 $d(o,p)=s$ 的大半径球面上，任一点可用有限个固定上半空间等距变换之一搬到上述有限切向范围，且新高度 $t'\asymp e^{-s}$。例如在球模型取闭球边界的小邻域，逐片选图；图的无穷远点避开该片和三窗支撑。由紧性取有限覆盖，变换后的窗仍互离光滑紧支。共同酉作用把估计传回，得 (2)。

$F$ 投影到 $\mathcal R$ 再作稳定群平均，记其谱函数为 $f$。由 (1) 的等距同构，
$$
         \sinh(s) h_F(s)=\int_0^\infty
                \sin(\lambda s)\, f(\lambda) w(\lambda)\,\frac{d\lambda}{\lambda}.
$$
右侧密度可积，左侧按 (2) 指数下降，故正弦反演给该密度一个在 $|\Im\lambda|<1-\Delta$ 上全纯的代表。它不恒零，因为 $h_F(0)\ne0$。若 $b_3$ 在正测度集上为零，对应于该集的任意径向向量 $v$ 都有 $\|P_3v\|^2=0$。因 $P_3F=F$，这迫使 $f$ 在该集上为零，矛盾。因此 $b_3>0$ 几乎处处。

最后，若 $v\in\mathcal R$ 且 $P_3 v=0$，先任意作双曲等距变换再取稳定群平均，所得径向向量仍被 $P_3$ 消去，因而恒零。与 $r_o$ 配对即知 $v$ 正交所有 $r_p$。若输入还含一次平面分量，先用 $P_1P_3=P_1$ 消去它，即知 $P_3|_{\mathcal L}$ 单射。
