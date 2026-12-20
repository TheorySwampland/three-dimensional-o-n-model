# 三分量双负号展开的四阶子式

记 $H=(V,E)$ 为有限偶度无自环多重图，各边副本带编号。设 $s_i,s_i'$ 是两份独立的 $S^2$ 均匀自旋，点间独立。记
$$
 I(H;\epsilon)=\mathbb E\prod_{ij\in E}
              (s_i\cdot s_j+\epsilon_{ij}s_i'\cdot s_j'),\qquad
                    \epsilon_{ij}\in\{1,-1\}.
$$
下文给出两个只用普通实高斯或四元数的公式。对两条负边，第一式把全部符号集中到一个四阶子式，第二式把逐顶点的配对和放进同一个半正定矩阵。若能证明一切双负号的 $I\ge0$，就会由[两副本展开](../dimer-hit/parity.md)得到任意有限三分量零场铁磁图的两键正关联。这里尚未证明普遍符号。

## 一张 Gram 矩阵

在带定向的 $\mathbb R^4$ 中，每点独立取两列独立标准高斯，写成
$$
                X_i=(u_i,v_i),\qquad A_i=u_i\wedge v_i .
$$
以 $*$ 为二次外幂上的 Hodge 星，取内积使 $e_p\wedge e_q$、$p<q$ 成为标准正交基。度数记成 $2k_i$，令
$$
       d_H=\prod_{i\in V}\frac{2}{(2k_i+2)!}.
$$
若只有两条不同的负边 $e=ab,f=cd$，则
$$
 \boxed{\quad I(H;\epsilon)=
  2^{|E|}d_H\,\mathbb E\left[
      \det\!\left([X_a,X_b]^{\mathsf T}[X_c,X_d]\right)
              \prod_{ij\ne e,f}\det(X_i^{\mathsf T}X_j)\right].\quad}   \tag{1}
$$
这里每个矩阵的列顺序按所在点的两列连放，右边的大括号是对同一张 $4\times 2|V|$ 高斯阵的 Gram 子式作乘积。允许 $a=c$ 等重合情形。

事实上，$A_i$ 可分解保证 $\langle A_i,*A_i\rangle=0$。于是 $A_i$ 在 $*$ 的正、负两个三维特征空间上的投影长度均为 $|A_i|/\sqrt2$。给定长度后两个方向独立且均匀。这可由 $SO(4)$ 对两特征空间诱导的作用为 $SO(3)\times SO(3)$ 看出。具体地，将 $\mathbb R^4$ 识别为四元数，两个单位四元数分别左乘和右乘，其在左右纯虚乘法矩阵上的共轭各自给任意三维旋转。两组纯虚乘法矩阵作为二次外幂恰在两个不同的特征空间，直接在 $1,\mathrm i,\mathrm j,\mathrm k$ 基中验证即可。

$|A_i|^2$ 是 $|u_i|^2$ 乘 $v_i$ 在其垂直空间上投影的模方，二者独立，为四自由度与三自由度的卡方律。因此
$$
    \mathbb E|A_i|^{2k}=\prod_{j=0}^{k-1}(4+2j)(3+2j)=(2k+2)!/2.
$$
正边与负边分别对应
$$
   \langle A_i,A_j\rangle=\det(X_i^{\mathsf T}X_j),\qquad
   \langle A_i,*A_j\rangle=\det[X_i,X_j].
$$
逐点除掉径向矩，每条边再乘二，两条负边的行列式相乘即得 (1)。这一变换依赖分量数为三。

## 四元数矩阵

给每条边任选方向。以 $q_a$、$a=0,1,2,3$ 依次记 $1,\mathrm i,\mathrm j,\mathrm k$。对任意顶点半边的局部配对表 $\pi$，令 $c(\pi)$ 为所得圈数。对每个圈任取遍历方向。给定字表 $a\in\{0,1,2,3\}^E$，置
$$
        T_\pi(a)=\prod_{\gamma\in\pi}
             \Re\left(\prod_{e\in\gamma}^{\longrightarrow}
                          q_{a_e}^{\delta_e}\right),
$$
其中 $\delta_e=1$ 当遍历与边取向一致，否则为 $-1$。实部不受起点和遍历方向影响。$T_\pi(a)$ 只取 $0,\pm1$。定义两个实半正定阵
$$
    K_{ab}=\sum_\pi 4^{c(\pi)}T_\pi(a)T_\pi(b),\qquad
    B_{ab}=K_{ab}^2.
$$
后者取逐项平方，故也有 Gram 表示。两个四阶矩阵取为
$$
 W_+(a,b)=2\mathbf1_{a=0}+2\mathbf1_{b=0}-1,\qquad
 W_-(a,b)=2\mathbf1_{a=0}-2\mathbf1_{b=0}.
$$
则有
$$
 \boxed{\qquad I(H;\epsilon)
    =2^{-|E|}d_H\,\left\langle B,\bigotimes_{e\in E}W_{\epsilon_e}
                          \right\rangle_{\rm HS}.\qquad}              \tag{2}
$$
这一式对任意负号集成立。

为证明，令 $L_q,R_q$ 分别为左、右乘 $q$ 的实矩阵，$\Gamma_{ab}=L_{q_a}R_{q_b}/2$。这些矩阵在实 $4\times4$ 阵的 Hilbert–Schmidt 内积下正交归一。确实
$\operatorname{tr}(L_p R_q)=4\Re p\,\Re q$，且转置将单位四元数换成共轭。$\Gamma_{00}$ 是标量矩阵，单下标非零的是反对称阵，其中 $\Gamma_{a0}$ 自对偶，$\Gamma_{0b}$ 反自对偶。其余九个是无迹对称阵。

对于有向边 $ij$，令 $U=u_i u_j^\mathsf T$，$V'=v_i v_j^\mathsf T$。正边的二次外幂内积写成
$\operatorname{tr}U\,\operatorname{tr} V'-\operatorname{tr}(U V')$，对应算子
$U\mapsto (\operatorname{tr}U)I-U^\mathsf T$。
负边的行列式对应算子
$U\mapsto-2*((U-U^\mathsf T)/2)$，这里反对称阵以上三角元识别为二次外幂。负号来自将 $[u_i,v_i,u_j,v_j]$ 的中间两列交换。这两个算子在上述正交基的本征值正是 $W_+,W_-$ 的相应矩阵元。于是每条边的积分因子都化成
$$
      \sum_{a,b} W_{\epsilon_{ij}}(a,b)
          (u_i^\mathsf T\Gamma_{ab} u_j)
          (v_i^\mathsf T\Gamma_{ab} v_j) .
$$
两组高斯独立同律。用 Wick 公式对第一组取期望，每个局部配对表给沿圈的矩阵积取迹。沿逆向边使用转置，左乘因子按顺序，右乘因子按逆序。将后一组共轭再取实部，顺序恢复，留下 $(-1)^{|\{e:b_e\ne0\}|}$。因此
$$
 \mathbb E\prod_{ij\in E}
        (u_i^\mathsf T\Gamma_{a_{ij}b_{ij}}u_j)
 =2^{-|E|}(-1)^{|\{e:b_e\ne0\}|} K_{ab}.
$$
再平方，乘上外幂到单位自旋的因子 $2^{|E|}d_H$，得到 (2)。

## 压到两态

记 $U_0:\mathbb R^2\to\mathbb R^4$ 的两列为 $e_0,(e_1+e_2+e_3)/\sqrt3$，记
$$
   B_0=(U_0^{\otimes |E|})^\mathsf T B U_0^{\otimes |E|}\succeq0,\quad
   Q=\begin{pmatrix}\sqrt3/2&1/2\\1/2&-\sqrt3/2\end{pmatrix},\qquad
   D=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
$W_+=2\sqrt3\,U_0 Q U_0^\mathsf T$，$W_-=2\sqrt3\,U_0 D U_0^\mathsf T$。所以 (2) 也等于
$$
     (\sqrt3)^{|E|} d_H
         \left\langle B_0,\bigotimes_{e\in E}Q_{\epsilon_e}
                     \right\rangle_{\rm HS},
                    \qquad Q_+=Q,\quad Q_-=D .                      \tag{3}
$$
每个因子正交，两个负号时张量积对称，平方为恒等阵。所需符号即 $B_0$ 在这个对称算子的正、负两个特征空间上的迹比较。$B_0$ 还逐项非负，但仅有这两种正性仍不够。例如只有两个负边时，任取一个在 $01,10$ 上各为一、其余为零的向量，它的外积与 $D\otimes D$ 的内积为负。这并不是从图得到的 $B_0$。

## 固定一列配对不够

也不能在 (1) 中先固定 $u$ 列的 Wick 配对，再将 $v$ 列全部求和便断言非负。取两点四重边，标负边两条，另两条标正。记两点上的 $u$ 为 $x,z$，$v$ 为 $y,w$。省略正因子，被积式为
$$
          \det[x,y,z,w]^2\,((x\cdot z)(y\cdot w)
                               -(x\cdot w)(y\cdot z))^2 .
$$
取 $x$ 处将第一枚负边与第一枚正边配对、第二负与第二正配对，$z$ 处取相反配法。先固定 $y,w$，写 $A$ 为 $\det[x,y,z,w]=x^\mathsf T A z$ 的反对称矩阵，$M=(y\cdot w)I-w y^\mathsf T$。这组配对给
$$
       \operatorname{tr}\big((A^\mathsf T M)^2\big)
           =-2(y\cdot w)^2 |y\wedge w|^2 .
$$
确实 $A$ 消去 $y,w$，在它们的垂直空间为转角直角乘 $|y\wedge w|$。所以再对 $y,w$ 积分严格负。原积分本身显然非负。此例说明需要保留同一点的不同配对之间的补偿。
