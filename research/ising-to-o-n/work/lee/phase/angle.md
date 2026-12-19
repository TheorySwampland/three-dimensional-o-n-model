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

## 反向控制与等价判据

记 $D=P(u+v)-P(u)-P(v)$。还可补全
$$
\boxed{\tfrac12\log(1+2T)\le T-\log I_0(T)\le D\le2\log(2)\,T,\qquad
\tfrac12\frac{G_{ab}}{1-G_{ab}}\le T\le2\frac{G_{ab}}{1-G_{ab}}.}\tag{4}
$$
因此对任意图列和任意源，混合压强一致有界、$T$ 一致有界、零场双幽灵关联一致离开 $1$ 三者等价。

先写 $d\nu(c)=dc/(\pi\sqrt{1-c^2})$ 在 $(-1,1)$ 上。由 (3) 对每个因子使用 $1-p+pc\ge(1+c)/2$，再取极限，得
$$
T\le\frac{F'(c)}{F(c)}\le\frac{2T}{1+c}.
$$
角度分部积分给 $\int c F\,d\nu=\int(1-c^2)F'\,d\nu$，于是 $G_{ab}\le2T(1-G_{ab})$。代入单纯指数 $F(c)=e^{tc}$ 也得 $I_1(t)/I_0(t)\le2t/(1+2t)$。对 $1-I_1(t)/I_0(t)$ 积分就有 $T-\log I_0(T)\ge\tfrac12\log(1+2T)$。

为证中间的不等式，在零场原图记 $S_w=\sum_iw_i e^{i\theta_i}$。同时平均两组外场的方向等于只平均相对角度，因而
$$
\frac{\int F\,d\nu}{Z(0)}
=\langle I_0(|S_u|)I_0(|S_v|)\rangle_0
\ge\langle I_0(|S_u|)\rangle_0\langle I_0(|S_v|)\rangle_0
=\frac{Z(u)Z(v)}{Z(0)^2}.
$$
此处用 $I_0$ 的正系数偶幂级数，每个 $|S_w|^{2k}$ 对 $w\ge0$ 是非负系数的余弦谐波组合，故可用 Ginibre。另一方面由对数导数下界，$F(c)\le F(1)e^{T(c-1)}$，从而 $\int F\,d\nu\le e^{-T}I_0(T)F(1)$。两式合并即得 (4)。当只有同一格点上的两个大且等强的源时，$T$ 与场强同阶而 $D$ 只对数增长，说明全范围的下界不能一般提升成 $cT$。

## 有限尺度的四阶检验

任取 $f,g\ge0$，令 $W=\sum_i(f_i+g_i)X_i$，$c_0=f^\mathsf TK_0g$。对 $t>0$ 用 $u=tf$、$v=tg$，相应读数记为 $T_t,D_t,G_{ab}(t)$。则
$$
0\le t^2c_0-T_t\le \frac{t^4}{12}[-\kappa_4(W)].
\tag{5}
$$
事实上 $K_0-K_{t(f+g)}$ 逐项非负。用 $w=f+g$，
$$
2(t^2c_0-T_t)
\le t^2 w^\mathsf T(K_0-K_{tw})w
=t^2\big(\langle W^2\rangle_0-\langle W\rangle_{tw}/t\big)
\le t^4[-\kappa_4(W)]/6.
$$
最后一步是[单点谱表示](../response.md)的总方向不等式。因此
$$
-\kappa_4(W)\ge\frac{12}{t^4}\left[
t^2c_0-
\min\left\{\frac{e^{2D_t}-1}{2},
\frac{2G_{ab}(t)}{1-G_{ab}(t)}\right\}\right]_+.
$$
例如一列方差归一化的 $W$ 满足 $c_0\ge c_*>0$。若沿此列对任意固定强度 $t$，$\limsup G_{ab}(t)\le 1-\epsilon$ 且 $\epsilon$ 与 $t$ 无关，只需取 $t^2 c_*>2/\epsilon$ 就有严格四阶间隙。这里先固定有限的 $t$，再取格距极限。此条件只须在某一个足够大的 $t$ 处满足相应数值比较。

反向还可以得到整个相对角函数的误差。对 $c\in[-1,1]$，记 $F_t(c)$ 是与上述 $u,v$ 对应的角配分，$V=\langle W^2\rangle_0$。则
$$
\left|\frac{F_t(c)}{Z(0)}-
\exp\big(t^2 V/2-t^2c_0(1-c)\big)\right|
\le e^{t^2V/2}\frac{t^4[-\kappa_4(W)]}{24}.
$$
把各点的荷正负系数取模，均不超过 $t(f_i+g_i)/2$。由[带标签复 Wick 比较](../../loop/overlap.md#极点以内)，每一荷单项式的高斯矩减去原矩非负。因此角配分与相同协方差的高斯配分之差，逐项取模后由同向的高斯配分减原配分控制。后者由 $\log(1+x)\ge x-x^2/2$ 用于 $W$ 的 Lee–Yang 乘积得到所列上界。于是 $V$ 有界且 $-\kappa_4(W)\to0$ 时，两幽灵读数对固定 $t$ 必满足 $G_{ab}(t)-I_1(t^2c_0)/I_0(t^2c_0)\to0$，因为角积分的分母至少为一。该定量检验仍需真正的临界传输上界才能判定非高斯性。

## 两端分别完全接线

对不交非空集合 $S,B$，取各自与一个幽灵点的耦合趋于正无穷，即把每个集合内部缩成一个顶点，两顶点之间仍按原图相互作用。记缩点后的无场点积为 $G^{\mathrm{wire}}_{S,B}$。对任意分别支撑于 $S,B$ 的非负源，Ginibre 耦合单调性给出 $G_{ab}\le G^{\mathrm{wire}}_{S,B}$。取极限时先用每条附加边上的归一化 von Mises 密度替代边权，再用其趋于角零点质量及原图权重的连续有界性即可。

因此若一列分离窗 $S,B$ 具有 $G^{\mathrm{wire}}_{S,B}\le1-\epsilon$，则 (5) 中的传输量对所有源强有同一上界 $2/\epsilon$。取 $\operatorname{Var}(W)=1$ 且 $c_0\ge c_*>0$，例如 $t^2=4/(\epsilon c_*)$ 就有
$$
-\kappa_4(W)\ge \tfrac32\epsilon c_*^2.
$$
反过来，若同一序列 $-\kappa_4(W)\to0$ 且 $c_0$ 一致远离零，则两端分别完全接线后的点积必趋于一。这个蕴涵只须原模型二点读数与接线后的**一个**二点读数。未在三维临界证明接线后的统一间隙。

接线角度固定时，同一结论也可用于[两端对齐扭转](../../ising-ii/annulus/twist.md)的估计。将固定顶点删去，内点受到的 $u,v$ 分别是到 $S,B$ 的边耦合之和。若直接横跨两组固定顶点的耦合总和为 $b$，则角配分额外乘 $e^{bc}$，$T$ 相应变为 $T+b$，(1) 第二行与 (4) 的幽灵比较保持有效，因该因子的对数导数恒为 $b$。故这种角扭转一致有界当且仅当 $G^{\mathrm{wire}}_{S,B}$ 一致离开一。
