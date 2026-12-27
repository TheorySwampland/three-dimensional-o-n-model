# 任意阶逼近形式驻定弧的收敛驻定弧

**研究推导，待复核。** 取[解析磁表与中心交织](order.md)的输入。任意三次磁重数。令 $\mathbb k=\mathbb R$ 或 $\mathbb C$，固定相应的一元形式弧
$$
                    a\in t\mathbb k[[t]]^r,\qquad F(a)=0 .
$$
则任意 $j\ge1$ 都有
$$
      \boxed{\qquad
          \widetilde a\in t\mathbb k\{t\}^r,\qquad
          \widetilde a-a=O(t^{j+1}),\qquad
                             F(\widetilde a)=0 .
             \qquad}                                               \tag{1}
$$
这里 $\mathbb k\{t\}$ 表收敛级数，最后的 $F$ 仍按形式复合。实输入可以保持实数。由[逐弧判据](order.md#判据)，沿 $\widetilde a$ 的整张磁表收敛，且 $D_*J_x^{-1}\dot{\widetilde a}=0$ 是区间内的解析等式。由[全阶恢复](../leaf/return.md)，相应的归一字母泛函在全部柱上共享一个复参数圆盘，满足正向一步。未证明在共同的实区间上这些柱同时为正。

## 把自由分量改成多项式

先作与解析性无关的一步。取 $R=\mathbb k[[x_1,\ldots,x_r]]$。记 $\mathcal B$ 是所有满足 $F(b)=0,\ b-a=O(t^{j+1})$ 的一元形式弧。取
$$
                    I=\bigcap_{b\in\mathcal B}\ker(R\to\mathbb k[[t]],\ x\mapsto b).
$$
这是根理想，$F$ 的各分量都在其中。由 Noether 性，$I$ 是有限个互不相含的素理想的交。选其中一项 $\mathfrak p$。取 $d\notin\mathfrak p$ 而在其余每一项中的元素，逐项选取再相乘即可。若无其余项取一。

按[形式素理想的小式 (3)](../relative/family.md#一个局部化的素理想)，取 $f=(f_1,\ldots,f_c)\subset\mathfrak p$、$h\notin\mathfrak p$，以及把 $c$ 个坐标放入 $r$ 个分量的嵌入 $E$，满足
$$
              h\mathfrak p\subset(f),\qquad
                     J=\det(Df E)\notin\mathfrak p .
$$
$c=0$ 时 $\mathfrak p=(0)$，故 $F$ 全零，取截断多项式即可。其它情形下 $d h J\notin I$，所以有 $b\in\mathcal B$ 满足 $(d h J)(b)\ne0$。由 $d\mathfrak p\subset I$ 知 $\mathfrak p(b)=0$，亦即 $\mathfrak p$ 的每一元素都在 $b$ 上消失。置 $k=\operatorname{ord}J(b)$。

取 $N$ 充分大使 $q=N+1-k>\max(j,k,\operatorname{ord}(dh)(b))$，置 $Y=[b]_N$。用[形式方程的修正](../relative/family.md#同一有限组系数决定可延拓性)，求
$$
     b^*=Y+t^q E\operatorname{adj}(Df(Y)E)\,v(t),\qquad f(b^*)=0 .
$$
确实除以 $t^{N+1}$ 后常项已无负次，线性项为单位 $t^{-k}J(Y)$ 乘 $v$，非线性项有因子 $t^{q-k}$，故能逐阶解出。于是 $J(b^*)$ 仍为 $k$ 阶，$(dh)(b^*)\ne0$，由 $h\mathfrak p\subset(f)$ 得 $\mathfrak p(b^*)=0$。故 $b^*\in\mathcal B$，且 $E$ 以外的分量均为多项式。

## 这是允许改动分量上的孤立弧

任取另一份驻定形式弧 $b^*+E z$，其中 $z$ 的阶大于 $\max(j,k,\operatorname{ord}d(b^*))$。它在 $\mathcal B$ 中，且 $d$ 在其上不为零，故它也使 $\mathfrak p$ 消失。若 $z\ne0$，两份 $f$ 之差乘以 $\operatorname{adj}(Df(b^*)E)$ 给
$$
                        J(b^*)z=O(t^{2\operatorname{ord}z}),
$$
与 $k<\operatorname{ord}z$ 矛盾。这里的孤立性相对于**全部原方程的形式解**，包括只有更高阶才能排除的分支。

于是对 $b^*$ 使用[补足法向](rank.md#结论)及[收敛级数隐函数](inverse.md)，就有 $b^*$ 收敛，证 (1)。证明中使用的 $f$ 可以只是形式级数，它们仅用于隔离形式分支。真正用于解收敛级数方程的函数为 $G$ 和有限组磁表上的全纯读数。

## 对驻定方向集的作用

在[非唯一性迫使的方向集](../taylor/direction.md)中可以把全部实形式弧换成**实解析控制弧**，无需缩小方向集。确实先固定形式弧的首项，再在 (1) 取 $j$ 至少为该项次数。因此无非磁三次正底的任一非空相对开片在 W 失败时，都有稠密多点，从各点可发出一个连通紧方向集的解析驻定控制弧，方向集含对径点。这里每个方向可以另取弧和半径。若能在某个开片逐点排除这样的解析方向集，便有 W。
