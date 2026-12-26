# 任意分量的两侧时钟与扩大后的角代价

**研究推导，待复核。** 用[两组已达点](stiffness.md)的有限自由格图或偶周期图、时钟、角代价 $I$ 与初始可达集 $A=C_D^a,E=C_B^a$。允许任意固定 $N\ge2$，零场，最近邻边强 $\beta>0$。以 $V$ 记全体格点，$b$ 如[两组有理外场 (1)](tangent.md)，定义
$$
 I_\downarrow(A,E)=
     \min_{\substack{J\supset A,\ T\supset E\\J\cap T=\varnothing}}
                         I(J,T) .
$$
给定 $A,E$，在 $A\cap E=\varnothing$ 上，$0\le a<a+s\le1$，有
$$
   \boxed{\quad
      \Pr(C_D^{a+s}\cap C_B^{a+s}=\varnothing\mid A,E)
           \le \exp\{-c s^2 b(I_\downarrow(A,E),|V|)\} .
     \quad}                                                         \tag{1}
$$
还可给出时刻 $a$ 两组内部的开闭，常数只读 $N,\beta$。此处没有先固定活动平面长度。$N=4$ 可用[两块扩张](block.md)把 $I_\downarrow$ 换成 $I$。$N=2,3$ 直接用[原式](stiffness.md#条件不相连概率)且无需对数损失。一般 $N$ 的 (1) 仍需控制该最小值。

## 用真实余域的两点

按[两次时钟](stiffness.md#两端现有的开图给出余域比较)的顺序，给定 $A,E,T=C_B^t,J=C_D^u$，其中 $a\le u\le t\le a+s$，$A\cap T=\varnothing$。记
$$
       U=(J\cup T)^c,\quad P=\{p\in U:p\sim J\},\quad
       R=\{x\in U:x\sim T\},\quad
       Q=R\setminus P,\quad W=U\setminus(P\cup Q).
$$
写 $n(J,T)$ 为 $J,T$ 间的直接边数。用 $p\leftrightarrow x$ 表示 $U$ 内的原符号 FK 连通，则
$$
  b(I(J\cup P,T\cup Q),|V|)
     \le C n(J,T)+ C \sum_{p\in P,\ x\in R}
                       \Pr(p\leftrightarrow x\mid A,E,T,J).          \tag{2}
$$
这里所有集合均可不连通。

确实 $J\cup P,T\cup Q$ 间的直接边除 $J,T$ 间的边外，每一条都给出 $p=x$ 或 $p\sim x$，重数有界。后一类的原开率均匀离零，因给定半径时至少为 $\tanh(\beta r_p r_x)$，半径的乘积再用[关边下的单点下界](stiffness.md#两端现有的开图给出余域比较)。故两组间的全部直接边代价至多是右端。在 $a\ge0$ 上，$b(a,|V|)$ 对 $a$ 为一致 Lipschitz，这由定义求导可见，因而只须处理去掉这些边的角代价。

给定 $W$ 以外的垂直投影，不给 $P,Q$ 的纵向号。割边关闭的额外作用不触 $W$，在 $P,Q$ 上只读垂直投影。余下正是[两组有理外场](tangent.md)中的 $W$ 和辅助号 $P,Q$，辅助号之间相邻时用边强 $\beta r_p r_x$。故去掉直接边后的角代价代入 $b(\cdot,|V|)$，至多为 $C$ 乘
$$
                 \mathbb E[S_P S_Q\mid A,E,T,J],
$$
这里已对外投影再平均，并用 $b$ 对第二变量不增。

说明如何把每项放回实际连通。给定全部垂直投影，$U$ 的原符号图自由，写其符号二点为 $G(i,j)$。固定一对 $p\in P,x\in Q$。相应的 $S_P,S_Q$ 乘积项至多为常数乘 $w_iw_jG(i,j)$，其中
$$
 \begin{array}{ll}
      i=p,\ w_i=1&\text{或 }i\in W,\ i\sim p,\ w_i=r_i,\\
      j=x,\ w_j=1&\text{或 }j\in W,\ j\sim x,\ w_j=r_j .
 \end{array}
$$
当 $i=j$ 时仍取乘积。用给定半径的符号 Griffiths 逐边连接，
$$
                  G(p,x)\ge c\,r_p r_x w_i w_j G(i,j).
$$
在已经相同的一端可直接乘一个不超过一的 $r_p$ 或 $r_x$。$G(i,j)$ 分别随 $r_p,r_x$ 不减，$w_i w_j$ 不读这两处半径。给定其它资料时，单点半径的条件均值一致离零，故可对 $p,x$ 逐次用一维正关联去掉 $r_p r_x$。再用重数有界得 (2)。这里的单点积分在给定可达集后进行，不在已钉死外邻投影的律下进行。

## 时钟

给定 $A,E,T$，按[原两次导数 (6)](stiffness.md#两次时钟导数)，$M(u)=\mathbb E[n(J,T)\mid A,E,T]$ 满足
$$
           M'(u)+C M(u)
               \ge c b(I_\downarrow(A,E),|V|).
$$
因为 (2) 左边的两组恰为 $A,E$ 的不交扩大，右边的原连通和由首次向 $U$ 喷洒的速率控制。故 $M(t)\ge c(t-a)b(I_\downarrow(A,E),|V|)$。最后两组首次合并的速率控制给出 (1)，与所引推导相同。若能预先界定所有分离状态下 $\min(|P|,|Q|)\le n_0$，以上每一步均可把 $|V|$ 换成 $n_0$。

特别 $I_\downarrow\le1$ 时 (1) 不含体积损失。大代价时仍有 $b(I_\downarrow,|V|)\ge I_\downarrow/\log(2+|V|)$。后一项单独使用不能直接令周期体积趋于无穷。
