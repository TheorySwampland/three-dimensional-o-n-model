# 任意分量的条件圆周与纵向振幅

在三维最近邻零场单位球面模型上，固定 $2\le N<\infty$ 和 $0<\beta<\infty$。取平移遍历 Gibbs 态 $\nu$，磁化为 $m e$，$m>0$。记 $X=e\cdot s$、$Y=y\cdot s$，$y$ 为任一垂直于 $e$ 的单位向量。置
$$
 w_i=s_i-X_i e-Y_i y,\quad\mathcal W_y=\sigma(w_i:i\in\mathbb Z^3),\qquad
 Z_R(F)=R^{-5/2}\sum_{x\in Q_R}(F\circ\tau_x-\nu F).
$$
记 $[F]=0$ 表示 $Z_R(F)\to0$ 于二阶矩，单点多项式时等价于[长波的 Gram 向量](../../embedding/polynomial.md)为零。以 $\operatorname{Cov}_w$ 表示给定 $\mathcal W_y$ 的协方差，令
$$
 \mathcal B_R(F,G)=\nu\big(\operatorname{Cov}_w(Z_R(F),Z_R(G))\big).
$$
则任意 $N$ 都有
$$
 \boxed{\quad [X^2]=0\ \Longrightarrow\ \mathcal B_R(X^2,X^2)\to0
              \ \Longrightarrow\ \mathcal B_R(X,X)\to0 .\quad}            \tag{1}
$$
所以若 $[X^2]=0$ 而纵向波非零，后者必能由每一份删去纵轴与一条横轴后的全格投影记录渐近恢复。由[横向无迹比较](shear.md#条件纵向波)，$N\ge4$ 时中间项本身趋零，无需先证 $[X^2]=0$。更小的恢复记录见[单轴平方](recover.md)和[平稳替换](replace.md)。仍未对 $N\ge5$ 排除同时恢复。

## 在给定环境中分部积分

置 $\rho_i=\sqrt{1-|w_i|^2}$，由[条件齐向圆周律](../../embedding/charge-axis.md)，给定 $w$ 后，角度服从耦合 $\beta\rho_i\rho_j$ 的 XY 齐向边界极限。几乎处处各点 $\rho_i>0$。固定环境，先在有限齐向盒中计算。记
$$
 u_i=X_i^2/\rho_i^2,\quad r_i=X_i^2,\quad
 C_{ij}=X_i X_j,\quad B_{ij}=Y_iY_j,\quad F=X_a .
$$
$u$ 的先验为独立的 $\mathrm{Beta}(1/2,1/2)$。给定 $u$ 后，两组符号分别是带非负场的纵向与零场的横向铁磁 Ising，耦合乘上两端实际幅度。故 $u$ 满足 FKG 格条件，$F,C_{ij}$ 的条件均值非负递增，$B_{ij}$ 的条件均值非负递减。

对内点 $i\ne a$ 作[径向分部积分](../../embedding/association/longitudinal.md#一次径向分部积分)，并乘固定的 $\rho_i^2$，得
$$
 2\operatorname{Cov}_w(r_i,F)
 =\beta\sum_{j\sim i}\operatorname{Cov}_w
      ((\rho_i^2-r_i)C_{ij}-r_i B_{ij}, F).
$$
令 $D^+=r_i+(\rho_i^2-r_i)C_{ij}$、$D^-=r_i-r_i B_{ij}$。由两组条件符号不等式及 $u$ 的正关联，两者与 $F$ 的协方差均非负。故
$$
 0\le\operatorname{Cov}_w(D^+,F)
 \le(2/\beta+12)\operatorname{Cov}_w(r_i,F).                              \tag{2}
$$
记 $U_\epsilon=\min(1,(\rho_i^2-r_i)/\epsilon) C_{ij}$。$D^+-\epsilon U_\epsilon$ 和 $r_i+\epsilon U_\epsilon$ 的条件均值仍递增，条件方向协方差仍非负。故 $|\operatorname{Cov}_w(U_\epsilon,F)|\le (1+2/\beta+12)\epsilon^{-1}\operatorname{Cov}_w(r_i,F)$。没有除以 $\rho_i$ 的小量损失。对固定读数过给定环境的齐向极限。

## 条件双和

$\mathcal B_R$ 非负定，$\mathcal B_R(H,H)\le\operatorname{Var}_\nu Z_R(H)$。故 (1) 第一箭头直接成立。由[任意块最大相关](../../continuity/maximal.md)，支撑在半径 $l$ 的局部读数满足
$$
 \mathcal B_R(H,H)\le C(1+l)\|H\|_{L^2(\nu)}^2\qquad(R>l).                \tag{3}
$$
若 $\mathcal B_R(X^2,X^2)\to0$，则 $\mathcal B_R(X^2,X)\to0$。对 (2) 及其截断式在环境上平均，再对两个标记独立平移求和，$i=a$ 的 $O(R^3)$ 项可略去。因此 $\mathcal B_R(U_\epsilon,X)\to0$。因 $\rho_i^2-r_i=Y_i^2>0$ 几乎处处，用 (3) 令 $\epsilon\downarrow0$，得 $\mathcal B_R(C_{ij},X)\to0$ 对近邻成立。

对有限组旧边 $E$，记 $W=\exp(-\sum_E d_{ij} C_{ij})$，$0\le d_{ij}\le\beta/2$。有
$$
 |\operatorname{Cov}_w(W,F)|
 \le C_E\sum_{ij\in E}d_{ij}\operatorname{Cov}_w(C_{ij},F).                 \tag{4}
$$
按[有限降耦合](../../embedding/association/longitudinal.md#降低纵向块的有限组键)的证明，给定 $u,w$，把原证中的两端幅度积改为 $\rho_i\rho_j\sqrt{u_i u_j}$。沿线段降低纵向边，任意两条方向边的协方差仍受原来的 $e^{2\sum_E d_{ij}}$ 倍控制，因为条件 Ising 耦合减少量不超过 $d_{ij}$。对 $u_i$ 的耦合导数非负且也只会变小。故条件均值与条件协方差两部分的比较常数均与 $\rho$ 无关，得到 (4)。过环境平均与双和后，利用有限差分和 (3)，得任一固定路径乘积 $\prod_{ij\in\gamma}C_{ij}$ 与 $X$ 的 $\mathcal B_R$ 趋零。路径若简单，此乘积正是 $\prod_{i\in\gamma^\circ}r_i$ 乘 $C_{uv}$，其中 $u,v$ 为两端。以 $T$ 表示内点平方幅度积。条件符号和 FKG 给 $0\le\operatorname{Cov}_w(\min(1,T/\epsilon) C_{uv},F)\le \epsilon^{-1}\operatorname{Cov}_w(T C_{uv},F)$，因为 $T-\epsilon\min(1,T/\epsilon)$ 非负递增。再用 $T>0$ 和 (3) 去截断，故
$$
 \mathcal B_R(C_{uv},X)\to0\qquad (u,v\text{ 任意固定}).
$$

取 $U_b=|Q_b|^{-1}\sum_{i\in Q_b}X_i$。固定 $b$ 时，$\mathcal B_R(U_b^2,X)\to0$，且 $\mathcal B_R(U_b-X,U_b-X)\to0$，后者由有限平移的边界项给出。由[遍历分量的高斯支配](../../continuity/ergodic.md)，$\|(U_b-m)^2\|_2\le C/b$。以 (3) 作用在 $(U_b-m)^2$ 上，利用
$U_b^2=m^2+2m(U_b-m)+(U_b-m)^2$，可得
$$
 2m\limsup_R \mathcal B_R(X,X)\le C b^{-1/2}.
$$
令 $b\to\infty$ 即得 (1)。对于 $N=2$ 没有环境变量，条件齐向性也可直接用[圆周分类](../../continuity/state.md)。

## 坐标平面重抽的判据

这里把一般分量数的两个缺口写为同一种方差比较。取任意单位向量 $d$，$q_i=(d\cdot s_i)^2$，在它的垂直空间取一组标准正交基 $v_1,\dots,v_{N-1}$。写
$$
 \mathcal H_j=\sigma\big((I-dd^{\mathsf T}-v_jv_j^{\mathsf T})s_i:
                   i\in\mathbb Z^3\big).
$$
条件于 $\mathcal H_j$ 后允许在 $d,v_j$ 平面重抽全部角，这是一次整平面的条件抽样。设 $R=2^n$，$D_R=[0,R)^3\cap\mathbb Z^3$，$\widetilde Z_R$ 用 $D_R$ 取代 $Q_R$。观察
$$
 O_i=t R^{-1}(q_i-\nu q_0)+\zeta_i,\qquad i\in D_R ,
$$
$\zeta_i$ 是独立标准高斯，独立于自旋。$t=0$ 等价于不观察。所有期望同时计入噪声。

**已证的条件方差界。** 对单变量多项式 $f$，设 $B=\widetilde Z_R(f(q_0))$。对每个 $j$ 及 $t>0$，
$$
 \boxed{\quad
 \mathbb E\operatorname{Var}(B\mid O,\mathcal H_j)
      \le \|f'\|_\infty^2/t^2 .
 \quad}                                                                 \tag{5}
$$
这里导数范数取在 $[0,1]$ 上。确实，按[平面条件识别](../../embedding/charge-axis.md#给定正交补的方向律)，给定 $\mathcal H_j$ 后残余是随机半径的齐向 XY 或自由 XY。给两轴各自改变符号使齐向边界向量的两个坐标均非负。给定环境，平方幅度 $q_i$ 在乘了观察似然后仍有正关联。因为其取值为固定非负数 $\rho_i^2$ 乘平面内两坐标之一的归一化平方，而有限盒中两组方向系统是同向非负场的 Ising，观察似然仅是单点因子的乘积。此比较对固定环境先过角度热力学极限，再对噪声和环境平均。对两个递增函数 $\|f'\|_\infty q\pm f(q)$ 的和式作条件协方差，得到 $B$ 的条件方差至多 $\|f'\|_\infty^2$ 乘 $\widetilde Z_R(q_0)$ 的条件方差。用 $R^{-3/2}\sum_{D_R} O_i/t$ 估计后者，均方误差恰为 $1/t^2$。

**一个充分条件，尚未证明。** 若对每个上述 $d$ 可以选择一组 $v_j$，使
$$
 \limsup_{R\to\infty}\mathbb E\operatorname{Var}(B\mid O)
 \le c_{f,d}(t)\sum_{j=1}^{N-1}
     \limsup_{R\to\infty}\mathbb E\operatorname{Var}(B\mid O,\mathcal H_j),
 \qquad \liminf_{t\to\infty}c_{f,d}(t)/t^2=0,                            \tag{6}
$$
则 $[X^2]=0$。若另在无观察、$d=e$ 时对 $B=\widetilde Z_R(X)$ 有 (6) 的首式且系数有限，则 $[X]=0$。这只测试固定的单点和式，不要求控制一般观测的重抽谱隙。

第一项推导只需选 $f$ 为指定多项式减去它在长波内积上沿 $q$ 的投影；若 $[q]=0$ 则不减。由[带噪观测的高频消去](../../embedding/association/rank.md#高频观测的消去)，对每个固定 $t$，
$\|\mathbb E(B\mid O)\|_2\to0$。这一步只需要单点多项式的联合高斯极限与 $q$ 的格林核次高斯支配，不需要后验振幅正关联。于是 (5)–(6) 给 $[f(q)]=0$，即各向平方幅度的多项式长波均与该幅度共线。其实只需 $f(q)=q^2-cq$。现用[四次球谐零点论证](../../embedding/association/harmonic.md#四次球谐的内部零点)，取投影秩为一，公式对全部 $N\ge2$ 仍成立。为明确，置
$$
 c=\frac3{N+4},\quad h(x)=x^2-2cx+\frac3{(N+2)(N+4)},\qquad
 u=(d\cdot e)^2 .
$$
在 $0<u<1$，转动 Ward 泛函作用于 $[q]$ 非零，作用于 $[h(q)]$ 与前者之比为 $2(a_4/a_2)(u-c)$，见[球谐系数正性](../../embedding/charge-axis.md)。所以这也是两向量的倍数。在 $u=c$ 处 $[h(q)]=0$，按固定 $e$ 的正交群平均，因 $h(c)\ne0$，轴对称四次球谐长波为零。再取 $u\ne c,1/N$ 平均同一倍数式，便得 $[X^2]=0$。最后用 (1) 并把中心立方体换成边长 $R$ 的立方体即可应用无观察的条件；平移与一层有界边带不影响零长波。

(5) 对每个固定平面单独成立，而 (6) 要去除额外提供给估计者的整个环境。由单个条件方差小不能直接得到未给环境的方差小。对两平面以外的全体坐标也没有在此假设或证明振幅的 FKG 格条件。
