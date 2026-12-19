# 斜向正场的双条件回归

这是[单向回归](regression.md)的加强。斜向正场使两个条件 Ising 系同时非零磁化。在独立幅度下，一个中心化的内积只有平方泡图量级。在共同幅度下，若单层磁化趋于 Gaussian 而平方泡图的投影不消失，这个内积会以正概率出现大负偏差。独立样本出现同一偏差的概率至多为四阶亏损的常数倍。

## 定理

有限铁磁 XY 图，$z_i=X_i+\mathrm iY_i$，零场单点 Haar 概率。取 $f,w\ge0$，$M=\sum f_i z_i$，$\mathbb E|M|^2=1$，

$$
u=Gf,\quad W=\operatorname{diag}w,\quad L=\sum_i w_i u_i^2>0,\quad
B=\sum_{ij} w_i w_j G_{ij}^2,\qquad d=\frac{2-\mathbb E|M|^4}{2}.
$$

这里 $G_{ij}=\mathbb E z_i\bar z_j$。有 $L^2\le u^\mathsf T W G W u\le B$。取

$$
0<t\le\tfrac14 d^{-1/4}
$$

并施加密度正比于 $\exp(\sqrt2\,t(X_f+Y_f))$ 的场，记所得律为 $\mathbb P_t$。沿场旋转后的分量记为 $X'_i=(X_i+Y_i)/\sqrt2,Y'_i=(Y_i-X_i)/\sqrt2$。记

$$
m_i=\mathbb E_t X'_i,\qquad a_i=m_i/\sqrt2,\qquad r_i=X_i^2,
$$

$$
U_i(r)=\mathbb E_t[X_i\mid r],\quad V_i(r)=\mathbb E_t[Y_i\mid r],\qquad
b=U-a,\qquad c=V-a.
$$

给定 $r$ 后，两组符号相互独立，都是非负场中的铁磁 Ising 系。因此 $U,V$ 逐项非负，且 $V(r)=U(1-r)$。取同律独立的 $r'$，定义

$$
Z_t=b(r)^\mathsf T W c(r),\qquad Z_t^0=b(r)^\mathsf T W c(r').
$$

则

$$
\boxed{
\begin{aligned}
\mathbb P_t\{Z_t\le -t^2 L/12\}&\ge \tfrac16-\frac{2\sqrt B}{tL},\\
\mathbb P_{t,t}\{Z_t^0\le -t^2 L/12\}&\le \frac{36 B}{t^4 L^2}.
\end{aligned}}\tag{1}
$$

第一式在 $tL/\sqrt B$ 很小时不给正下界。在 $t=\tfrac14d^{-1/4}$ 且 $L/\sqrt B$ 有正下界的序列，若 $d\to0$，则第一概率下极限至少 $1/6$，第二概率至多 $9216d B/L^2$。

## 推导

以 $C,T$ 表示沿场的纵向协方差与横向二点矩阵。沿用[单向回归中逐点响应和角差凸序](regression.md#单次检测)，有

$$
\tfrac{16}{17}t u_i\le m_i\le t u_i\le1/2,\qquad
q_i=\mathbb E_t[(X'_i)^2-(Y'_i)^2]\le\frac{m_i^2}{2-m_i^2}\le\tfrac47m_i^2.
$$

另有 $0\le C\le T\le G/2$ 逐项成立。两组条件回归的交叉协方差无需估计。$Y'$ 的全局反号使 $X',Y'$ 的交叉协方差为零，故

$$
\mathbb E_t b c^\mathsf T=\operatorname{Cov}_t(X,Y)=\tfrac12(C-T),\qquad
-\mathbb E_t Z_t=\tfrac12\sum_i w_i(m_i^2-q_i)\ge t^2L/6 .\tag{2}
$$

两侧条件 Jensen 给出矩阵序

$$
\mathbb E_t b b^\mathsf T,\ \mathbb E_t c c^\mathsf T\preceq (C+T)/2.
$$

在独立样本的平方期望中先用矩阵序，再用逐项比较，得到

$$
\mathbb E_{t,t}(Z_t^0)^2\le\operatorname{tr}(W(C+T)W(C+T))/4\le B/4.\tag{3}
$$

对于共同幅度，

$$
Z_t=U^\mathsf T W V-a^\mathsf T W a-S,\qquad S=a^\mathsf T W(b+c).
$$

第一项非负，第二项不超过 $t^2 L/2$，第三项是一个中心化线性读数的条件均值。因此

$$
\mathbb E_t S^2\le 2 a^\mathsf T W C W a\le t^2 B.
$$

设 $E=\{Z_t\le-t^2L/12\}$。则 $t^2L/6\le-\mathbb E_t Z_t\le t^2L/12+(t^2L/2)\mathbb P_t(E)+t\sqrt B$。整理并对 (3) 用 Markov 不等式即得 (1)。

更精确地，若 $t\to\infty$ 且 $t d^{1/4}\to0$，则 $m_i=(1+o(1))tu_i$，$\max_i m_i=o(1)$。若另有 $\inf L/\sqrt B>0$，则对任意 $0<\varepsilon<1/4$，

$$
\liminf \mathbb P_t\{Z_t\le-\varepsilon t^2L\}\ge\tfrac12-2\varepsilon .
$$

## 不计算条件 Ising 期望时

可直接观测 $Z_t^*=(X-a)^\mathsf T W(Y-a)$。它的条件均值为 $Z_t$。若 $Y$ 来自独立系统，其二阶矩仍至多 $B/4$。同一系统下，$P=X^\mathsf T W Y$ 满足

$$
\mathbb E_t P^2\le\sum_{ij}w_i w_j\mathbb E_t[X_i X_j]\mathbb E_t[Y_i Y_j]
\le B/4+t^2 B/2+t^4 L^2/4.
$$

第一步是给定 $r$ 后条件独立，第一项的条件二点随 $r$ 递增，第二项随 $r$ 递减。带斜向正场的振幅密度仍是两个非负场 Ising 配分函数的乘积乘单点弧正弦律，格条件和单调性由两条 Griffiths 不等式给出。第二步用旋转后的分量式以及 $u^\mathsf T W G W u\le B$。再用 $Z_t^*=P-a^\mathsf T W a-a^\mathsf T W(X+Y-2a)$，有

$$
\mathbb E_t(Z_t^*)^2\le3(B/4+3t^2 B/2+t^4L^2/2).
$$

故事件 $E^*=\{Z_t^*\le -t^2L/12\}$ 的概率至少为

$$
\frac{(t^2L/12)^2}{3(B/4+3t^2B/2+t^4L^2/2)},
$$

因为 $-\mathbb E_t[Z_t^*\mathbf1_{E^*}]\ge t^2L/12$。此版本只涉及自旋本身，单点期望由同一正场的 $m$ 提供。

## 足够的输入

式 (1) 给出若干只需一条就足够的条件。它们均在 $d\to0$ 的同一列上使用。

* 某个允许的 $t\to\infty$ 满足 $(-Z_t)_+/(t^2\sqrt B)\to0$ 依概率成立。
* 在 $t=\tfrac14d^{-1/4}$，两种一维读数的任意左半线 $E$ 若有 $\mathbb P_{t,t}(Z_t^0\in E)=O(d)$，则有 $\mathbb P_t(Z_t\in E)=o(1)$。半线可随图改变。这比要求所有事件的相互绝对连续弱。
* 在同样的场强上，共同读数相对于独立读数的相对熵为 $o(\log(1/d))$。这是上一条的充分条件，因为二元划分后相对熵至少为 $p\log(1/q)-\log 2$，其中 $p,q$ 分别为两种概率。
* 直接读数 $Z_t^*$ 满足上述任一条件。

每条都推出 $L/\sqrt B\to0$。例如若 $\mathbb E_t |Z_t|^2\le C(1+t^p) B$ 对某个 $0\le p<4$ 成立，由 (2) 直接得到 $L^2/B\lesssim_C d^{1-p/4}$。共同读数和独立读数的一维分布都可以先加一个独立的 $N(0,B)$ 噪声，避免从支撑问题产生无穷相对熵。上面的概率结论在阈值中留固定裕度即可保留，因为 $t^2 L/\sqrt B$ 在所需情形中趋于无穷。

在所有结论中，共享幅度的控制均为额外输入。这里没有证明不同幅度样本的独立性可以近似同一幅度样本，亦未从双副本重叠直接使用 FKG。
