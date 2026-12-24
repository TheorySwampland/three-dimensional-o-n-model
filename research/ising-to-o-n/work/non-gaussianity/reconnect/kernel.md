# 带一根远腿的固定切口与两份余图的重叠

**研究推导，待复核。** 取三维最近邻零场球面模型，固定 $3\le N<\infty$，在[周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 假定 W。记 $z=X+\mathrm i Z$，$G_{\rm lat}(i,j)=\langle z_i\bar z_j\rangle$，$Y$ 为垂直于 $X,Z$ 的一个实际实色。普通桥权为 $G_{\rm lat}$，使用[横向窗](window.md)的 $B,P,q$ 及包含余图半径的实自旋。热力学极限总在前面。对点和内窗分别取
$$
            \Phi_i=\sqrt{2/g_L}\,s_i,\qquad
            \Phi(a)=L^{-3}\sum_i a(i/L)\cdot\Phi_i
$$
在原图或余图读取。$G$ 为内尺度的连续磁核，每轴同一规范。

## 两个尺度

采用[无迟返证明](rest.md#被迫的牛顿情形)的 $g_d,b_d,v_d$，但下文不要求 $g_d,b_d\asymp 1/d$。设 $L,R$ 是 $p=1+\eta$ 的[二荷时间纪录](../twoplane/budget.md#包络和磁化率)，$0<\eta<1/2$，$L\to\infty$，$R/L\to\infty$。要求
$$
    \sup_{1\le r\le L}(r/L)^\rho b_r\lesssim b_L
          \quad (1<\rho<3/2),\qquad
       \liminf b_L/g_L>0,\qquad \liminf Rg_R/(Lg_L)>0.              \tag{1}
$$
只用比值的下界，不要求最后的比趋于一。取固定非负非零光滑紧支 $f,l$，$f$ 支在与零分离的环带，置 $w=v_R(f)$、$u=v_L(l)$。沿所需共同子列由[跨倍率比较 (2)](../saturation/dust/metric.md#结论)及[一般分量的替换](../arrival/transfer.md#宽纪录上的结论)，有
$$
                   B(w,w),\ B(w,u),\ B(u,u)\longrightarrow c>0.    \tag{2}
$$
具体地，两种同窗的收敛由该比较的纪录结论及[磁链](../tensor/apply.md#结论)改变窗形得到，内端极限为 $\lim \alpha_L b_L/g_L$。按[一访矩阵 (1)](../traceaxis/active.md#一访的矩阵)的距离，两尺度间的距离及各自同尺度改窗距离趋于零，故混合项也成立。内端有
$$
               g_d/g_L\le C(L/d)^\rho\qquad(1\le d\le L) .          \tag{3}
$$
可用[可积纪录的普通上界](../symmetric/exponential.md#设定和结论)。也可直接由一访下界的[单向比例](../twoplane/regular.md#结论)，在该页的 $B(d)$ 中用 (1) 的较小 $\rho$ 控制各项，得到 $g_d\lesssim g_L(L/d)^\rho$。

## 结论

对 $ab=wu,uu$，给定两臂后在余图上求矩。对固定光滑磁窗的任意多项式 $M$，
$$
       E_{ab}\!\left|\langle M(\Phi)\rangle_q
                         -E M(\mathbf X)\right|^p\to0
                                  \qquad (1\le p<\infty),            \tag{4}
$$
$\mathbf X$ 为各轴独立、协方差 $G$ 的高斯场。还令
$$
        C_{ab}(i,j)=E_{ab}\langle\Phi_i^Y\Phi_j^Y\rangle_q ,
$$
按边长 $1/L$ 的格盒作分片常数延拓。则对每一有界盒 $D$，
$$
             \boxed{\qquad
      C_{ab}\longrightarrow G(x-y)\quad\text{于 } L^2(D\times D).
                    \qquad}                                         \tag{5}
$$
这里 (5) 要求固定根在 $o$，绝对误差在取完路径平均之后读取。不是在 (4) 的光滑窗结论中直接把两个窗缩到单点。

## 固定切口的光滑磁矩

先按小邻域内的 $\psi(i/L)\ge0$ 平均切口，改变的是**未归一**权，最后除以总质量。设 $l_L=[l]_L$，$[l]_L(i)=L^{-3}l(i/L)/\sqrt{g_L}$。对 $wu$，等价于在 $w\to l_L$ 的一条桥上按定标时间 $L(\psi)$ 倾斜，定标分母 $m_L=L^3 b_L$。这里 $L(\psi)$ 沿用单弱端文章的时钟记号。取足够大的固定光滑磁窗 $F$，支配终端及所用测试，按 $G_{\rm lat}(w,[F]_L)$ 作分母。由[单弱端拼接 (2)](../unmarked/extra/weak.md#结论)，未倾斜时的绝对误差趋零，且各固定阶高矩一致有界，由将全部受控磁腿及普通终端放大到同窗后用该文 (4) 可得。用[时间高矩](../arrival/mark.md#固定数目的普通编号有时间高矩)即可乘 $L(\psi)$。固定小邻域时该倾斜的总质量有正下界。确实
$$
     G_{\rm lat}(w,[F]_L)\asymp g_L^{-1/2},\qquad
     G_{\rm lat}(o,l_L)\asymp\sqrt{g_L},\qquad
                m_L\asymp L^3 g_L,
$$
且 $B_i(w,u)\gtrsim1$ 在原点充分小的定标邻域成立。最后一点用 (2) 及两窗的平移误差，$B_i$ 表示改根到 $i$。$uu$ 用两端都是 $l_L$ 的同一证明，分母为常数量级。

去掉根平均时，先对绝对误差截断。将根从 $i$ 平移回 $o$，当 $|i|\le\delta L$ 时端窗平移在路径总变差中的代价为 $O(\delta)$，由光滑性及 $B(a,b)\le G_{\rm lat}(o,a)G_{\rm lat}(o,b)$ 即得。所测的每个磁窗也移动了至多 $\delta$，其差被 $C\delta$ 乘固定非负大窗控制。固定根下对该大窗磁矩有一致高矩。证明时在余图上将轴转到 $X$，窗均放大到同一非负窗，再如[余图放开接合 (9)](window.md#固定一组相邻环)在原图上乘 $z_o^2\bar z_a\bar z_b$ 计费。按[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)只抽出四枚特殊标号，每枚 $o$ 接一普通磁窗付 $O(\sqrt{g_L})$，每枚特殊终端付 $O(1/\sqrt{g_L})$，根与终端直接相接付 $O(1)$，因两种特殊标号各两枚，总费用有界。余下为固定阶真空磁矩。此论证也适用于 $ww$ 及端窗的小平移。故可先送格距，再送 $\delta\to0$，最后移去截断，得到 (4)。

## 用近反射范数估计远腿

对 $ab=ww,wu,uu$ 都有
$$
           0\le C_{ab}(i,j)\le
                C_D\big(L/(1+|i-j|)\big)^\rho\qquad (i/L,j/L\in D).
                                                                    \tag{6}
$$
按[平面重染 (5)](window.md#两个二阶界)取 $d=1$，用 (3) 和两窗在内盒的一荷上界即可。故要证 (5)，可在三个位置 $0,x,y$ 的第一坐标互离的紧区工作。剩余窄带的二阶代价由 $2\rho<3$ 一致消去。

对 $uu$，$C_{uu}$ 在这种紧区上等度连续，格点变量理解为网格上的趋近。确实由 $Y$ 与平面正交，
$$
       C_{ab}(i,j)=
        \frac{\langle z_o^2\bar z_a\bar z_b
                              \Phi_i^Y\Phi_j^Y\rangle}{2B(a,b)}.
$$
$uu$ 的根是单个无迹点张量，终端是两枚普通窗，其余为互离磁点。用[点槽和普通窗](../arrival/point.md#磁窗与点槽的共同极限)的分离连续极限即可。常数均受 (1)–(2) 控制。

对 $wu$，令
$$
          Z_{ij}=\frac{z_o^2}{g_L}
                       \big(\sqrt{g_L}\,\bar z_u\big)\Phi_i^Y\Phi_j^Y.
$$
在含全部内标签的盒外，选 $A L$ 距离的六个坐标反射面，取 $A$ 为足够大的固定数。$Z_{ij}$ 关于内部颜色旋转有荷一，故均值零。以 $M(\cdot)$ 记六个反射范数的最大值，复值使用共轭。若 $i/L,\tilde i/L\to x$ 且 $j/L,\tilde j/L\to y$，三位置在每个坐标上均互离，则
$$
                   M(Z_{ij}-Z_{\tilde i\tilde j})\to0 .
$$
每个平方展开为四个纯内尺度的真空分离词。对所选大反射面，原侧与镜侧第一坐标未必全部互离。可直接在坐标反射的法向要求原侧三点该坐标互离，对六个面同时只须先去掉三种坐标的窄带。此时[分离混色词](../arrival/point.md)给四项的共同极限，根用 $b_L/g_L=O(1)$。下文均在这个较小紧区上应用。

令 $Z=Z_{ij}-Z_{\tilde i\tilde j}$。对每一外点用[近反射范数的远处预测 (1)](../../continuity/prediction.md#结论)及反射 Cauchy，得到
$$
            |\langle Z\bar z_w\rangle|
             \le C\sqrt{L/R}\,\sqrt{g_R}\, M(Z)\sum_k w(k)
             \le C\sqrt{L/(R g_R)}\,M(Z).
$$
这里 $w$ 支在固定外环带，$\sum w(k)\lesssim1/g_R$，远端普通点的反射范数用[固定倍率比较](../twoplane/regular.md)。乘回 $\sqrt{g_L}$，由 (1) 得 $C_{wu}(i,j)-C_{wu}(\tilde i,\tilde j)\to0$。这一步保留了 $Z$ 的近反射范数，实际位置的二阶范数一般大得多。

由 (4) 弱极限为 $G$。上述等度连续性与 (6) 给分离紧区上一致收敛，再移去全部窄带即得 (5)。

## 两份表的重叠

给非负光滑紧支 $\chi$，$\lambda_i=\chi(i/L)/(L^3 g_L)$。两份独立抽样各取 $ww,wu,uu$ 中一种。若两份的平均磁核都弱收敛到 $G$，且至少一份满足 (5)，则
$$
             V_\lambda=\sum_i\lambda_i Y_i Y_i'
$$
可在二阶范数中由光滑磁窗乘积逼近。这里弱收敛只需对每对固定光滑磁窗，(6) 使其也在 $L^2$ 弱收敛。具体令 $C_1,C_2$ 为两核，则
$$
      E V_\lambda^2=\frac{1}{4L^6}\sum_{ij}
                           \chi(i/L)\chi(j/L)C_1(i,j)C_2(i,j)
       \longrightarrow \tfrac14\int\chi(x)\chi(y)G(x-y)^2\,dx\,dy .
$$
改用分片常数积分时按格盒取 $\chi$。与 $\Phi(a)\Phi'(b)$ 的交叉矩同理，因为至少一份核强收敛。独立高斯场的相应二次乘积 $\frac12\int \chi\,\mathbf X^Y\mathbf X'^Y$ 在 $G^2$ 局部可积时是光滑乘积的二阶极限，按这三个二阶公式即得所述逼近。所有上述结论对有限多个正交余图色可同时使用，门槛仍是至少一份核强收敛。
