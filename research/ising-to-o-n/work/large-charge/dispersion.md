# 同化学势双流的源端位移与可见能隙

考虑三维最近邻铁磁 XY 在 $\beta_\chi$，记
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\quad
 M(h)=\langle\cos\theta_0\rangle_h,\quad
 \rho(h)=\tfrac12 h^2\sum_x x_1^2K_h(x),\quad Q(h)^2=\rho(h)^3/(hM(h)).
$$
这些量在全格齐次正场自由穷竭下定义。用[倾斜磁化](detachment.md)中的记号 $F(v,h)$ 表示化学势 $v$、齐次场 $h$ 时相对于两参数全零的单位体积增压，$g(v)=F(v,0)$。

## 假想无界纪录上的结论

如 $g(\mu)/\mu^3$ 无界，可按[特征线](characteristic.md)选 $\mu\downarrow0$，使
$$
 G=g(\mu),\qquad T=G/\mu^3\to\infty,\qquad
 g(b\mu)\le b^3 G\quad(1\le b\le1/\mu).
$$
选 $h>0$ 使 $h M(h)=G$。这里讨论 $Q(h)\le C_0$ 的情形，只要求这列场的界。置
$$
 L=\log T,\qquad d=\lceil G^{-1/3}L^{1/5}\rceil .
$$
在有限方截面上暂把两横向边界各以一排普通边接成周期，时间无穷。记截面点数为 $N$，$K$ 为这组横向边的真实层传递算子，$Q_{\rm rot}$ 为整层荷。令
$$
 A_{v,h}=e^{hX/2}\,e^{vQ_{\rm rot}}K\, e^{hX/2},\qquad
 X=\sum_x\cos\theta_x,\quad Y=\sum_x\sin\theta_x .
$$
$e^{vQ_{\rm rot}}K$ 按共同谱定义。记 $\lambda$ 和 $\psi$ 为 $A_{v,h}$ 的最高特征值和单位首向量。定义可见能隙 $m_{v,h}^{(N)}$ 为 $-\log(A_{v,h}/\lambda)$ 在 $Y\psi$ 谱测度支撑的最小值。以下给出常数 $c,C,B>0$，只依赖临界模型和 $C_0$。沿上述序列对每个充分小的 $\mu$，在一切充分大的横截面上，存在 $v\in[\mu,B\mu]$ 满足
$$
 \boxed{\qquad m_{v,h}^{(N)}\le C\mu/L^{1/5}.\qquad}                     \tag{1}
$$
特别地，这里施加的是两种压强同阶的场。仅由源数及倾斜压力的曲率得到的尺度为 $O(\mu)$。这个正场可见能隙不等于零场柱上的 $E_1$。

更详细地，对 $t\ge1$ 记
$$
 a_t=\frac{h^2}N\langle Y\psi,(A_{v,h}/\lambda)^tY\psi\rangle\ge0 .
$$
它在下文有同一化学势两份流的**差方向**源间开路解释。对上述 $v$ 有
$$
 \boxed{\qquad
  \sum_{t\ge 2d}a_t\le C G L^{-2/5},\qquad
  \sum_{t\ge1}t^2a_t\ge cG/\mu^2 .
 \qquad}                                                              \tag{2}
$$
第一式对整个 $[\mu,B\mu]$ 成立。特别地，在 $t\le c_1 L^{1/5}/\mu$ 的区间取 $c_1$ 充分小，至多承担第二式下界的一半。前文[长路估计](detachment.md)涉及单份倾斜流中的配对和净流一阶矩。这里的位移来自两份同倾斜流，给出实传递谱的二阶矩信息。

## 三种协方差

先在时间、横向均周期的有限图中计算。每点向共同固定角标签添加一条场边，按同一约定定向。记 $I_v$ 为偏移 $v$ 的 Fourier 净流，$n_i$ 为 $i$ 处场边的无向重数，$F_\Lambda$ 为同一有限图的压强增量。任意实数列 $f=(f_i)$ 用作场边的测试，令
$$
 V_v(f)=\operatorname{Var}\big(\textstyle\sum_i f_i I_v(i)\big),\qquad
 p_v=\mathbb E_v n_i=h\partial_h F_\Lambda(v,h).
$$
这里 $I_v(i)$ 只读场边，极限前 $p_v$ 由平移不变性与位置无关。

第一种合并取两份 $v,0$。按[无向重数读数 (1)–(2)](inference.md)，在合并无向重数 $M$ 下令 $j_c$ 为场边副本 $c$ 在和方向中的条件符号均值，$i(c)$ 为其格点。则
$$
 V_v(f)-V_0(f)
   =\operatorname{Var}\big(\textstyle\sum_c f_{i(c)}j_c\big),\qquad
 \mathbb E\sum_{c:i(c)=i} j_c^2=p_v-p_0 .                               \tag{3}
$$
如果改为两份均为 $v$，差方向在给定无向重数后是均匀的平衡定向，因两份偏移只加权和方向。在差方向上对每个内部点均匀配对入、出半边，标签处不配对。给定无向配对，源间开路独立公平定向。因此有非负平移不变核 $b_v(i,j)$，满足
$$
 V_v(f)=\tfrac12\sum_{i,j} b_v(i,j)(f_i-f_j)^2,\qquad
 \sum_j b_v(i,j)=p_v.                                                  \tag{4}
$$
具体地，$b_v(i,j)$ 等于从 $i$ 开始、另一端位于 $j$ 的有序源端对数的期望除以二。每条开路按两个方向各计一次，允许终点同址。给定配对，每条路对两份差流测试的方差贡献为端点差的平方，差流方差又是单份的两倍，故系数如上。特别地，不同点之间有 $b_v(i,j)=-\operatorname{Cov}(I_v(i),I_v(j))$。

## 小盒里的副本数

设 $f$ 支撑在 $D$，$|f|\le1$，$n$ 记两份 $v,0$ 在 $D$ 的场边总副本数。对任意 $k\ge1$，
$$
 0\le V_v(f)-V_0(f)
 \le k|D|(p_v-p_0)+ C\exp[-k/2+C|D|(p_v+p_0)] .                        \tag{5}
$$
事实上在 $n\le k$ 时，(3) 的平方由 Cauchy 不等式至多为 $k\sum_{i(c)\in D}j_c^2$。补集上用 $n^2$。下面证明控制补集所需的指数矩。

先取一份流。在每点用 $a_i z_i+b_i\bar z_i$ 表示源，初值 $a_i=b_i=h/2$。正向源副本数 $n_+$ 的指数矩 $\mathbb E e^{2n_+}$ 对应把 $D$ 内的 $a_i$ 乘 $e^2$。对数配分关于各 $a_i$ 的任意二阶混合导数非正。[同号源的稳定多项式论证](taper.md)也适用于当前的非对称有向边权。为说明这一点，先按[匹配逼近](../sector/matching.md)用 $\prod_{j\le m}(1+c_j a_i b_i)$ 逼近每点先验。在正、负克隆之间的每根有向耦合都有非负边权，包括带 $e^{\pm v}$ 的时间边。等价地对源多项式作用 $\exp(J\partial_{a_i}\partial_{b_j})$，$J\ge0$。这保留右半平面稳定性，亦可直接用[匹配递推 (3)](../embedding/magnetic.md)，当全体单体权实部为正时删点配分比的实部为正，逐点归纳即无零点。此处各项仍保持正负总次数相等，故把 $a$ 变成 $-\mathrm i x$、$b$ 变成 $\mathrm i/y$，再乘足够次的 $y$ 清分母，得到非负系数的实稳定多项式。按同号源比较在正实点应用对数混合导数非正，最后去掉截断。

因此沿 $a_i$ 的增量线段用初始切线，
$$
 \log\mathbb E e^{2n_+}\le (e^2-1)\mathbb E n_+ .
$$
负向同理。对两方向用 Cauchy 不等式，合并两份独立流，得 $\mathbb E e^n\le \exp[C|D|(p_v+p_0)]$。在 $n>k$ 用 $n^2\le C e^{n-k/2}$ 即证 (5)。

## 传递极限

给出由 (4) 读出 $a_t$ 的步骤。固定横截面和 $h>0$。$A_{v,h}$ 正且紧，平方可迹。实 $v$ 上自伴，层 Fourier 基的矩阵元严格正，故最高本征值单重。有限参数区间内可用 Bessel 级数的阶乘尾控制时间核及其导数，因此 $A_{v,h}$ 在 $v$ 附近解析。由首投影或局部解析谱分离，时间周期长度趋于无穷后
$$
 F_N(v,h)=N^{-1}\log\big(\lambda/\lambda_{0,0}\big)
$$
并有任意固定阶的导数收敛。这里 $\lambda_{0,0}$ 是同截面无场无偏移的首值。对应 $A_{v,h}$ 的 $\psi$ 可以取 Fourier 系数实正，$Y$ 在该基中是纯虚反对称矩阵，故 $\langle\psi,Y\psi\rangle=0$。

在两不同时间层对场边偏移求混合导数，插入的两个单点因子各为 $\pm\mathrm i h\sin\theta$，两处符号相同。保持一端的横向位置固定，另一端在整层求和并用横向平移不变性，依 (4) 即得
$$
 \sum_{j:j_1=t} b_v(0,j)=a_t \quad(t\ge1)
$$
以及负时间的对应等式。总和 $2\sum_{t\ge1}a_t\le p_v$。此后 $p_v$ 代表时间极限 $h\partial_h F_N(v,h)$。

还需
$$
 \sum_{t\ge1} t^2a_t=\partial_v^2 F_N(v,h).                                \tag{6}
$$
为排除环绕项，改用时间自由柱，固定横截面。给每个场边读数乘时间坐标，得总时间净流或其相反数，由内部守恒即见。对自由柱也有 (4)，故总时间净流方差除以体积恰为按时间差平方加权的源端和。其压强二阶导数趋于 (6) 的右边，因为自由端向量的 Fourier 坐标严格正，对首向量投影非零。对每个固定时间差，柱内深处的源端协方差趋于上述首态读数。其余时间差可一致截尾。确实对两个层间的 $t$ 次传递，以最高特征值归一化后替换为首投影，矩阵元误差 $O_{N,v,h}(e^{-c_{N,v,h}t})$，两端余下的传递范数至多一，场插入有界，归一化分母有统一正下界。首投影项在协方差中相消，亦可将两点与无插入配分矩阵元组成二阶行列式，秩一项行列式为零。故时间差平方仍可和。这一截尾只需在固定截面、场与偏移下成立。此即 (6)。

最后放大横截面得 $F_N\to F$。尽管这里临时使用横向周期，添加闭合边在每层只引入一个实乘算子，$A_{v,h}$ 的左右各乘同一个因子，范数及其逆范数至多 $e^{C\sqrt N}$。故单位体积压强与自由横截面之差趋零。$F_N$ 关于 $h$ 凸，见[传递联合凸性](../continuity/pressure.md)。逐点收敛在紧参数集内局部一致。取向前场差商，按[倾斜磁化 (1)–(2)](detachment.md)及 $\mu^2\rho(h)/G\le C_0^{2/3}T^{-2/3}$，对任意固定 $B$，一切充分大的横截面上一致有
$$
 0\le p_v-p_0\le C_B G/L,\qquad p_v+p_0\le C_B G
                    \qquad(\mu\le v\le B\mu).                            \tag{7}
$$
具体地，$p_0\to G$，任意 $v_N\to v$ 的上极限由 $h\partial_h^+ F(v,h)$ 控制，紧性即得一致性。

## 盒测试与可见谱

取 $f_i=(1-|i|_\infty/d)_+$。对所有 $|i|_\infty\le d/2$ 及 $|i_1-j_1|\ge2d$，有 $|f_i-f_j|\ge1/2$。按 (4) 的时间极限和平移不变性，
$$
 c d^3\sum_{t\ge2d}a_t\le V_v(f).
$$
对 $V_0(f)$ 有
$$
 \limsup_{N\to\infty} V_0(f)\le
 \tfrac12 h^2\sum_{i,j}K_h(j-i)(f_i-f_j)^2\le C d\rho(h).
$$
给出第一步所需的单向比较。实场时写 $m=\langle X_i\rangle$ 和 $C_{ij}=\operatorname{Cov}(X_i,X_j)$。在有限周期图上有 $C_{ij}\ge0$，$\sum_j C_{ij}=\partial_h m$。对固定 $h>0$，$m$ 与 $\partial_h m$ 的迭代极限为 $M(h),M'(h)$。确实各周期图中 $m$ 是复场右半平面上局部一致有界的解析函数，见[半平面界](../lee/slit.md)。压强收敛和实轴凸性给 $m$ 的实轴收敛，正规族定理再给导数收敛。全格自由极限同样有 $\sum_j C_{ij}=M'(h)$，见[两终点公式](../lee/partner.md)。

对任意固定位置 $i,j$，先在周期图中删到含这两点的固定自由盒，再扩大该盒。由 Ginibre，$\langle X_iX_j\rangle$ 和 $\langle s_i\cdot s_j\rangle$ 的下极限至少为其全格自由读数。故 $C_{ij}$ 的下极限也至少为相应全格值。结合非负性及上述总和的极限，Fatou 对剔除 $j$ 的其余项给出匹配上界，所以纵向两点收敛。于是实场横向核的下极限至少为 $K_h(j-i)$。在 $V_0(f)=p_0\sum_i f_i^2-h^2\sum_{i,j} f_i f_j\langle Y_i Y_j\rangle$ 中利用 $f\ge0$ 和全格 Ward 等式即可。第二步用支撑体积、$1/d$ 的 Lipschitz 界及立方对称性。

现取 $k=C_1 L^{3/5}$，$C_1$ 足够大。由 $d^3 G\asymp L^{3/5}$，(5) 与 (7) 给
$$
 \sum_{t\ge2d}a_t\le C_B\left[
 \frac{\rho(h)}{d^2}+ k\frac{G}{L}
           +\frac{e^{-k/4}}{d^3}\right]\le C_B G L^{-2/5}
$$
在充分大的横截面上成立。第二步用了 $\rho(h)\le C_0^{2/3}G^{1/3}$。这就得到 (2) 的尾质量估计。

为选 $v$，置 $D_N(v)=F_N(v,h)-F_N(0,h)$。联合凸性和纪录性给 $D_N(2\mu)\le C_2 G$，而 $D_N(B\mu)\ge B^2G/2$ 对固定二进数 $B$ 及充分大截面成立。后者用了 $F(B\mu,h)-F(0,h)\ge g(B\mu)\ge B^2g(\mu)$，见[整数流超二次界](../continuity/cumulant.md)。选固定 $B$ 充分大。直接比较两条割线 $[\mu,2\mu]$ 与 $[2\mu,B\mu]$。后者斜率至少比前者大 $cG/\mu$。两次中值定理即给某个 $v\in[\mu,B\mu]$ 满足 $F_N''(v,h)\ge cG/\mu^2$。结合 (6) 得 (2) 第二式。

由 $2\sum_{t\ge1}a_t\le C_B G$ 且 $\mu d\to0$，短段 $t<2d$ 对二阶矩贡献为 $o(G/\mu^2)$。按 $Y\psi$ 的谱分解，每个 $a_t$ 分量是正系数乘 $e^{-mt}$，$m\ge m_{v,h}^{(N)}>0$。在 $t\ge2d$ 归一化后，几何级数给出二阶矩至多 $C(d^2+1/(m_{v,h}^{(N)})^2)$。故 (2) 两式合用即得 (1)。这未证明倾斜场下有相反方向的质量界，仍不能排除假想纪录。
