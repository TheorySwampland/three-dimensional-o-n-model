# 正场混合压强由一次横向测量控制

这是有限图 XY 模型的估计。它把分离面压强问题约化为一次**非负**场下的横向两点估计，或两幽灵点在零场下的相对角度估计。证明只用荷变量的 Lee–Yang 稳定性及正交 Ginibre 不等式。无需假设带符号外场下的协方差支配。

## 定理

考虑有限图圆周自旋，耦合 $J_e\ge0$。写 $X_i=\cos\theta_i$，$Y_i=\sin\theta_i$。$Z(h)$ 表示加上 $\sum_i h_i X_i$ 的配分函数，$P(h)=\log(Z(h)/Z(0))$。取任意 $u,v\ge0$，支撑允许重合。令
$$
h=u+v,\qquad K_h(i,j)=\langle Y_iY_j\rangle_h,\qquad
T=u^\mathsf T K_h v.
$$
定义 $F(\cos\varphi)$ 为相对转角为 $\varphi$ 的配分函数，场项为
$$
\sum_i u_i X_i + \sum_i v_i(X_i\cos\varphi+Y_i\sin\varphi).
$$
则
$$
\begin{aligned}
0&\le P(u+v)-P(u)-P(v)\le \log\frac{F(1)}{F(0)},\\
T&\le \log\frac{F(1)}{F(0)}\le 2\log(2)\,T.\tag{1}
\end{aligned}
$$
特别是任意分离支撑只需对一次横向二次型给出上界。第二行下界不能自动用在第一行的混合压强上。

分别添两个点 $a,b$，用无场铁磁边将 $a$ 按 $u_i$ 连接到 $i$，将 $b$ 按 $v_i$ 连接到 $i$，两点间不另添边。记 $G_{ab}$ 为这一图上的点积关联。还有
$$
G_{ab}\ge\frac{I_1(T)}{I_0(T)}\ge\frac{T}{2+T},\qquad
P(u+v)-P(u)-P(v)\le 4\log(2)\,\frac{G_{ab}}{1-G_{ab}}.\tag{2}
$$
这些界有一个几何优势。只要把 $G_{ab}$ 控制在严格小于一的某个常数以下，便能给出混合压强的一致上界，无需事先控制其导数随两个源强的变化。

## 相对转角的零点

先对每个单点取 Bessel 乘积的有限截断。按[正场响应](../response.md)使用的荷变量，在附加指数中写
$$
\frac12\sum_i (s_i^+ e^{i\theta_i}+s_i^-e^{-i\theta_i}).
$$
单点多项式为 $\prod_{k\le L}(1+s_i^+s_i^-/j_{0,k}^2)$。边算子是 $\exp(2J_{ij}(\partial_{i+}\partial_{j-}+\partial_{i-}\partial_{j+}))$。其保持所有 $s_i^\pm$ 在右半平面内非零的性质，证明见所链文中的偏导稳定性论证。保留的单项式总正次数与总负次数相同，且整体交换正负不改变多项式。

设 $\zeta\ne0$，代入
$$
s_i^+=u_i+\zeta v_i,\qquad s_i^-=u_i+\zeta^{-1}v_i.
$$
得到的 Laurent 多项式关于 $\zeta\leftrightarrow\zeta^{-1}$ 对称，故是 $c=(\zeta+\zeta^{-1})/2$ 的实多项式，记为 $F_L(c)$。单位圆上的这一代入给出上面的角配分截断（相对角反号不变）。

若 $c\notin(-\infty,-1]$，则 $\zeta$ 不在负实轴，可取 $\psi=\arg\zeta\in(-\pi,\pi)$。由总正负次数相等，全部 $s^+$ 乘 $e^{-i\psi/2}$，全部 $s^-$ 乘 $e^{i\psi/2}$，多项式不变。旋转后的实部分别为
$$
\cos(\psi/2)(u_i+|\zeta|v_i),\qquad
\cos(\psi/2)(u_i+|\zeta|^{-1}v_i).
$$
先令 $u_i+v_i>0$ 对每个点成立，则实部严格为正，故 $F_L(c)\ne0$。允许零场点时令 $u$ 增加常数 $\epsilon$ 再取 $\epsilon\downarrow0$，用 Hurwitz 定理和 $F_L(1)>0$。于是所有零点皆为实数且不大于 $-1$，重根按重数计。由此
$$
\frac{F_L(c)}{F_L(1)}=\prod_j(1-p_{Lj}+p_{Lj}c),\qquad
0<p_{Lj}\le\tfrac12.\tag{3}
$$
空乘积取一。由于完整多元指数展开绝对收敛且截断的多元系数非负并逐项趋于真值，在复紧集上一致收敛。对 $c$ 在紧集中的任一解 $\zeta,\zeta^{-1}$ 均有共同模界，故 $F_L\to F$ 在 $c$ 平面的紧集上一致，导数也一致。特别是 $F$ 有整函数延拓，在 $(-\infty,-1]$ 外无零点，且 $F(-1)>0$。

## 横向读数与压强

(3) 给出
$$
T_L=(\log F_L)'(1)=\sum_j p_{Lj},\qquad
\log(F_L(1)/F_L(0))=\sum_j-\log(1-p_{Lj}).
$$
对 $0\le p\le1/2$ 有 $p\le-\log(1-p)\le2\log(2)p$。再由角度二阶导数与全局转角 Ward 恒等式 $m(h)=K_h h$ 得
$$
(\log F)'(1)
=-\left.\frac{d^2}{d\varphi^2}\right|_{0}\log F(\cos\varphi)
=\sum_i v_i\langle X_i\rangle_h-v^\mathsf TK_h v=T.
$$
这证明 (1) 第二行。第一行左侧来自平行场的 Ginibre 正关联；右侧来自正交场的负关联，即 $F(0)Z(0)\le Z(u)Z(v)$。后一不等式也可直接条件于全部 $X_i^2$，用两组独立符号的 Ising 配分比和幅度的 FKG。第一组在幅度 $X_i^2$ 上递增，第二组递减，具体证明可参考 [Benassi–Lees–Ueltschi，§3.1](https://arxiv.org/pdf/1611.06019#page=6)。

两个幽灵点的相对角在 $c$ 上的分布正比于 $F(c)\,dc/\sqrt{1-c^2}$，由整体旋转即得。由 (3)，$\log F_L$ 在 $(-1,1]$ 上凹，因此 $F_L(c)e^{-T_L c}$ 递增。取极限，$F(c)e^{-Tc}$ 亦递增。在 $e^{Tc}\,dc/\sqrt{1-c^2}$ 归一化后的概率下使用单变量正关联，得 $G_{ab}\ge I_1(T)/I_0(T)$。令 $r(t)=I_1(t)/I_0(t)$，由角积分求导和分部积分知 $r'=1-r^2-r/t$。在零附近 $r(t)=t/2+O(t^3)>t/(2+t)$。若在 $t>0$ 与 $t/(2+t)$ 首次相等，导数差应非正，而代入方程得 $3t/(2+t)^2>0$。这证明 (2)，$T=0$ 时直接成立。

## 路径解释

在原图把每个边指数和两个源指数分别按幂展开，在各点使用圆周自旋的偶矩公式。次数 $2k$ 时，所有半边配对的 Kronecker 张量各有系数 $1/(2^k k!)$，奇次积分为零。圈给因子 $2$，开放路径两端属同一源则给因子 $1$，属不同源则给因子 $c$。各端点重复也照常带标记。按 $c=1$ 权重归一化后，记两源相连开放路径数为 $N$。则
$$
\mathbb E c^N=F(c)/F(1),\quad
\mathbb E N=T,\quad
\mathbb P(N=0)=F(0)/F(1).
$$
(3) 因而表明它是独立 Bernoulli 和的分布极限，单项成功概率至多 $1/2$。这不声称实际路径彼此独立。由 (3) 求两次导数有 $T/2\le\operatorname{Var}(N)\le T$，且任意 $s\ge0$ 有 $\mathbb E e^{sN}\le\exp(T(e^s-1))$。在分离面问题中仍需证明 $T$ 或 (2) 中的右侧对所需尺度有界。
