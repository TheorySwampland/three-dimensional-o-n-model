# 两条实际链的局部有号和与整盒对数的方向

**研究推导，待复核。** 三维临界自由 XY，两个实际时刻及其前后步按[两动点](mobile.md)取同一通道，磁律趋于同一无非磁三次正底的 $Q$。现在固定输入空间权 $a\ge4$，以[混合距离](duality.md)的二阶为准。令 $\mathscr L=\log(e/d)$，$d\downarrow0$，所需的任意预定大固定倍 $\mathscr L$ 窗口内有共同上盖
$$
                              d_{2,a}(j)\le d .                     \tag{1}
$$
给定应用中需先取所用的有限窗口倍数，证明结束前不再增大。真壁余量与 $\mathscr L$ 的比趋于无穷。单个时刻两侧实际字母律记 $p,q$，$\mu=(p+q)/2$。只需各自在自己的原格上有实现，不要求两份真角耦合。固定充分大的 $A>10$。本组取 $L$ 为不小于 $\mathscr L^2$ 的最小奇数，$m=C_1 L^4$ 取[地方试验 (3)](../trial/color.md#有限范围)的充分大整数。$B_l$ 是格胞上的半宽 $l$ 盒。

## 不截掉实际差

在每个留足余量的相对时刻有一个立方群不变、只读 $B_{3L+2}$ 的实函数 $T$，令 $T_i=\tau_i T$。取
$$
     J_i=i+B_m,\qquad \ell_J=\log(p_J/q_J),\qquad
     E_i=\{|\ell_{J_i}|> A\mathscr L\},\qquad
     B_i^{\rm bad}=E_i\cup\{|T_i|>d^{1/2}\}.
$$
对 $P=p,q$ 都有
$$
                          P(B_i^{\rm bad})\le d^{3/8}.               \tag{2}
$$
并且当两份记录 $y,y'$ 在一只内盒 $C$ 外相同，$C+B_{4L}\subset I$ 时，凡所用局部盒已给足，
$$
    \sum_{i\in I}(T_i(y)-T_i(y'))=
          \sum_{i\in I}\delta\tau_i(\Pi^p_{3L} F_p-\Pi^q_{3L}F_q).
                                                                    \tag{3}
$$
$\delta$ 表无撇减有撇，$F$ 用[共同实际代表](commute.md)。式 (3) 在所有这些表对上逐值成立。特别即使局部概率比不在 $[1/2,2]$ 仍用此式。$B_i^{\rm bad}$ 只为称呼一件坏事件，与半宽盒不同。

具体地，按[移动势 (1)–(2)](couple.md#递推)在窗口内部写
$$
       F_p^\sharp-F_q=c_*+\sum_\alpha(\tau_{e_\alpha}-1)Z_\alpha+V,
                               \qquad \|V\|_{1,q}\le C d .
$$
此处 (1) 可用任意小折扣，卷积上盖直接用常数 $d$。在每个所需时刻单独把窗口中心移到该处。$Z_\alpha$ 可在某个 $s>1$ 下取至多 $C d^{-C}$ 的范数及 $C d^{-C}e^{-c n}$ 的第 $n$ 层尾。确实[逐层去掉的平移差](couple.md#把每一步误差取到近二次)来自各次有原函数的实际一步以及有限次补读。给定单步余项的次数只用 $O(\mathscr L)$，原函数各自在 $n>C\mathscr L$ 有固定矩指数尾。在后面的 $\mathcal P$ 中对每个单位平移差按[面上的求和](../trial/flux.md#势的分解)重排，传递的每一项只需一次终端预测，[空间尾](../relative/reverse.md#固定输入的空间层尾)的证明对实际层次不变，次数只给 $d^{-C}$ 个平移。新输入的截幅和高低层传递在相等的函数上做，未另加空间平移差。

先取
$$
        T^0=\Pi^p_{3L} F_p-\Pi^q_{3L} F_q-c_*
                    -\sum_\alpha(\tau_{e_\alpha}-1)\Pi_L^q Z_\alpha .
$$
由求和的支撑即有 (3)。对所有同心半宽 $0\le n\le3L$ 及 $J_0$ 检查 $p/q\in[1/2,2]$。不通过在任一律下的概率至多 $C(1+L)^C d^2$。通过时 $p$ 各层的 $\sharp$ 均未截去该层，故按层尾，$T^0$ 在通过的部分的 $q$ 一阶至多 $C d+C d^{-C}e^{-cL}$。这一份有限函数的同一部分也可用 $J_0$ 换到 $p$ 上。对 $T^0$ 作空间立方群平均得 $T$，由 Markov 即有 (2)。实际势使用同一群平均，平移差的原函数受反射时沿负方向重排，故不改 (3)。

## 同一外圈的两份记录

先用[整盒试验](../trial/color.md)的 $C=B_{2R}, I=B_{3R+2L},\Lambda=B_{8R}$，令 $R=\lfloor d^{-1/30}\rfloor$。给外圈 $W=\Lambda\setminus C$。记 $S_I(y)=\sum_{i\in I}T_i(y)$。若 $\xi$ 是质量至多一的表对子概率，支在同一 $W$，并有
$$
          \xi_y\le D p_\Lambda,\quad
          \xi_{y'}\le D q_\Lambda,\quad
          \xi_{y_{J_i}}\le D q_{J_i},\quad
          \xi_{y'_{J_i}}\le D p_{J_i}
                               \qquad(i\in I)
$$
其中 $D\le d^{-C_A}$，则除 $\xi$ 质量小于任意预定 $d^{A'}$ 外，
$$
               \ell_\Lambda(y)-\ell_\Lambda(y')
                       \le S_I(y)-S_I(y')+d^{A'} .                  \tag{4}
$$
因为在 $p$ 上对 $(y',y)$、在 $q$ 上对 $(y,y')$ 各用一次[单向下界 (2)](../trial/bound.md#只凭地方支配给整盒的单向对数下界)，相减后用 (3)。只有局部支配要求到另一侧。当 $y$ 取 $p$ 典型记录时，只要 $E_i(y)$ 均不发生即可换出 $D$ 中的 $e^{A\mathscr L}$ 倍。对有撇记录亦同。$L$ 的平方对数选择能吸收这些固定负幂。

## 方向的使用

存在只读 $W$ 的 $O$，$\mu(O)\le d^{1/5}$。使在 $O^c\cap\bigcap_{i\in I} E_i^c$ 上有
$$
 \boxed{\begin{array}{ll}
      \ell_\Lambda\le S_I+d^{1/3}&\text{除 }p\text{ 质量 }d^{A'}\text{ 外},\\
      \ell_\Lambda\ge S_I-d^{1/3}&\text{除 }q\text{ 质量 }d^{A'}\text{ 外}.
 \end{array}}                                                       \tag{5}
$$
$A'$ 可任意预定。可令 $O$ 包括所有 $9R/4\le |i|_\infty\le 3R+2L$ 的 $B_i^{\rm bad}$，这些事件只读外圈。

具体地，令 $D_0$ 为 $\{|\ell_\Lambda|>d^{1/2}\}\cup\bigcup_{i\in I} B_i^{\rm bad}$。由[体积估计 (2)](../equator/sparse.md#结论)及 (2)，
$$
             \mu(D_0)\le C R^3(d^{1-o(1)}+d^{3/8}) .
$$
在外圈上要求 $p_W/q_W\in[1/2,2]$，且给定的外圈下，$\min(p_\Lambda,q_\Lambda)$ 在 $D_0^c$ 上的质量至少为 $\max(p_W,q_W)/4$。否则计入 $O$。同[外圈的两项比较 (1)](../trial/pair.md#三种检验)，失败概率至多 $C\mu(D_0)$。于是 $O$ 有所述上盖。在每个好外圈，按上述最小质量在 $D_0^c$ 上归一抽比较表，未归一的起始表在另一侧只验 $E_i^c$。比较表在整体两律上都有四倍上盖。按 (4) 分别把比较表作有撇与无撇的一方，$|S_I|+|\ell_\Lambda|\le C R^3 d^{1/2}$ 在比较表上成立，故得 (5)。

一个后果是当 $0<\eta<1/4$，在同一好部分上 $S_I>2d^\eta$ 时，除 $\mu$ 质量 $O(d^{A'})$ 外必有 $\ell_\Lambda\ge d^\eta$。确实若不然 $p_\Lambda\le 2q_\Lambda$，故可用第二行。$S_I<-2d^\eta$ 时同理用第一行。若 $|S_I|$ 很小，则对正尾用第一行，对负尾用第二行，可从两侧同时控制似然比。此处区分比较的方向，未要求同一表在未截断的整盒上受两律共同支配。
