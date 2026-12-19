# 软边增强时总扭转曲率的一阶上界

取任意有限铁磁 XY 图，两组端点 $A,B$ 在对齐时各固定到角零。令 $i$ 是自由点，从 $i$ 向 $A$ 的公共角接一条强度 $J>0$ 的边。记 $T(J)$ 为两端相对角的总曲率，$t_i(J)$ 为新增边在 $A$ 上的角曲率份额。具体地，给此边单独的标签，与 $A$ 同取角零，$t_i$ 是该标签和 $B$ 的负端荷协方差。对面 $B$ 与其余 $A$ 可有任意多的点及任意强的耦合。

**定理。** 有绝对常数 $C$ 使
$$
 \boxed{\quad
 0\le T'(J)\le\frac C{J^2} t_i(J)(1+t_i(J)) .
 \quad}                                                               \tag{1}
$$
取有限个同侧或不同侧的软边，若其强度一起变化，对 (1) 的右侧逐条求和即可。单边导数时其它软边均当作图内原有边。

## 一个二阶混合子式

先不接新边，将 $i$ 作为单独端点固定。令净荷 $X=Q_i,Y=Q_B$，记 $S=\mathbb E X^2$、$c=-\mathbb E XY\ge0$、$\varphi(a)=\mathbb E e^{\mathrm i aX}$。在 $|a|\le\pi$，
$$
 \left| \mathbb E Y^2\,\varphi(a)
                 -\mathbb E[Y^2 e^{\mathrm i aX}]\right|
 \le C(c+c^2)a^2 e^{-c_0 S a^2}                                      \tag{2}
$$
其中 $c_0>0$ 为绝对常数。关键是不付 $\mathbb E Y^2$ 的因子。

采用[端口混合子式 (3)](../embedding/contact.md#弱相关时的混合子式)。在有限稳定逼近中，两个计数减去各自的整数均值 $\mu,\nu$ 给 $X,Y$，两个 Bernoulli 参数列为 $p_j,q_j$。定义
$$
 U_I(a)=e^{-\mathrm i\mu a}(e^{\mathrm i a}-1)^{|I|}
          \prod_{j\notin I}(1-p_j+p_j e^{\mathrm i a})
$$
以及交换到 $\nu,q$ 后的 $V_I$。则联合特征函数为
$$
 \sum_{k\ge0}(-1)^k\sum_{|I|=|L|=k} w_{IL} U_I(a)V_L(b),
 \qquad w_{IL}\ge0,\quad\sum_{|I|=|L|=k}w_{IL}\le c^k/k! .
$$
零阶项为边缘特征函数之积。对 $b$ 在零处求两阶导，$k\ge3$ 的项全部消失。$k=1$ 时 $V_{\{j\}}''(0)=2q_j-1$，$k=2$ 时 $V_L''(0)=-2$。求和的结果为实数，因为 $(X,Y)$ 关于原点反号对称。

去掉至多两个 Bernoulli 后，剩余方差至少 $S-1/2$，故 $|U_I(a)|\le C a^2 e^{-c_0 S a^2}$ 对 $|I|=2$ 成立。$|I|=1$ 时对实部有同样估计。事实上 $|a|\le\pi/2$ 时，$U_{\{j\}}(a)$ 等于实数 $\varphi(a)$ 乘
$$
 \frac{e^{\mathrm i a}-1}{1-p_j+p_j e^{\mathrm i a}},
 \qquad
 \operatorname{Re}\frac{e^{\mathrm i a}-1}{1-p_j+p_j e^{\mathrm i a}}
 =\frac{(2p_j-1)(1-\cos a)}{|1-p_j+p_j e^{\mathrm i a}|^2}.
$$
分母至少为 $1/2$。$|a|\ge\pi/2$ 时直接用去掉一项后的模估计。以上即给 (2)，再由有限图逼近及其端角导数一致收敛取极限。这个证明不需对 $S$ 或 $\mathbb E Y^2$ 假设上下界。

## 用真实边积分

以 $\langle\cdot\rangle_J$ 记密度正比于 $\varphi(a)e^{-J(1-\cos a)}$ 的角平均。令 $M=1+S+J$。由[弦长](../embedding/phase.md)和[实角二次上界](finite/opposite.md)，上述密度的归一常数关于概率 Haar 测度与 $M^{-1/2}$ 可比，并有 $\langle1-\cos a\rangle_J\le C/M$。令
$$
 g(a)=\mathbb E Y^2-\mathbb E[Y^2 e^{\mathrm i aX}]/\varphi(a).
$$
放开 $i$ 并接上软边后，对 $B$ 角求二阶导即得
$$
 T(J)=\mathbb E Y^2-\langle g\rangle_J,\qquad
 T'(J)=\operatorname{Cov}_J(1-\cos a,g).
$$
由 (2) 乘以 $e^{-J(1-\cos a)}$ 积分，对 $b=0,1$ 有
$$
 \langle(1-\cos a)^b|g|\rangle_J\le C(c+c^2)M^{-1-b}.
$$
故 $T'(J)\le C(c+c^2)/M^2$，非负性由[相位 Rayleigh 比较](../lee/phase/rayleigh.md)。再用[软边份额下界](../embedding/soften.md#有效曲率的导数界)，有 $t_i(J)\ge c_1 J c/M$。该式直接来自单角力矩不小于 $c\sin a$ 及 $\langle\sin^2 a\rangle_J\ge c_1/M$。将一次项和二次项分别代入即得 (1)。

## 平移对称时的同时释放

若左右各 $N$ 个同份额的软边沿同一个 $J$ 一起下降，其中每一侧的软边份额和至多 $T$，则
$$
 \frac{dT}{dJ}\le\frac C{J^2}(T+T^2/N).
$$
在 $T>0$ 时对 $1/T$ 积分得
$$
 \boxed{\quad
 \frac1{T(J)}\le e^{C/J}\frac1{T(\infty)}
                     +\frac{e^{C/J}-1}{N} .
 \quad}                                                               \tag{3}
$$
无须先给 $T(\infty)$ 上界。当这些边将低一层的各个标签接到仍全固定的父标签时，$J=\infty$ 表示低层也全部固定，$J$ 有限时低层的角真正积分。父标签尚未释放，故即使各父标签的子节点不同，只要所有软边另一端的角都为零，底层平移对称仍可成立。此处需逐层核实平移群确实在每一侧的当前边集上传递。
