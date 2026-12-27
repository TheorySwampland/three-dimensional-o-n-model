# 每个复形式分支的满秩收敛参数族

**研究推导，待复核。** 取[形式弧的收敛证明](arc.md)的条件。置 $R=\mathbb C[[x_1,\ldots,x_r]]$，$\mathfrak p$ 为 $(F)$ 的任一极小素理想，$d=\dim R/\mathfrak p$。这里研究复形式零集的每一个分支，包括实点很少的分支。

## 结论

若 $d>0$，有收敛映射
$$
 \begin{gathered}
             A(t,v)\in t\mathbb C\{t,v_1,\ldots,v_d\}^r,\qquad
                        \mathfrak p(A)=0,\\
        \operatorname{rank}_{\rm gen} A=d,\qquad
     \ker\big(R\longrightarrow\mathbb C[[t,v]],\quad x\mapsto A\big)
                         =\mathfrak p .
 \end{gathered}                                                       \tag{1}
$$
并且 $Z_A$，即在固定 $v$ 后从 $Z_0$ 按 $t$ 控制提升的磁表，亦在 $(t,v)$ 共同小球内全纯。$d=0$ 时用零映射。若 $\mathfrak p=0$ 则 $F=0$，可取 $A=tv$。

## 选一份不落在其它分支上的形式弧

先记两个形式环事实。给 $w\notin\mathfrak p$，存在 $b(t)\in t\mathbb C[[t]]^r$，$\mathfrak p(b)=0$ 且 $w(b)\ne0$。确实给商环作形式 Noether 归一化，使之有限于 $\mathbb C[[y_1,\ldots,y_d]]$，按[形式首一多项式](../relative/family.md#一个局部化的素理想)逐次降变量即可。$w$ 的主理想在基环中含非零元 $g$，在分式域中表示 $1/w$ 再清分母即可。

令 $y=a s$ 为使 $g(a s)$ 非零的一条直线。由整扩张的素理想上升，沿该直线可取一个商整环有限于 $\mathbb C[[s]]$ 且仍含这个基环。其分式域可嵌入复 Puiseux 域，见[形式 Puiseux 的实闭性](../relative/arc.md#实形式环的取弧)再添 $\mathrm i$。取共同分母使 $s=t^e$，各 $x_i$ 的像因整性均无负幂。常数项给到 $\mathbb C$ 的满同态，由局部性各 $x_i$ 常数项均为零。因此这就是一条形式弧，且 $g$ 非零保证 $w$ 非零。

另取 $c=r-d$。有 $c$ 个 $f_i\in\mathfrak p$、$h\notin\mathfrak p$ 及原变量中的 $c$ 列 $E$ 满足
$$
                    h\mathfrak p\subset(f),\qquad
                   J=\det(Df E)\notin\mathfrak p .
$$
这里可取恰好 $c$ 个，因[逐变量证明](../relative/family.md#一个局部化的素理想)每加一项就是一次有限整扩张，降一个变量而不改商环维数，直到零理想。换回原坐标后取任一非零小式即可。

令 $D$ 为一枚在其余极小素理想中且不在 $\mathfrak p$ 中的元素。由前文取弧 $b$ 使 $D h J$ 在其上不为零。取 $k=\operatorname{ord}J(b)$，$N$ 充分大，使
$$
                     q=N+1-k>\max(k,\operatorname{ord}(Dh)(b)) .
$$
因 $D\mathfrak p\subset\sqrt{(F)}$，任何令 $F$ 消失而 $D$ 不消失的形式弧都在本分支。

## 给所有自由变量加独立参数

令 $E'$ 为其余 $d$ 列。在 $v\in\mathbb C^d$ 上同时作
$$
 \begin{aligned}
         Y&=[b]_N+t^{N+1}E'v,\\
         A&=Y+t^q E\operatorname{adj}(Df(Y)E)z(t,v),\qquad f(A)=0 .
 \end{aligned}                                                       \tag{2}
$$
由[逐次修正](arc.md#把自由分量改成多项式)，$z$ 存在，各 $t$ 系数是 $v$ 的多项式。因仅除以 $[t^k]J(b)$ 这一非零常数。故 $\mathfrak p(A)=0$。对每个固定的 $v$，$A$ 在 $E$ 的分量上满足[形式孤立](arc.md#这是允许改动分量上的孤立弧)。其它分量是多项式。由[法向秩](rank.md#结论)及[收敛隐函数](inverse.md)知这条 **$A(\cdot,v)$ 自身**收敛。

说明逐个 $v$ 的结论给联合收敛。用权
$$
                \tau^\alpha=t^i v^\beta,\qquad
                          \operatorname{wt}(\tau^\alpha)=i-|\beta|
$$
作一次计数。$Y$ 的每个第 $i$ 次系数的 $v$ 次数至多 $i$。$f(Y)$、$Df(Y)$ 和其余有限乘积也如此，且在 $A$ 的修正方程中只需除以固定的 $t^{N+1}$。更具体地，除后写为
$$
                   0=u(t,v)+\lambda z+
                          \sum_{i\ge1}t^i\sum_\gamma p_{i\gamma}(v) z^\gamma ,
                   \qquad\lambda=[t^k]J(b).
$$
把无 $z$ 项全放入 $u$。则 $\deg_v u_i,\deg_v p_{i\gamma}\le i+N+1$，且 $p_{i\gamma}\ne0$ 时 $q|\gamma|\le i+N+1$。

令 $D_0=N+1$，取 $D_1$ 充分大。逐次代入得 $\deg_v z_n\le D_0+D_1 n$。确实一项的上界为 $i+N+1+|\gamma|D_0+D_1(n-i)$，由 $i\ge1$ 和 $|\gamma|$ 的上界即可闭合。故 $[t^n]A$ 的次数也至多 $C(n+1)$。

对 $v$ 用 Baire 定理，在一个复多圆盘上可取统一的 $|[t^n]A|\le C^{n+1}$。这是因为每个正整数 $C$ 对应的条件为闭，所有 $C$ 的并覆盖。用该圆盘心处的 Cauchy 估计及线性次数界，在任何固定有界 $v$ 域上只须将 $C$ 换成更大的常数。故 $A$ 在原点联合收敛。再由[小控制解](../analytic/flow.md#路径定理)沿 $u\mapsto A(ut,v)$，得全纯 $Z_A$。

## 三种秩

$E'$ 上的 $d$ 个自由分量对 $v$ 的导数为 $t^{N+1}1_d$，故一般秩至少 $d$。由 $\mathfrak p(A)=0$，形式秩至多 $d$。用[一般秩不超过形式秩，命题 2.1](https://arxiv.org/pdf/2008.13130#page=11)，两者均为 $d$。于是形式核等于 $\mathfrak p$，因为在有限维 Noether 局部整环中再除以非零素理想会使维数严格降低。这证明 (1)。
