# 喷洒后新割上增加的齐向磁化

研究推导，待复核。沿用[条件符号喷洒](spray.md)，$N=2,3$。这里把原外边只作为齐向场处理，在新揭示出来的割上另加负表面项。这能把已存在的磁化按系数一减去。

取有限实心格子图 $S$，内边强 $\beta>0$，加任意 $Y$ 向非负场 $b_i$，$\max_i b_i$ 有界。典型地 $b_i=\beta d_i$，$d_i$ 为从 $i$ 出 $S$ 的边数。记相应均值为 $m_x$。在 $D\subset S$ 上再把自旋钉到 $Y+$，所得均值为 $m_x[D]$，若 $x\in D$ 则约定 $m_x[D]=1$。仍取 $r_i=|X_i|$，$X$ 与 $Y$ 正交，给定半径抽原 $X$ 符号自由 FK 图，再逐边按速率 $r_i r_j$ 喷洒，记时刻 $s$ 各点所在簇为 $C_i$。置
$$
           \Phi_s(x)=\mathbb E\sum_i b_i r_i r_x
                                   \mathbf1_{\{x\in C_i\}} .
$$
则对 $0\le s\le1$ 有
$$
 \boxed{\begin{aligned}
    \Phi_0(x)&=m_x,\\
    \partial_s\Phi_s(x)+C\Phi_s(x)
       &\ge c\sum_i b_i\,\mathbb E[m_x[C_i]-m_x].
 \end{aligned}}                                                       \tag{1}
$$
常数只需用到正紧逆温区间及场强上界。钉扎均值在原自旋模型重新计算，$C_i$ 的分布来自原场表的喷洒图。

## 旧外边直接扣除

对全图作 $DX_i=Y_i,\ DY_i=-X_i$ 的转动，用测试 $X_x$ 得 $\Phi_0(x)=m_x$。固定每一项的 $i$，揭示 $D=C_i$。对 $x\notin D$，令 $U=S\setminus D$，$\partial(U,D)$ 为由 $k\in U$ 指向 $l\in D$ 的边。指数钟给
$$
 \partial_s\Phi_s(x)
    =\sum_i b_i\mathbb E\!\left[
       \mathbf1_{\{x\notin C_i\}}r_i
          \sum_{kl\in\partial(U,D)} r_x r_k r_l
                  \mathbf1_{\{x\leftrightarrow k\text{ 于 }U\}}\right].
                                                                         \tag{2}
$$
给定 $D$、外部图及其余半径，原开边和喷洒开边只使 $D$ 中各点的单点半径密度多出一个不减因子，其余作用振幅比一致有界，见[揭示后的单点下界](spray.md#从外向内揭示)。故 (2) 中可用正常数下估 $r_i r_l$ 的条件平均，包括 $i=l$。内部自由 FK 及喷洒只用内部半径。

令 $\widehat\mu$ 为 $U$ 上的自旋律，原场 $b_k Y_k$ 一律保留，每条新割边 $kl$ 另加
$$
                       \beta Y_k-(\beta+s)|X_k|.
$$
给定 $D$ 和其外部半径，$U$ 内半径随机支配 $\widehat\mu$ 的半径。理由与[条件半径密度 (5)–(6)](spray.md#从外向内揭示)相同。旧场只在正交块，方向与新加的正交场一致，故正交配分的加键比较原样成立。于是 (2) 中每个 $i$ 的条件下界可取常数乘
$$
                     \sum_{kl\in\partial(U,D)}
                                     \widehat\mu(X_x X_k).
$$

在 $\widehat\mu$ 上再次作同一转动。额外负表面项使 $X$ 半径减小、$Y$ 均值增加，故
$$
 \begin{aligned}
     m_x[D]\le\widehat\mu(Y_x)
        ={}&\sum_{k\in U} b_k\widehat\mu(X_x X_k)\\
          &+\sum_{kl\in\partial(U,D)}\widehat\mu[
              X_x(\beta X_k+(\beta+s)\operatorname{sgn}(X_k)Y_k)] .
 \end{aligned}                                                       \tag{3}
$$
第二行至多为 $C\sum_{kl\in\partial(U,D)}\widehat\mu(X_x X_k)$，由给定半径的符号平均及单点下界补回 $r_k$。第一行至多为 $m_x$，无需乘常数。确实先去掉新割上的负项，再把 $D$ 中各点从 $Y+$ 放回原模型。两步都增大 $X$ 半径，放回旧符号图的边也增大 $X$ 二点。补上 $D$ 中非负的旧场项后，恰由 $\Phi_0(x)=m_x$ 控制。

代回 (2) 即得 (1) 中只计 $x\notin C_i$ 的下界。在 $x\in C_i$ 上差值至多一。又
$\sum_i b_i\Pr(x\in C_i)\le C\Phi_s(x)$，这是同样的单点下界，故得 (1)。

## 另一色的独立簇

独立地按原场表抽取 $Y$ 幅度 $|Y|$ 和相应的带场符号 FK 图，场边均接至鬼点 $\mathfrak g$。记 $B_x$ 为其根簇。则
$$
         m_x[D]-m_x\ge
          \mathbb E'\!\left[|Y_x|\mathbf1_{\{
             \mathfrak g\notin B_x,\ B_x\cap D\ne\varnothing\}}\right].
                                                                         \tag{4}
$$
事实上先对原符号图把 $D$ 接到鬼点，原来与鬼点不同的簇若碰到 $D$ 就必然接通。加场所需的重新抽图只使连通增加。此时对 $Y$ 幅度的配分比也是不减的，所以固定原幅度表做上述接通给出真正增加场强的下界。将额外场强趋于无穷，得 (4)。于是 (1) 的右端还可下估为
$$
       c\,\mathbb E'\mathbb E\left[
          |Y_x|\mathbf1_{\{\mathfrak g\notin B_x\}}
             \sum_i b_i\,\mathbf1_{\{C_i\cap B_x\ne\varnothing\}}
                                    \right].
$$
这里是按 $C_i$ 碰到另一个簇的事件计一次，未乘相交点数。如何从多尺度接触得到对所有大域一致的 $\Phi_s(x)$ 正下界仍未解决。
