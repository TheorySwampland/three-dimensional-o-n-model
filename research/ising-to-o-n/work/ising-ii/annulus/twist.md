# 经典信息的全对齐扭转上界

## 有限图定理

给定有限图 $G=(V,E)$，$J_{ij}\ge0$，考虑零外场自由边界 XY 律，概率密度正比于

$$
\exp\Big(\sum_{ij\in E} J_{ij}\cos(\theta_i-\theta_j)\Big)
$$

（相对于各点归一化 Haar 概率的乘积）。对诱导子图 $P$ 记其**自由**边缘密度为 $p^P_S$，$S\subset P$。记 $Z_P(Su,Bv)$ 为在 $P$ 上将 $S$ 各点全部固定为 $u$、$B$ 各点全部固定为 $v$ 时的配分函数，自旋 $u,v$ 为单位向量，边权按原图保留。令

$$
\mathcal T_P(S,B)
=\log\frac{Z_P(Se_1,Be_1)}{Z_P(Se_1,Be_2)}.
$$

两个端点集上均固定**有向**自旋，且每一组内完全对齐。与[幅度分解](split.md)中的轴向扭转相比，此处两端没有剩余的符号求和。

**命题。** 取 $P,Q$ 为不交顶点集，$S\subset P$，$T\subset Q$。取 $B_P\subset P\setminus S$ 使得 $P\setminus B_P$ 没有边通向 $P^c$，$B_Q$ 同理。可允许 $B_P,B_Q$ 之间有边。则

$$
p^G_{S,T}(s,t)\le
e^{\mathcal T_P(S,B_P)+\mathcal T_Q(T,B_Q)}\,
p^P_S(s)\,p^Q_T(t)\qquad\text{对全部 }s,t. \tag{1}
$$

特别地，

$$
I_G(s_S:s_T)
\le D(p^G_{S,T}\Vert p^P_S\otimes p^Q_T)
\le \mathcal T_P(S,B_P)+\mathcal T_Q(T,B_Q). \tag{2}
$$

这里不使用任意外场的截断相关比较，不对隐藏幅度取逆概率，也不要求预先控制同一 Ising 随机耦合环境中的大接线对数尾。参考密度是两个自由子图的边缘，不能直接换成原图两个真实边缘来作相同的逐点断言。式 (2) 的第一步只是相对熵的乘积参考分解。

## 证明

### 任意角度与全对齐比较

用下述 [Messager–Miracle-Solé–Pfister 型比较](https://arxiv.org/pdf/2109.01617#page=20)。写

$$
H_\alpha(\theta)=\sum_j c_j\cos(d_j\cdot\theta-\alpha_j),\qquad c_j\ge0,
$$

其中 $d_j$ 为整数向量，尖括号以 $e^{H_\alpha}$ 归一化。对任意整数向量 $d$，

$$
|\langle e^{i d\cdot\theta}\rangle_\alpha|\le
\langle\cos(d\cdot\theta)\rangle_0. \tag{3}
$$

为清晰起见给出完整推导。取独立的两个变量 $\theta,\theta'$，相应指数为 $H_0(\theta),H_\alpha(\theta')$。在 Haar 积分中用 $\theta=\phi-\psi,\theta'=\phi+\psi$，这是满射紧群同态推前的概率律。联合指数成为

$$
2\sum_j c_j\cos(d_j\cdot\phi-\alpha_j/2)
                 \cos(d_j\cdot\psi-\alpha_j/2).
$$

对任意 $\eta$，$\cos(d\cdot\theta)-\cos(d\cdot\theta'-\eta)$ 则成为 $2\sin(d\cdot\phi-\eta/2)\sin(d\cdot\psi-\eta/2)$。逐因子展开指数，每一项的积分均为同一个实积分的平方乘非负系数。绝对一致收敛允许逐项积分。再对 $\eta$ 取最大即得 (3)。固定若干边界自旋时，各边成为这样的非负余弦项，边界取值只改变相位。若观测本身含固定的坐标，其相位也可并入 $\eta$。

### 增边只需检查对齐的观测

令 $G_0$ 为在 $V$ 上仅保留 $P$ 和 $Q$ 内部边的图，$G_\lambda$ 把其余边以 $\lambda J_{ij}$ 加回，$0\le\lambda\le1$。记 $A=S\cup T$，$p_\lambda$ 为 $A$ 的边缘。对每个固定标签 $a$，

$$
\partial_\lambda\log p_\lambda(a)
=\sum_{ij\notin E(G_0)}J_{ij}
\left(\langle\cos(\theta_i-\theta_j)\mid\theta_A=a\rangle_\lambda
       -\langle\cos(\theta_i-\theta_j)\rangle_\lambda\right).
$$

第一项由 (3) 不超过 $a=0$ 时的值，第二项不随 $a$ 变。积分得到

$$
\frac{p^G_{S,T}(s,t)}{p^P_S(s)p^Q_T(t)}
\le\frac{p^G_{S,T}(0,0)}{p^P_S(0)p^Q_T(0)} .\tag{4}
$$

这一步比较的是**增边前后**的边缘密度之比。直接最大化联合律相对于其自身两个边缘的比值，并无这一证明。

### 给定分隔界面

给定 $B_P,B_Q$ 的自旋，两核心条件独立，且每一侧的条件律分别等于相应子图的条件律。对任意 $B_P$ 取值 $b$，

$$
p^P_S(0\mid b)\le p^P_S(0\mid 0).\tag{5}
$$

事实上，取 $S$ 上的积 Fejér 核逼近零角处的点质量。其每个 Fourier 系数非负，(3) 逐项比较，极限由有限图连续条件密度给出。$Q$ 亦然。对分隔界面取平均，则 (4) 右侧不超过

$$
\prod_{(D,A,B)=(P,S,B_P),(Q,T,B_Q)}
\frac{p^D_{A,B}(0,0)}{p^D_A(0) p^D_B(0)}.\tag{6}
$$

### 正交钉扎的负比较

对任意自由 XY 图 $D$ 及不交的 $A,B$，

$$
p^D_{A,B}(0,\pi/2)\le p^D_A(0) p^D_B(\pi/2)
=p^D_A(0)p^D_B(0).\tag{7}
$$

用 $s_i=(a_i\sigma_i,\sqrt{1-a_i^2}\tau_i)$，$a_i=|s_i\cdot e_1|$。给定全部幅度后，两组符号为独立铁磁 Ising，其耦合分别为 $J_{ij}a_i a_j$ 和 $J_{ij}\sqrt{1-a_i^2}\sqrt{1-a_j^2}$。$A$ 各自旋在 $e_1$ 的 $\varepsilon$ 邻弧内的事件只要求各 $a_i>\cos\varepsilon$ 且 $\sigma_i=+$。其条件概率随 $a$ 递增，因全正号指示函数展开后是 Ising 单项式非负组合，可用 Griffiths 第二不等式。$B$ 在 $e_2$ 邻弧内的事件同理只用 $\tau$ 符号，其条件概率随 $a$ 递减。两事件给定 $a$ 独立，幅度律满足 FKG 格条件，故联合概率不超过乘积。除以相应弧长的 Haar 体积再令 $\varepsilon\downarrow0$ 即得 (7)。最后一步仅用了全局旋转。

由 (7)，(6) 的每个因子不超过 $p^D_{A,B}(0,0)/p^D_{A,B}(0,\pi/2)=e^{\mathcal T_D(A,B)}$。结合 (4)–(6) 完成证明。

## 附加推论

### 扭转角与几何代价

固定一端全为零，另一端全为 $\alpha$。则角度配分函数 $Z(\alpha)$ 在 $[0,\pi]$ 上递减。给定第一端全为零后，可用圆周极化证明。关于穿过原点的任一直线，把每个活动角折至含 $e_1$ 的半圆，同时留下反射所对应的符号。给定折后位置时，符号相互作用为非负的法向投影长度乘积，第一端符号为正。在第二端各角相同的约束下，令它们也都在 $e_1$ 所在的半圆时，条件配分函数不小于它们全在对侧的情形。这是由正边权展开或铁磁符号的第一 Griffiths 不等式得到的。任选 $0\le\alpha<\alpha'\le\pi$，用角度为 $(\alpha+\alpha')/2$ 的直线反射 $\alpha'$ 至 $\alpha$，结论即得。因此可用对向扭转的成本上界控制 (1) 的正交扭转。

对任意 $f$ 在 $A$ 为零、在 $B$ 为一，由角坐标变换 $\theta_i\mapsto\theta_i+\pi f_i/2$ 和 Jensen 得

$$
\mathcal T_D(A,B)\le
\frac{\pi^2}{8}\sum_{ij\in E(D)}J_{ij}(f_i-f_j)^2.\tag{8}
$$

三维中一般的同尺度块用该式只能得到 $O(L)$ 的界。要使 (2) 在三维同尺度分离上为 $O(1)$，还需真实的临界扭转自由能上界。

### 应用于固定钉扎问题的局限

(4) 使用原始零场图。存在其他固定角度时，与归一化有关的无条件导数也随背景改变，不能直接用全对齐比较去掉。特别地，平面量子信息的[两道分离面归约](../screen.md)还含给定中间平面后的平均二阶散度，(1) 单独只处理其中未条件化的第一项。

## 任意记录与删边集合

同一推导给出更方便分割图的形式。取任意观测集 $A\subset V$，例如若干平面记录连同其两侧的屏幕。设 $F\subset E$ 是要删除的边集，$H=G\setminus F$，$B\subset V$ 为分隔界面。要求 $A\cap B=\varnothing$，并且包含 $A$ 的保留区域 $P\supset A\cup B$ 满足

* $P\setminus B$ 没有边通向 $P^c$。
* $F$ 的端点都不在 $P\setminus B$。

此时给定 $B$，$A$ 的条件密度在 $G,H$ 两图中相同，均由 $P$ 内部的边确定。则

$$
\log\sup_{a}\frac{p^G_A(a)}{p^H_A(a)}
=\log\frac{p^G_A(0)}{p^H_A(0)}
\le \mathcal T_H(A,B).\tag{9}
$$

首先沿 $F$ 把失去的边加回，按 (4) 得等号。再由 (5) 对 $B$ 条件化，

$$
p^G_A(0)\le p^H_A(0\mid\theta_B=0).
$$

在 $H$ 上以 (7) 处理 $A,B$ 即得 (9)。也可直接取 $B$ 为 $F$ 的全部端点，此时只需 $A$ 不含这些端点。若 $A$ 与 $B$ 之间尚有别的分隔层，也可用其替代 $B$。扭转成本在 $H$ 上按连通分支精确相加，未触及两端的分支成本为零。

式 (9) 对任意两个宽度、任意有限范围的记录 $A$ 都成立，常数完全由右侧的物理扭转自由能决定。若 $A$ 本身含与切口直接相邻的记录，(9) 并不消除其近场成本。特别是擦除一段平面记录后，删边图是否仍在**剩余**记录条件下隔断两道屏须另查，不能把原先依赖已擦除记录的分隔性沿用到新图。
