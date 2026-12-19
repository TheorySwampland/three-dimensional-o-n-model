# 用同一转移的谱乘子估计单点交换子

[单点散射](../../ising-iii/plateau/gate.md)在有限态 Hilbert–Schmidt 空间给出逐点几何衰减。这里使用完全正映射保存一项算子值余量。全程只用原耦合上的正转移，可得到一段参数范围内的**算子范数**局域性。本页判据尚未包括三维各向同性临界点。一般谱乘子恒等式不依赖二值性，定量结论用到了 Ising 单点矩阵。

关于临界 Ising 已有的算子范数局域性，可对照[公开证明第 17 章定理 17.3、17.4](https://hexagonmath.org/pdf/2612.02399v2#page=103)。下文给出另一种证明机制，尤其保留了同一背景中的算子值余量。对该余量的更强利用见[单点谱余量](../../ising-iii/plateau/sharpen.md)。

## 结论

取有限正方格子图上的层 Hilbert 空间，每点为 $\mathbb C^2$。写
$$
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
R=ZX=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
以下 $X$ 是 Pauli 矩阵，$R$ 是反自伴酉矩阵。取
$$
V=e^{\gamma\sum_x X_x},\quad
B=\sum_{xy} J_{xy}Z_x Z_y,\quad
T=e^{B/2}Ve^{B/2},\quad H=-\log T,\quad
e^{B/2} V^{1/2}=T^{1/2} Q.
$$
$Q$ 为酉算子。$\gamma>0$，竖向 Ising 耦合满足 $\tanh\gamma=e^{-2\beta_{\rm v}}$，忽略的标量只改变 $H$ 的常数项。写 $b=\sup_x\sum_{y\sim x}|J_{xy}|$。若
$$
\boxed{\qquad
\sinh^2\gamma\,\sinh^2(2b)<3,
\qquad}
\tag{1}
$$
则对任意单点算子 $W$，$[H,W]$ 具有算子范数一致有界及指数局域性。具体地，若 $W$ 支在 $z$，$E_S$ 记对 $S$ 外各点取归一化部分迹再补恒等，则
$$
\|[H,W]\|\le C\|W\|,\qquad
\|[H,W]-E_{B_l(z)}[H,W]\|\le C e^{-a l}\|W\|.
\tag{2}
$$
$C,a>0$ 可依赖参数和 (1) 的严格余量。由此存在分解
$$
H-\mathrm{tr}(H)I=\sum_x H_x,\quad
\|H_x\|\le C,\qquad
\|H_x-E_{B_l(x)}H_x\|\le C e^{-a l},
\tag{3}
$$
$\mathrm{tr}$ 为归一化迹。这两式与层大小无关。各向同性 $\beta=0.1$ 时 (1) 的左端小于二，故范围非空。

## 完全正映射与精确余量

对任意有限维严格正的 $T$，令
$$
u=\tfrac12(s+\operatorname{ad}\log T),\quad
M_s=-\tanh u,\quad N_s=\operatorname{sech}u,\quad
\mathcal D=N_0,\qquad s\in\mathbb R .
$$
这里 $\operatorname{ad}A(W)=[A,W]$，谱函数作用在算子空间上。在 $T$ 本征基中，它们逐项作用于 $u_{ij}=(s+\log t_i-\log t_j)/2$，$t_i$ 是 $T$ 的本征值。由
$$
N_s(W)=\int_{\mathbb R}\operatorname{sech}(\pi t)e^{ist}T^{it}WT^{-it}\,dt
$$
可见 $\mathcal D$ 为保幺完全正映射，$\|N_s(W)\|\le\|W\|$。积分式可由 $v=e^{2\pi t}$ 后的 Euler 积分直接得到。定义 $|W|^2=W^*W$，则
$$
\boxed{\quad
\mathcal D(|M_s W|^2)+|N_s W|^2=\mathcal D(|W|^2).
\quad}
\tag{4}
$$
证明是固定输出行 $i$，对任意两列 $j,k$ 用
$$
(1-\tanh u_{ij}\tanh u_{ik})\operatorname{sech}(u_{ij}-u_{ik})
=\operatorname{sech}u_{ij}\operatorname{sech}u_{ik}.
$$
所以 $M_s$ 在 $\|W\|_{\mathcal D}=\|\mathcal D(|W|^2)\|^{1/2}$ 下是收缩。这个范数不超过算子范数，却控制 $W$ 作用在任意单一能量层中的单位向量，包含真空。式 (4) 还保留了一个按普通算子范数读出的正项。它不要求 $M_s$ 在普通算子范数下收缩。

令 $c=\cosh\gamma$、$d=\sinh\gamma$，并置
$$
p=\frac{\sinh2\gamma}{\cosh(2u)+\cosh2\gamma},\qquad
m_1=\frac{\sinh(2u)}{\cosh(2u)+\cosh2\gamma}.
$$
若 $A=p L$、$F=m_1 L$，则有第二个精确等式
$$
\mathcal D(|L|^2-|F|^2)
=\mathcal D(|A|^2)+\frac{|\cosh(u)A|^2}{d^2}
 +\frac{|\sinh(u)A|^2}{c^2}.
\tag{5}
$$
事实上对实数 $v,w$，
$$
\frac{(1-m_1(v)m_1(w))\operatorname{sech}(v-w)}{p(v)p(w)}
=\operatorname{sech}(v-w)
 +\frac{\cosh v\cosh w}{d^2}+\frac{\sinh v\sinh w}{c^2}.
$$
同上逐行使用即可。

## 同一背景的交换子

以下固定 $Y=M_s W$ 和 $U=N_s W$。对任意 $P$ 定义
$$
C_T(P)=\tfrac12(T^{1/2}PT^{-1/2}+T^{-1/2}PT^{1/2}),\qquad
S_T(P)=\tfrac12(T^{1/2}PT^{-1/2}-T^{-1/2}PT^{1/2}).
$$
若 $[P,W]=0$，则
$$
\cosh(u)[P,Y]=[S_T(P),U],\qquad
\sinh(u)[P,Y]=[C_T(P),U].
\tag{6}
$$
确实 $\cosh(u)Y=-\sinh(u)W$，$\sinh(u)Y=U-\cosh(u)W$。用 $e^{\pm u}$ 对交换子分配左右相似变换，含 $W$ 的两项分别合并为 $-\sinh(u)[P,W]$、$-\cosh(u)[P,W]$。

回到 Ising，令 $B_x=\sum_{y\sim x}J_{xy} Z_y$，$C=\cosh B_x$，$S=\sinh B_x$。在 $W$ 到 $x$ 的距离至少为二时取
$$
A=[Z_x,Y],\quad L=[X_x S,Y],\quad F=[R_x C,Y],\quad
P_0=[X_x C,Y],\quad G=[R_x S,Y].
$$
有
$$
\boxed{\qquad A=pL,\qquad F=m_1 L,\qquad P_0=\tanh(u) G .\qquad}
\tag{7}
$$
事实上写 $\mathcal R=e^s\operatorname{Ad}_T=e^{2u}$，有 $\mathcal R(W+Y)=W-Y$。只要 $P$ 和 $TPT^{-1}$ 都与 $W$ 对易，便有
$$
[TPT^{-1},Y]=-\mathcal R[P,Y].
$$
对 $P=Z_x$ 和 $P=T^{-1}Z_xT$ 使用，得
$$
(\mathcal R+\cosh2\gamma)A=\sinh2\gamma(F+L),\qquad
(\mathcal R^{-1}+\cosh2\gamma)A=\sinh2\gamma(L-F).
$$
这里用 $e^{\gamma X}Ze^{-\gamma X}=Z\cosh2\gamma-R\sinh2\gamma$ 和
$e^{Z_xB_x/2}R_x e^{-Z_xB_x/2}=R_x C+X_x S$。相加相减给前两式。对 $P=X_x C-R_x S$，有 $TPT^{-1}=X_x C+R_x S$，故 $P_0+G=-\mathcal R(P_0-G)$。

记 $\widetilde D=Q D Q^*$。由于
$$
T^{\pm1/2}Z_x T^{\mp1/2}= c\widetilde Z_x\mp d\widetilde R_x,
$$
(6) 给出 $\cosh(u)A=-d[\widetilde R_x,U]$、$\sinh(u)A=c[\widetilde Z_x,U]$。又
$$
N_s G=\cosh(u)G-\sinh(u)P_0=-[\widetilde X_x,U].
$$
最后一步使用上述 $P=X_xC-R_xS$，因 $T^{1/2}P T^{-1/2}=\widetilde X_x$，$T^{-1/2}(X_xC+R_xS)T^{1/2}=\widetilde X_x$。按 $e^{\pm u}$ 展开时，$[\widetilde X_x,\cosh(u)W]=0$，由两端 $P,TPT^{-1}$ 均与 $W$ 对易可见。

综上定义
$$
\Lambda_x=\sum_{D\in\{X,Z,R\}} |[\widetilde D_x,U]|^2,\qquad
\Delta=|L|^2+|G|^2-|P_0|^2-|F|^2.
$$
由 (4)、(5)、(7) 有真正的算子恒等式
$$
\boxed{\qquad
\Lambda_x+\mathcal D(|A|^2)=\mathcal D(\Delta).
\qquad}
\tag{8}
$$
若用任意矩阵 $Y$ 代替 $M_s W$，不再有这个正性。$T$ 在这些计算中从未因移动 $x$ 而改变。

## 单点正项与邻点代价

令 $j_x=\|\Lambda_x\|^{1/2}$，$a_x=\|[Z_x,Y]\|$。由 (6) 及 $\|N_s\|\le1$，
$$
a_x\le d\|[\widetilde R_x,U]\|\le d\sqrt{2/3}\ j_x
\quad(x\notin\operatorname{supp} W).
\tag{9}
$$
第二步只用二维 Pauli 代数。把 $Q^*UQ$ 写在 $R_x$ 本征基中，非对角块记为 $B_{12},B_{21}$。$[\widetilde R_x,U]$ 的范数为两块范数最大值的二倍。另两种 Pauli 可用两个交换该基的标准 Pauli 矩阵来计算，因正交基变换不改交换子平方和。在每个单点本征子空间中，三者平方和的对角块至少为相应出射非对角块的 $6 B_{ij}^* B_{ij}$。具体地，$R$ 给系数四，两个交换矩阵合计再给两种非对角块各二，另有非负的对角差平方项。故 (9) 成立。

令 $Y_e=(Y+Z_x Y Z_x)/2$，$Y_o=(Y-Z_x Y Z_x)/2$，$E=X_x Y_e X_x$，$O=X_x Y_o X_x$。有
$$
\frac{\Delta}{2}
=|\sinh(\operatorname{ad}B_x)E|^2
 -|Y-\cosh(\operatorname{ad}B_x)E|^2
 -\cosh(\operatorname{ad}B_x)(O^* O).
\tag{10}
$$
证明是用 $X_x^* L=S Y-(E+O)S$、$R_x^*G=SY-(E-O)S$，对 $P_0,F$ 用 $C$ 代替 $S$。两项平方和除二后分别是 $|SY-ES|^2+|OS|^2$ 与 $|CY-EC|^2+|OC|^2$。对前两个相减的平方作左乘双曲变换 $\begin{psmallmatrix}C&-S\\-S&C\end{psmallmatrix}$ 即得 (10)。

还可以先吸收最后一项中的非正映射。记 $M_x(Y)=E$，$C_*=\cosh(\operatorname{ad}B_x)$，$S_*=\sinh(\operatorname{ad}B_x)$。由
$C_*(O^*O)=|C_* O|^2-|S_* O|^2$ 以及 $M_x$ 等于 $X_x,R_x$ 两种酉共轭的平均，
$$
\frac{\Delta}{2}=M_x(|S_*Y|^2)-|Y-C_* E|^2-|C_* O|^2.
$$
用 $\|[B_x,Y]\|\le b\max_{y\sim x} a_y$ 和 $\|\operatorname{ad}B_x\|\le 2b$，按幂级数得
$\|S_*Y\|\le\tfrac12\sinh(2b)\max_{y\sim x}a_y$。由 (8)、(9) 及完全正性，
$$
3j_x^2\le d^2 \sinh^2(2b)\max_{y\sim x} j_y^2 .
\tag{11}
$$
在 (1) 下有严格收缩。所有点上 $j_x\le2\sqrt3\|W\|$，所以 $j_x\le C e^{-a\operatorname{dist}(x,\operatorname{supp}W)}\|W\|$，对全部实 $s$ 一致。

## 从交换子返回 $H$

对任意单点 $P_x$，$Q^*S_T(P_x)Q$ 支在该点及紧邻，因为
$$
Q^* T^{1/2}P_x T^{-1/2} Q
=V^{1/2}e^{B/2}P_x e^{-B/2}V^{-1/2}
$$
只使用接触 $x$ 的边和至多五个单点转移。逆向同理，故其 Pauli 展开系数绝对和至多 $C\|P_x\|$。由 (6) 及乘积交换子公式，在远处有
$$
\|[P_x,M_s W]\|\le C\|P_x\|\sum_{y:\operatorname{dist}(x,y)\le1} j_y .
$$
从而得到普通算子范数下的指数局域性。最后使用
$$
[H,W]=\tfrac12\int_{\mathbb R} (M_s W+\tanh(s/2)W)\,ds .
$$
尾部在算子范数下由
$$
M_s-I=-e^{s/2} N_s\operatorname{Ad}_{T^{1/2}},\qquad
M_s+I=e^{-s/2} N_s\operatorname{Ad}_{T^{-1/2}}
$$
分别控制负端和正端。对单点 $W$，两种半步共轭均有上段的一致范数界。故先把积分截到 $|s|\le\operatorname{dist}(x,z)$，再使用尾界，得到 $\|[P_x,[H,W]]\|\le C e^{-a\operatorname{dist}(x,z)}\|P_x\|\|W\|$，减小 $a$ 吸收多项式因子。对单点酉群平均得到去除该点非平凡分量的估计，再按正方格的体积增长求和，即为 (2)。

记 $P_x^0$ 为对第 $x$ 点作归一化部分迹再补恒等，$Q_x^0=I-P_x^0$。由酉群平均及 (2)，$Q_x^0 H$ 一致有界且 $\|Q_y^0 Q_x^0 H\|\le C e^{-a\operatorname{dist}(x,y)}$。使用[局部加和公式](../../ising-iii/plateau/modular.md#返回对数及其局部加和)
$$
H_x=\int_0^1\prod_{y\ne x}(P_y^0+tQ_y^0)\,Q_x^0 H\,dt.
$$
各因子是对易的凸组合收缩，故保留上述指数界。每个非空支撑 $S$ 的分量在 $x\in S$ 处各取 $1/|S|$，求和即证 (3)。这里的范数是算子范数。参数范围的限制来自 (10) 后丢弃的负项与对剩余项取的统一上界。

## 带更宽谱平均的矩阵不等式

(4) 可以与[单点散射](../../ising-iii/plateau/gate.md)的两个分量联用。令 $l\ge1$，
$$
\mathcal D_l=\operatorname{sech}(l\operatorname{ad}\log T/2),\quad
q_l=\cos(\pi/(2l)),\qquad
a_l=\frac{\sinh2\gamma}{\sqrt{\sinh^22\gamma+2q_l\cosh2\gamma+2q_l^2}} .
$$
则对任意两个算子 $J,K$ 有算子序
$$
\mathcal D_l(|m_1 J+pK|^2)
\le\mathcal D_l(|J|^2+a_l^2|K|^2).
\tag{12}
$$
系数由 $a_1=1$ 降到极限 $\tanh\gamma$。这里谱平均变宽，同时对能量差的抑制增强。单凭 (12) 不能不付代价地把不同背景的范数相互替换。

为证 (12)，固定一行 $i$，写 $v_j=u_{ij}$、$z_j=\tanh(l v_j)$。则
$$
\operatorname{sech}(l(v_j-v_k))
=\frac{\sqrt{1-z_j^2}\sqrt{1-z_k^2}}{1-z_j z_k}.
$$
在单位复盘取 $v=\operatorname{arctanh}(z)/l$，有 $|\Im v|<\pi/(4l)$。向量 $f(z)=(m_1(v),p(v)/a_l)^t$ 解析且范数至多一。事实上令 $C=\cosh2\gamma$，则
$$
|\cosh2v+C|^2-|\sinh2v|^2
=\sinh^22\gamma+2C\cos(2\Im v)\cosh(2\Re v)+2\cos^2(2\Im v).
$$
因此从标量 Hardy 空间到二分量 Hardy 空间的乘法 $g\mapsto f g$ 为收缩，这由各同心圆上的平方积分直接得到。将 $I-M_fM_f^*\ge0$ 应用于再生核 $k_z(w)=(1-\bar z w)^{-1}$ 乘任意二分量向量的有限和，得到
$$
\left(\frac{I-f(z_j) f(z_k)^*}{1-z_j z_k}\right)_{j,k}\ge0 .
$$
对每个输入列附上 $\sqrt{1-z_j^2}$ 以及对应的 $J_{ij},a_l K_{ij}$，再按输出行求和即为 (12)。

## 两个有界磁场的双曲正切乘子

设 $D$ 自伴，$\|D\|\le r$，$t=\tanh(r/2)\le1/\sqrt3$。左、右乘记 $L_D,R_D$。则
$$
\big\|\tanh((L_D\pm R_D)/2)\big\|_{\mathrm{op}\to\mathrm{op}}
\le\tanh r .
\tag{13}
$$
这是一般有限维自伴矩阵的普通算子范数界。若 $r=0$ 结论平凡。置 $k(a,b)=(a+b)/(1+ab)$，$d=k(t,t)$，$q(a)=(t^2-a^2)/(1-a^2t^2)$。对 $a,b\in[-t,t]$ 有
$$
k(a,b)=\frac{k(a,t)k(t,b)-k(a,-t)k(-t,b)}{d}
       +q(a)q(b) k(a,b).
$$
且
$$
\frac{k(a,t)^2+k(a,-t)^2}{d^2}+q(a)^2\le1.
$$
清分母后，左减右的分子关于 $a^2$ 是凸二次式，在 $a^2=t^2$ 为零，在 $a=0$ 的符号为 $3t^4+2t^2-1\le0$。迭代第一恒等式，因 $0\le q(a)\le t^2$，$k(a,b)/d$ 是两个单位球内向量的内积。具体地，左端向量依次取 $q(a)^n(k(a,t),k(a,-t))/d$，右端取 $q(b)^n(k(t,b),-k(-t,b))/d$。在 $D$ 的谱基中用 $a=\tanh(D_i/2)$、$b=\pm\tanh(D_j/2)$ 即为 (13) 的乘子。内积分解给出的逐项乘法是 $J\mapsto V^*(J\otimes I)W$，其中 $V,W$ 均为收缩，故得范数界。
