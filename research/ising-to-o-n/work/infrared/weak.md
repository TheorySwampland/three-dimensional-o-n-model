# 只有一侧有原负荷时的近邻各向异性

采用[单端压强](../center-plane/cut-charge.md#所需读数)的柱，轴长与横向边长都与 $n$ 同阶，横截面积 $S\asymp n^2$。记 $z=T+\mathrm i Z$，另取一根实轴 $Y$。令 $N\ge5$，$\beta>0$，并假设体磁化 $m_*=0$。以下用到[平移不变态分类](../continuity/sphere.md#定理)。

源为 $q\cdot z+p\cdot\bar z$，原负荷 $p$ 支持在左原端面，非负且 $\log(2+\|p\|_\infty)\le n^k$，其中 $k$ 固定。正荷 $0\le q_i\le1$，在一个宽度 $\asymp n$ 的内部层带 $I$ 上全为一。可在别处单独开关远带。取 $I$ 中到两端层距至少 $c n$ 的子带 $E$，$c>0$ 固定。写
$$
       K_{ij}=\langle Y_iY_j\rangle,\qquad
       T_{ji}=\frac12\langle z_j\bar z_i\rangle-K_{ij}.
$$
则
$$
 \boxed{\qquad T_{ji}\ge0,\qquad
                \sum_{i,j\in E:\ i\sim j} T_{ji}=o(Sn).
 \qquad}                                                              \tag{1}
$$
有向和计两种方向。小量对上述源强和形状一致。不需要 $p$ 本身有多项式上界。

## 非负性

对全图同时作 $D Y_i=\bar z_i,\ D z_i=-2Y_i,\ D\bar z_i=0$ 的复线性转动，其余轴不动。对 $Y_i z_j$ 作分部得到
$$
               T_{ji}=\langle z_jY_i(q\cdot Y)\rangle .
$$
给定全部 $|z_i|$，平面角的 $z_j$ 均值由正展开非负，其余分量的 $Y$ 符号为无场铁磁 Ising，且这两个方向系统条件独立。故 $T_{ji}\ge0$。在[径向方程](radial.md#穿过单边的混合读数)中这就是 $[U_j,B_i]$。

## 内带的正展开

平面边按两个方向展开，记 $(\beta/2)z_i\bar z_j$ 的次数为 $D_{ij}$。下文的概率均为角积分后的非负表权，保留全部平面外坐标。给一条无向边定义
$$
        X_{\{i,j\}}=D_{ij}+D_{ji}-2\beta Y_iY_j,\qquad
               \mathbb E X_{\{i,j\}}=\beta(T_{ji}+T_{ij}).
$$
在 $E$ 两侧各选一道横截面，都在 $I$ 内部且到 $I$ 外尚有 $\asymp n$ 的距离，使穿过这两面的箭数满足
$$
       \sum_{i\to j\ {\rm 穿面}}
           \mathbb E[D_{ij}\log(2+D_{ij})]\le C S\log(2n).
                                                                         \tag{2}
$$
说明所需的一致性。内点有 $\langle z_i\rangle\le C$。由[方向比](sharpness/ratio.md#方向比)及角守恒，$M_i=\langle z_i\rangle$ 满足 $M_i^2\le C\sum_{j\sim i}M_j$，可从总源次数的粗上界 $C S n\sqrt{1+\|p\|_\infty}$ 连续开平方。这个粗界对 $0\le q\le1$ 仍由同页的正负荷整体互逆伸缩得到。再由 $N_i=\langle\bar z_i\rangle$ 随 $p$ 不增，
$N_i\le\sum_x q_x\le C Sn$。
又在 $q_i=1$ 处 $N_i\ge c$，由[本点补一支正荷](sharpness/ratio.md#裸端荷柱)的证明。因而[对数邻域估计 (6)](sharpness/ratio.md#对数邻域的熵和总量)适用，其证明只在所取邻域中用到 $q=1$、$p=0$。两向箭均值之积有界且净流的 $|j|\log(2+|j|)$ 已受控，故一段 $\asymp n$ 的这种内带上，若 $w_{ij}=\mathbb E D_{ij}$，则
$\sum w_{ij}\log(2+w_{ij})\le CSn$。
为得到 (2) 还可直接在一支箭的端点增加正荷一和负荷 $n^{-3}$，由上述两个一次读数估计得增压至多常数。先增正荷，后增负荷，沿途仍可用同一估计。保留两个额外标号各二次给
$\mathbb E D_{ij}(D_{ij}-1)\le Cn^6$。
将箭数截在 $n^{10}$，于是 $\mathbb E[D_{ij}\log(2+D_{ij})]\le C w_{ij}\log(2n)+C$，分段选面即可。删去任一道所选截面后，同一补荷估计仍成立，因为连通分量上仍可分别沿内带开平方。

把这两道面都删掉，在穿面箭的起点、终点分别增加独立标号的正荷一、负荷 $n^{-3}$。每种穿面箭都可单独由标号恢复。原展开下的箭改写为这两个标号后，得推前概率 $P$，记删面加标号的参考展开律为 $Q$。每个方向 $d$ 支箭的表权比是
$(2/(\beta n^3))^d/d!$，平面外边的作用变化至多 $CS$。删面并补源后的配分至多是原配分乘 $e^{CS}$，因为删面可保留全零穿面箭表，随后补源每点只付常数。由 (2) 得
$$
                        {\cal H}(P\mid Q)\le C S\log(2n).              \tag{3}
$$
这与[两道外截面的熵估计](../center-plane/current.md#隔出的中段)相同。注意 $E$ 内所有原箭和实坐标都保留不动。

## 体压强的一阶变化

记两截面间的柱为 $V$。在 $Q$ 下它已和其余部分独立。在这段上将全部正荷乘 $n^{-3/2}$、全部负荷乘 $n^{3/2}$，不改变展开律。各点两荷都至多 $C n^{-3/2}$。因此对固定 $s>0$，
$$
 \log\mathbb E_Q \exp\left(s\sum_{e\subset V}X_e\right)
            \ \le\ P_V^{\rm real}(s)-P_V^{\rm real}(0)+C n^{-3/2}|V|.
                                                                         \tag{4}
$$
这里 $P_V^{\rm real}(s)$ 是无场真实自旋的对数配分。平面内边强改成 $\beta e^s$，$Y$ 边强改成 $\beta(1-2s)$，其余保持 $\beta$。分子重求角级数后对所有源取模，分母只保留不用荷源的表，就得 (4)。

对任何趋零的 $s>0$ 和边长都与 $n$ 同阶且趋于无穷的 $V$，
$$
           \frac{P_V^{\rm real}(s)-P_V^{\rm real}(0)}{s |V|}
                                  \longrightarrow0 .                 \tag{5}
$$
事实上一阶导数除以 $|V|$ 是有界局部读数的空间平均。在 $0\le t\le s$ 上任取中间参数，取均匀内部格点为原点，任何聚点都是未扰动的平移不变 Gibbs 态，因固定窗口的条件核一致收敛且边界所占比例趋于零。由 $m_*=0$，这个态唯一且内部正交不变。于是 $T_iT_j+Z_iZ_j-2Y_iY_j$ 均值为零。额外系数 $e^t$ 趋于一。对中间参数一致给出 (5)。

取 $s=n^{-1/2}$，把 (3)、(4) 代入熵不等式。由 (5) 得
$$
                \mathbb E_P\sum_{e\subset V} X_e=o(Sn) .
$$
每条边的原均值非负，故可把内部边和缩到 $E$，得到 (1)。

这个结论只说明 $T$ 在内带的平均趋零。定量应用时，若内带每边的测试差至多 $C/n$，则
$\sum (f_i-f_j)^2 T_{ji}=o(S/n)$。
还不能在未平方的测试差下得到同一量级。
