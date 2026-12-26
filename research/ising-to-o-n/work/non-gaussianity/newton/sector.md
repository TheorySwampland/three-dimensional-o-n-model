# 无须知道切口也能辨认内臂的颜色

**研究推导，待复核。** 用[一访切口的定位](locate.md)的三维模型、偶周期端点、极限次序和 $r,s,u,v,e,\lambda,F,W$ 记号。设 $N\ge4$，$2\le\rho<3$，不需要 W。这里给出跨距失效时的一个必要条件。起点和两张表能够区分一根隐藏桥是否加入某一实轴，即使不再给切口。还可从另一角度限制这种区分所用的起点信息。

## 区分两个块

在[两种资料](locate.md#两种资料)的普通桥上，给出真起点 $x$，仍用 $I$ 表切口，$S,T$ 依次为内臂、外臂。固定三个正交块 $A,B,C$，维数和为 $N$，并要求
$$
      d_A,d_C\ge1,\qquad d_B\ge2,\qquad d_A+d_B\le4 .
$$
在余图 $\mathbf1-S-T$ 上读各块的实际平方半径 $a_0,b_0,c_0$。取 $b=b_0+T$。等先验比较两种试验
$$
 \begin{array}{c|ccc}
      &a & b & c\\ \hline
       \mathrm A & a_0+S & b_0+T & c_0\\
       \mathrm C & a_0   & b_0+T & c_0+S
 \end{array}
$$
给出 $(x,a,b)$，没有 $I$。因 $c=\mathbf1-a-b$，同时知道全部三块的振幅。

在初图真空的三块振幅原律下取平均，用 $G_A,G_B,G_C$ 分别记给定这些振幅以后的球面二点，实色都乘 $\sqrt2$。写
$$
       P_i=\lambda_i G_B(i,W),\quad
       R(x)=G_A(x,P),\quad L(x)=G_C(x,P),\qquad
       M=\mathbb E\sum_x F_x R(x)=\mathbb E\sum_x F_x L(x).
$$
最后的等号见[两段染色](../traceaxis/color.md#一份公共的底层测度)，两份未归一数据律恰是 $F_x R(x)$ 与 $F_x L(x)$ 乘真空振幅律及位置计数，$M\asymp b_r\sqrt u$。对任意 $1/r\le t\le1/4$，有
$$
 \boxed{\quad
       \limsup_{\rm vol}\frac1M\,\mathbb E\sum_x F_x\min(R(x),L(x))
                       \lesssim_k e t^{-\gamma}+t^\sigma .
        \quad}                                                       \tag{1}
$$
$\gamma,\sigma>0$ 见[定位 (1)](locate.md#两种资料)。故若 $v=o(u^{2+\eta})$，$\eta>0$，取充分大固定 $k$，则两律的总变差距离在热力学下极限后趋于一。特别可取 $d_A=1,\ d_B=2$。

确实，用 $(x,b)$ 作定位得到 $\widehat I$，再用 $(x,a+b)$ 按 $d_A+d_B$ 维块作同一定位得到 $\widehat J$。当二者相距至多 $2tr$ 时判为 $\mathrm C$。在 $\mathrm C$ 下两份估计各按第一种读数，故误判率至多为 $C_k e t^{-\gamma}$。
在 $\mathrm A$ 下第一份不变。只看第二份时 $a+b=a_0+b_0+S+T$，故 $\widehat J$ 以至多 $C_k(3t)^\sigma$ 的概率落在 $I$ 的 $3tr$ 内。两份误判率之和给 (1) 左侧上界。这一推理不用两份定位误差条件独立。

## 只删去真起点

进一步设 $N\ge6$，$d_A=d_B=2$，$\rho<12/5$，$e\le1$。则
$$
 \boxed{\quad
      \limsup_{\rm vol}\frac1M\,\mathbb E
                   \left|\sum_x F_x(R(x)-L(x))\right|
                          \lesssim_k \sqrt e .
        \quad}                                                       \tag{2}
$$
这也允许在绝对值内限于任一由 $b$ 选取的起点子集。因而任意固定个数的这类子集的编号不能替代 (1) 中的真起点。

为证，给定 $b$，互补 $N-2$ 维块的二点记为 $G_*$。先在互补块取任意二维子平面 $D$，记在其实际平方半径上的二点为 $G_D$。由[内臂的振幅比较 (1)](reveal.md#平均掉内平面)对 $0\le F'\le F$ 有
$$
   \limsup_{\rm vol}
      \mathbb E\big|G_D(F',P)-G_*(F',P)\big|\lesssim_k M_\infty\sqrt e ,
$$
其中 $F'$ 只依赖 $b$，$M_\infty$ 为 $M$ 的热力学极限。要换到互补块内的 $A$ 或 $C$，因目标块至少二维，故在其中取 $D$ 再按目标块的平方半径作条件期望。条件转动对称使二点恰变为目标块的二点。
用条件 Jensen 及三角不等式得到 (2)。这一段未处理目标块只剩一个实轴的情形。

## 用条件磁二点移动起点

给一个确定的球面图，写 $K$ 为单色二点，固定非负窗 $F$。在 $F$ 的支撑上取 Markov 转移
$$
         T_K(x,y)=\frac{K(x,y) F_y}{K(x,F)}
$$
（零分母时留在原点）。对任意非负窗 $p$，位置测度 $\nu(x)=F_x K(x,p)$ 满足
$$
      \boxed{\quad (\nu T_K)(H)
                \lesssim\sqrt{\nu(H)\nu(\mathbf1)}
                         \qquad (0\le H\le1).\quad}                 \tag{3}
$$
事实上，在[反平均值界 (1)](../onset/clock.md#逐点停报给出无平方和代价的反平均值界)的后一式用 $p,F H$ 两窗，令 $d_x=F_x/K(x,F)$，零分母置零。分子正是 $(\nu T_K)(H)^2$，分母是 $(\nu T_K^2)(H)\le\nu(\mathbf1)$。

固定两张表以后，在 $\mathrm A$ 下用 $G_A$，在 $\mathrm C$ 下用 $G_C$，以 $p=P$ 代入。每次都用数据中已有的表，按对应的核重新选一次起点。允许在 (3) 中让 $H$ 依赖全部表，或包含由位置和表决定的检验误差。积分用一次 Cauchy，除以 $M$，即得新的误差概率仍至多为旧误差概率开根乘常数。

因此在 (1) 的失效反设下，保留同一判别函数，即使在各自的真实内臂图上按 $T_{G_A}, T_{G_C}$ 移动任意固定步，误判率仍趋零。若同时给一枚真切口 $I=i$，只需将 (3) 中 $p$ 换成 $P_i\delta_i$，再对 $i$ 求和。这也允许在[只读外臂的定位](locate.md)中先按补块球面图移动真起点。不能据此把两种转移换成同一张无条件图的核。
