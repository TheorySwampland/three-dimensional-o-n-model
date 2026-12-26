# 余项的旋转恒等式给出的非负条件核

**研究推导，待复核。** 在[局部选择张量](tensor.md#结论)的临界设定下，固定一个正交基及其中两轴 $a,b$。记 $B=aa^\top-bb^\top,\ U=ab^\top+ba^\top$。以下 $0\le\psi,\phi\le1$，各选择用同一份或同一批局部密度。记
$$
           J_\phi=D_B^\phi,\qquad Y_\phi=D_U^\phi .
$$
常数选择 $1$ 给 $D_B,D_U$。以 $\mathcal J$ 记[不含一的对角资料](phase.md#给定全部逐轴选择后的双向界)，即允许固定基中的任意两轴、任意局部窗，只用 $\psi(1)=0$ 的对角读数。它们共同与全部磁场独立。

## 对角资料下的符号

对 $u,w$ 非负光滑紧支，$\psi(1)=0$，有
$$
  \boxed{\qquad
          0\le A_{\phi\psi}(u,w)
             :=\mathbb E[Y_\phi(u)Y_\psi(w)\mid\mathcal J]
                \le\mathbb E[E_U(u)Y_\psi(w)\mid\mathcal J] .
               \qquad}                                              \tag{1}
$$
这里不需要 $\phi(1)=0$，并且中间项对 $\phi$ 在 $[0,1]$ 内逐点单调。

在格点每个对角选择都只用全部逐轴平方振幅。每个非对角选择则是 $2s^a s^b/b_R$ 乘非负振幅函数，因为它在同一平面用同一局部半径选择。给定全部振幅后，$a,b$ 符号是相互独立的零场铁磁 Ising 图，故两枚非对角的同色配对期望非负。在这两处中把第一处的 $\phi$ 换成一，所得更大。可乘任何非负有界对角测试。先取有限个读数的有界连续函数，按[选择的高矩比较](phase.md#不含一的选择)放开截断，再用有界逼近及测度延拓。需要同时逼近一对有序选择时，逐点取最大、最小保持次序。此时右端为 $D_U$ 配 $Y_\psi$，因 $Y_\psi$ 与 $\mathcal J$ 一起只读余项，$Q_U$ 中心，可将 $D_U$ 换为 $E_U$。这就证明 (1)。

## 任意递增的联合筛选

给定非负光滑紧支 $w_i$ 及 $\psi_i(1)=0$，记
$$
             S_i=J_{\psi_i}(w_i),\qquad 1\le i\le m .
$$
对一阶偏导非负的光滑函数 $f$，且 $f,\partial_i f$ 有至多指数增长，有
$$
 \boxed{\begin{aligned}
       \mathbb E[J_\phi(u)f(S)]
            &=\sum_i \mathbb E[A_{\phi\psi_i}(u,w_i)\partial_i f(S)],\\
       0\le\mathbb E[J_\phi(u)f(S)]
            &\le \mathbb E[E_B(u)f(S)] .
 \end{aligned}}                                                      \tag{2}
$$
各 $S_i$ 由[保留的次线性矩界 (3)](phase.md#不含一的选择)有全部实指数矩。对该平面作转动，使 $B$ 的导数为 $2U$，$U$ 的导数为 $-2B$。用[同一张量 (1)](tensor.md#结论)对 $\mathbb E[Y_\phi(u)f(S)]$ 作同时转动，期望不变。求导即得首式，因转动角充分小时只要固定有限个实读数的矩和各 $S_i$ 及对应 $Y_{\psi_i}$ 的全部指数矩。用 (1) 得下界，把 $\phi$ 换为一又得上界，因 $Q_B$ 与 $S$ 独立且中心。首式也适用于导数不定号的上述光滑函数。

若 $u$ 与全部 $w_i$ 分居一张实平面两侧，反射为 $\vartheta$，则
$$
            \mathbb E[E_B(u)f(S)]
              \le \frac\alpha2
                \int u(x)G(x-\vartheta x)\,dx\
                      \inf_{c\in\mathbb R}\mathbb E|f(S)-c| .        \tag{3}
$$
用[双向条件估计 (4)](phase.md#给定全部逐轴选择后的双向界)及 $E_B$ 中心即可。在同页的小目标盒设置中，若目标盒包含全部 $w_i$，则也可用 $Cr$ 代替磁核代价。

## 横向二点在一份对角读数上的密度

取 $m=1$，$S=J_\psi(w)$。不需空间分离就有正测度等式
$$
          \boxed{\qquad
           \mathbb E[Y_\phi(u)Y_\psi(w)\,\mathbf1_{\{S\in ds\}}]
                        = q(s)\,ds,\qquad
           q(s)=\mathbb E[J_\phi(u)\mathbf1_{\{S>s\}}].
             \qquad}                                                \tag{4}
$$
确实对任一光滑紧支实函数 $g$，在 (2) 首式取
$f(t)=\int_{-\infty}^t g(s)\,ds$，用 Fubini 即得。(1) 给左边非负。若 $u,w$ 有如上分离，记 (3) 的磁核代价为 $h(u)$，则几乎处处
$$
              0\le q(s)\le h(u)
                       \min\{\Pr(S>s),\Pr(S\le s)\}.
$$
可在 (2)–(3) 用平滑递增函数逼近上尾指标。这也说明，即使 $S$ 有原子，按此横向二点计权时原子不再有质量。特别地对任意 $t>0$，在极限律中乘 $e^{t S}$ 再归一记为 $\mathbb E_t$，有
$$
               0\le \mathbb E_t Y_\phi(u)Y_\psi(w)
                                      \le h(u)/t .
$$
这只在**余项的选择**上作倾斜，未将磁平方一同倾斜，也不要求格点指数矩随格距一致。

## 一条跨面二点和自身矩的限制

取 $\psi(1)=0$，$J=J_\psi$。由 (1)、(2)，不要求 $\phi(1)=0$ 时仍有
$$
     0\le\mathbb E[J_\phi(u)J(w)]\le\mathbb E[E_B(u)J(w)] .
$$
特别是 $\phi=\psi$，在上述分离下取任意奇整数 $l\ge1$，
$$
   0\le\mathbb E[J(u)J(w)^l]
      \le h(u)\mathbb E |J(w)|^l .
$$
此处由 (2)–(3) 还可把 $J(w)^l$ 换成多份非负窗、不同选择组成的任一递增联合函数。它没有证明任意两个非线性递增函数之间的正关联。
