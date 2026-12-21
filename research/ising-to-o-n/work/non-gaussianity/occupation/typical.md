# 平方泡图分散时，典型的单迹与任意大份额子集

**研究稿，待复核。** 三维最近邻零场 XY 的自由磁化率阈值，假设 W 为方差定标的磁场所有标度子列极限都满足四点 Wick 分解。用[顺序差](order.md)的 $G,g,Q_r,X_r,A_r$ 和[单迹正容量](../../large-charge/rootcore.md)的深窗 $W_n=ne_1+Q_{\lfloor n/8\rfloor}$、两份独立镜面真空及按窗内质量选取的第一条迹。具体地，迹 $p$ 的份额 $L_p$ 在窗外补零，$U_p=\sum_x L_p(x)$，$\mathscr U=\mathbb E_1\sum_p U_p$，
$$
 \widehat{\mathbb E} f=\frac1{\mathscr U}
       \mathbb E_1\sum_p U_p f(L_p).
$$
$\Pr_2$ 只针对第二份，第二份的份额写 $\widetilde L_q$。先固定 $n$ 取反射对称自由盒穷竭。以下常数允许依赖固定的合格常数 $\kappa>0$。记
$$
 \mathcal B_n=\sum_{x\in Q_n}G(x)^2,\qquad D_r=X_r^2/r^3,
 \qquad A=A_n,\quad B=\mathcal B_n,\quad D=D_n .
$$

## 结论

沿任意一列合格半径 $g(n)\ge\kappa A_n$，额外要求
$$
                      \max_{1\le r\le n}D_r=o(B).                 \tag{1}
$$
例如若 $D_r\asymp(\log(2+r))^b$ 对固定 $b\ge0$ 在全部大半径成立，则 (1) 成立。确实此时 $X_l/X_r\lesssim(l/r)^{3/2}$，故 $g(r)\asymp A_r$，从而 $B\asymp D\log n$。

固定 $0<\epsilon,\eta<1$，取充分大固定 $C_0$，置
$$
 \ell=\left\lceil C_0 n (D/B)^{1/3}\right\rceil .
$$
对充分大的 $n$ 及随后的充分大自由盒，至少以 $1-\epsilon$ 的 $\widehat{\Pr}$ 概率选到如下的迹 $p$。简记 $L=L_p,\ U=U_p$。有 $U\le C X_n$，$(L,G L)\le C B U$，且

* 可取 $F_0\subset W_n\cap\{L>0\}$，$L(F_0)\ge(1-\epsilon)U$，使
$$
 c B\le \sum_{|y-x|\le\ell/4}G(x-y)L(y)\le (G L)(x)\le C B
       \quad(x\in F_0),\qquad C_+(F_0)\asymp U/B .                \tag{2}
$$
* **同时对每一个** $F\subset W_n$ 满足 $L(F)\ge\eta U$，均有
$$
 \boxed{\quad
  \Pr_2\left\{\max_{q,\,z\in W_n}
    \sum_{x\in F\cap(z+Q_\ell)} L(x)\widetilde L_q(x)\ge c' B\right\}
                                 \asymp A U/B .\quad}             \tag{3}
$$
常数可依赖 $\epsilon,\eta$。每个 $F$ 在第二份抽出以前给定。$C_+$ 为以 $G$ 为核的正容量。与[既有单迹结论 (3)–(4)](../../large-charge/rootcore.md)相比，(1) 下可把固定正概率提高到任意接近一，容量见证覆盖任意接近全部的质量，大重叠下界在任意固定正比例的份额中都保留，且盒半径可用临界的 $1/3$ 次幂。这里只处理 (1)，若泡图由少数峰值支配则没有以上高概率结论。

## 把泡图分给可测试的壳

取任意充分小固定二进数 $\delta=2^{-d-1}$。如[顺序差末节](order.md#何时可选这些壳)，在二进纪录 $t$ 中只留满足
$$
 g(2^dt)\le\delta^{5/4} g(t)
$$
的项，称为合用的纪录。每个这样的 $t$ 选出该文的整数 $s=s(t)\in[t,2^dt]$，则 $g(s)\asymp_\delta A_s$，且 $s$ 满足该文 (1)–(2)。用 $\omega(t)=t^3 g(t)^2$。当 $C_0$ 取得充分大，可选一批合用的纪录 $I$，有
$$
  \min_{t\in I} t\to\infty,\qquad
  2s(t)\le\ell/4,\qquad
  \sum_{t\in I}\omega(t)\gtrsim_\delta B,\qquad
  \max_{t\in I}\omega(t)=o(B).                                    \tag{4}
$$
此处及下文 $C_0$ 可依赖 $\delta$。

为证，先由二进壳的轴值上界 $B\lesssim 1+D+\sum_{t\le n}\omega(t)$，和中暂取所有二进半径。把每个非纪录归给此前最近纪录，半径放大 $2^h$ 后权至多为该纪录权的 $2^{-2h}$。若纪录不合用，把它归给 $[t,2^dt]$ 上 $r^{5/2}g(r)$ 最大的二进 $r$，平局任取。由[选壳证明](order.md#何时可选这些壳)，$r>t$ 是纪录，且 $\omega(r)/\omega(t)\ge 2^{2d/5}$。反向至多 $d$ 个前驱，$d2^{-2d/5}<1/2$，故递推归并只付固定常数。到达 $t>\ell/2^{d+3}$ 就不再前推。这样的末端与原来的更大半径总权至多
$$
      C_d (n/\ell)^3 D \le C_d C_0^{-3} B ,
$$
因为 $\omega(t)\lesssim D_t\le (n/t)^3D$ 对 $t\le n$ 成立，并且 $\ell/n\to0$。取 $C_0$ 充分大可吸收。由 (1)，任何固定初段也可舍去，慢慢增加初段即可。得 (4)。有界倍率上 $\omega(t)\asymp_\delta D_{s(t)}$，用 $G$ 的位置比较和 $X$ 的固定倍率倍增即可。

## 随机选点的同迹二点权

在两份共同的窗中置
$$
 b_x=\mathbb E_2\sum_q\widetilde L_q(x),\qquad
 J(x,y)=\mathbb E_2\sum_q\widetilde L_q(x)\widetilde L_q(y).
$$
由[触面二点及位置比较](../../large-charge/rootcore.md#条件矩与正向推论)，有 $b_x\asymp A,\ J(x,y)\le C A G(x-y),\ \mathscr U\asymp X_n$。取 $x\in W_n$ 到窗外距离大于 $\ell$，按 $L_p(x)$ 偏置选 $p$ 的根律记 $\Pr_{*,x}$。下证对任意固定 $\zeta>0$，存在 $a>0$ 使
$$
 \Pr_{*,x}\left\{
       \sum_{|y-x|\le\ell/4} L_p(y)J(x,y)<a A B
                        \right\}<\zeta .                           \tag{5}
$$
常数与 $x$ 一致。根的高度与 $n$ 可比，$g(2x_1)\gtrsim_\kappa A_{x_1}$ 由合格性和对数凸性给出。

先按[顺序差 (3)](order.md)取失败率小于 $\zeta/8$ 的参数 $\delta$、最小间距倍率和固定试验个数 $m$，使用其正比例壳达到门槛的版本。用这个 $\delta$ 作 (4)，从 $I$ 按权 $\omega$ 独立抽 $m$ 次。因 (4)，任两次所选 $s$ 不足最小间距的概率趋零，理由是每个这样的邻域只有依赖 $\delta$ 和间距的有界多个二进 $t$。最大半径为 $o(n)$。给定合格的试验表，在根律下以至少 $1-\zeta/6$ 的概率有至少 $\theta m$ 个壳达到
$$
                \sum_{y\in V_s(x)} L_p(y)\ge \theta X_s,
     \qquad V_s(x)=x+(Q_{2s}\setminus Q_{\lfloor s/2\rfloor})
$$
其中 $\theta>0$ 固定。统一性可由反例序列或先取每个固定 $n$ 的所有有限表再取自由盒极限得到。反过来，若固定样本中达标壳的总权占比小于 $\theta/2$，那么抽到 $\theta m$ 个达标壳的概率至多一半。故除去小于 $\zeta/2$ 的概率，达标壳总权至少 $c_\zeta B$。每个 $y$ 被环带覆盖的重数有固定上界，得
$$
       \sum_{t\in I} A_{s(t)}\sum_{y\in V_{s(t)}(x)}L_p(y)
                    \ge c_\zeta' B .
$$

对任意 $\lambda>0$，在此和式中只计 $J(x,y)<\lambda A A_s$ 的点对，其根期望至多为 $C\lambda B$。事实上 $\mathbb E_{*,x} L_p(y)=J(x,y)/b_x$，每层代价至多 $C\lambda D_s$，且 $\sum_{t\in I}D_{s(t)}\lesssim_\delta B$，因为 $\omega(t)$ 在一范数小于 $t$ 的不交比例环带中各有相应的平方和下界。取 $\lambda$ 充分小用 Markov 不等式，再对剩余各项以 $J(x,y)/(\lambda A)$ 替代 $A_s$，用重数上界即得 (5)。

## 典型一条迹上的局部核

把全格用边长 $\ell$ 的整数格盒分割，平移在一个周期内均匀，令 $\Pi(x,y)$ 为 $x,y$ 在同格的概率。置
$$
                           K(x,y)=\Pi(x,y) J(x,y).
$$
若 $|x-y|\le\ell/4$，则 $\Pi(x,y)\ge(3/4)^3$。若 $|x-y|\ge\ell$，则为零。对每个固定分割，$J$ 在各个格盒的对角块为半正定，故 $K$ 半正定。令 $Z_p=\sum_{q,x}L_p(x)\widetilde L_q(x)$。由[单迹能量均值 (6)](../../large-charge/rootcore.md)及[总重叠三矩 (1)](../../large-charge/rootbubble.md)，
$$
 \widehat{\mathbb E}U_p\lesssim X_n,\qquad
 \widehat{\mathbb E}\frac{(L_p,G L_p)}{U_p}\lesssim B,\qquad
 \widehat{\mathbb E}\frac{\mathbb E_2 Z_p^3}{U_p}\lesssim A B^2 .
$$
最后一式用 $\sum_p Z_p^3\le(\sum_p Z_p)^3$ 及 $D/\mathscr U\asymp A$。

在 $\widehat{\Pr}$ 下再按 $L_p(x)/U_p$ 抽根，恰好先按 $b_x/\mathscr U$ 抽根再依 $\Pr_{*,x}$ 选迹。边界带质量占比 $O(\ell/n)=o(1)$。取 $0<\alpha<\min(\epsilon,\eta)/4$，在 (5) 中取 $\zeta$ 充分小。由 Markov 同时应用于三个均值和 (5) 的坏点质量占比，以至少 $1-\epsilon$ 的概率有
$$
 U\le C X_n,\qquad (L,G L)\le C B U,\qquad
 \mathbb E_2 Z_p^3\le C A B^2 U ,
$$
且 (5) 的和式下界成立的点占 $L$ 质量至少 $(1-\alpha)U$。在这些点上有 $(K L)(x)\ge c A B$，且由 $J\le C A G$ 得到 (2) 中的局部势下界。进一步删除 $(G L)(x)>C_1 B$ 的点，取 $C_1$ 充分大损失不超过 $\alpha U$，得到 $F_0$。以 $L|_{F_0}/L(F_0)$ 试验正容量得下界。反向对任一支于 $F_0$ 的概率 $\mu$ 有
$$
              cB\le(\mu,G L)\le (\mu,G\mu)^{1/2}(C B U)^{1/2},
$$
即得 (2)。

## 把任意大子集放回同一小盒

固定满足上节结论的 $p$，任取 $F$ 如题，记 $f=L\mathbf1_F$。有
$$
   (f,K L)\ge c(\eta-\alpha)A B U,\qquad
   (L,K L)\le C A(L,G L)\le C' A B U .
$$
由半正定性，$(f,K f)\ge c_\eta A B U$。所以可以固定一种分割，记格盒为 $C$，使
$$
   \mathbb E_2\sum_{q,C} Z_{q,C}^2\ge c_\eta A B U,\qquad
    Z_{q,C}=\sum_{x\in C} f(x)\widetilde L_q(x).
$$
分割只依赖 $p,F$ 及确定的核。因 $\mathbb E_2 Z_p\lesssim A U$，去掉 $Z_{q,C}<c' B$ 的项至多损失 $C c' A B U$。余下每项都要求 (3) 中的事件 $H$ 发生，取任一有正贡献的格内点作中心即可。于是取 $c'$ 足够小，有
$$
 c'' A B U\le\mathbb E_2[Z_p^2\mathbf1_H]
       \le (C A B^2 U)^{2/3}\Pr_2(H)^{1/3}.
$$
由此得 (3) 下界，上界直接用一矩。全程没有对可选子集的个数求并。这里只约束高份额子集，尚不排除极少份额的点支撑大容量。
