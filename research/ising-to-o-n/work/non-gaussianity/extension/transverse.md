# 普通迹避点核的逐次投影失效

**研究推导，待复核。** 取有限零场铁磁 XY 图，$z_i=e^{\mathrm i\theta_i}$，先验是独立 Haar 概率，作用为 $\sum_{i<j}2T_{ij}\operatorname{Re}(z_i\bar z_j)$，$T$ 对称非负、零对角。写 $G_{ij}=\mathbb E z_i\bar z_j$。沿用[首达割面](../../large-charge/firstsurface.md)的普通开迹，令 $U^B$ 为两端和整条开迹都在 $B$ 中的质量矩阵，取全图归一，允许闭圈任意离开 $B$。有
$$
             U^V=G,\qquad 0\le U^B_{ij}\le G^B_{ij},
$$
这里 $V$ 为全图，$G^B$ 为自由诱导子图二点，后一个不等式用[未出界路径的配分比](../../large-charge/firstsurface.md#证明与精确余项)。

全图先去掉一个点 $a$，对任意实源有[横向比较](../../embedding/association/port-sine.md)
$$
             G/G_{aa}\preceq U^{V\setminus\{a\}} .
$$
斜线表示 Schur 补。如能将这个比较逐次用于 $U^B$，就可按任意次序投影，最后对非负源得到[正源延拓](../../large-charge/positiveobstacle.md)所需的常数一。本文给出以下反例，分析障碍出现在哪一种响应上。

**命题。** 存在有限铁磁图，$B=I\sqcup\{s\}\subset V$，$I$ 只有两个点且它们不相邻，$w=\mathbf1_I$，使 $U^B$ 正定且
$$
  \boxed{\qquad
      w^{\mathsf T}\big(U^B/U^B_{ss}-U^I\big)w>0 .
  \qquad}                                                        \tag{1}
$$
删 $s$ 这一步的两条边可以任意弱，整个图的最大边强度也可任意小。构造使用大度数。结论不否定一次将整个 $V\setminus I$ 投影掉的比较，也不否定存在某个较佳的投影次序。

## 同一真空上的算子

在全图将自旋改为 $\sqrt{x_i}z_i$，取平方半径 $0\le x_i\le1$，记配分函数 $Z(x)$。对函数 $F$ 设
$$
  L_i F(x)=\int_0^{x_i} F(x_1,\ldots,t,\ldots)\,dt,\qquad
  [P]=\frac{(P Z)(\mathbf1)}{Z(\mathbf1)} .
$$
$P$ 可以是互相交换的 $L_i$ 的收敛级数。以 $L_B$ 表示对角算子矩阵，定义
$$
 K_B=(1-L_BT_{BB})^{-1}L_B,\qquad
                       U^B=[K_B].                                \tag{2}
$$
这里第二式是恒等式。事实上，零源有向流在 $i$ 的入出度均为 $n_i$ 时，在 $Z$ 中带因子 $x_i^{n_i}$。在该流上添加一条从 $j$ 到 $k$ 的指定开迹，若它在 $i$ 的顶点序列中出现 $\ell_i$ 次，计入末端，则逐点均匀配对给出 $n_i!/(n_i+\ell_i)!$。这恰是 $L_i^{\ell_i}x_i^{n_i}$ 在一处的值。每步另乘 $T$，箭头编号数与重数阶乘抵消，见[双向剥离](../bubble/return.md#两个端段)。在 $B$ 中对所有有序步列求和就得到 (2)。设图上最大行和为 $M$，长度 $l$ 的各项对无穷范数的作用总和至多
$$
    M^l\frac{|B|^{l+1}}{(l+1)!}
$$
，因为 $\prod_i1/\ell_i!\le |B|^{l+1}/(l+1)!$。因此这里的几何级数和下文的分块运算都可直接在连续函数空间上使用。

写 $\xi=T_{Is}$，$d=(K_B)_{ss}$，$b=w^{\mathsf T}K_I\xi$。按首次到达和最后离开 $s$ 分解，得到
$$
 (K_B)_{II}=K_I+K_I\xi d\xi^{\mathsf T}K_I,\qquad
 (K_B)_{Is}=K_I\xi d .
$$
所以有精确式
$$
      w^{\mathsf T}\big(U^B/U^B_{ss}-U^I\big)w
          =[d b^2]-[db]^2/[d].                                  \tag{3}
$$
虽然 $[\,\cdot\,]$ 在非负系数上为正，右端未必有方差的符号。全图第一步给非正号，下面令它在后续一步严格为正。

## 两个内部点

写 $I=\{1,2\}$，令 $\xi=(\varepsilon,\varepsilon)^{\mathsf T}$，$s$ 没有其他邻点，$1,2$ 的外图对称。在 $\varepsilon=0$ 时把其他点平方半径都置一，将 $Z$ 写为 $Z_0(x,y)$。记
$$
 A=[L_1]_0,\qquad B_2=[L_1^2]_0,\qquad C=[L_1 L_2]_0 ,
$$
下标零表示在 $\varepsilon=0$ 取值。此时 $Z$ 与 $x_s$ 无关，$d=L_s$，$b=\varepsilon(L_1+L_2)$ 对所有参数精确成立。故 (3) 除以 $2\varepsilon^2$ 后极限为
$$
                         B_2+C-2A^2 .                            \tag{4}
$$
只需使 (4) 严格为正。$U^B$ 在 $\varepsilon=0$ 是对角为 $A,A,1$ 的矩阵，$A>0$，故小扰动后仍正定。

先考虑
$$
      Z_0(x,y)=e^{p(x+y)}F(x,y),\qquad
      F(x,y)=I_0(2q\sqrt{xy}),\quad q>0,\quad p>q ,
$$
其中 $I_0(t)=\int e^{t\cos\theta}\,d\theta/(2\pi)$。写 $a=\partial_x\log F$，$b_0=\partial_x^2\log F$，$c_0=\partial_x\partial_y\log F$，均在 $(1,1)$ 取值。由 (2) 的积分和 Taylor 公式，
$$
 \begin{aligned}
 A&=p^{-1}-a p^{-2}+(b_0+a^2)p^{-3}+O_q(p^{-4}),\\
 B_2&=p^{-2}-2a p^{-3}+3(b_0+a^2)p^{-4}+O_q(p^{-5}),\\
 C&=p^{-2}-2a p^{-3}+(2b_0+c_0+3a^2)p^{-4}+O_q(p^{-5}).
 \end{aligned}
$$
例如 $B_2$ 的被积函数是 $r e^{-pr}F(1-r,1)/F(1,1)$，$C$ 用两变量积分。余项只用 $F$ 在单位方块上有界的三阶导数以及指数尾。于是
$$
 \lim_{p\to\infty}p^4(B_2+C-2A^2)
      =b_0+c_0
      =\tfrac12\frac{d^2}{dt^2}\log I_0(2qt)\Big|_{t=1}
      >0.                                                       \tag{5}
$$
末式是 $2q^2$ 乘上正密度下 $\cos\theta$ 的方差。严格正号来自两个平方半径同时改变的曲率，分别估计两条返回路的同点重访会遗漏它。

## 有限图实现

固定 $q$ 及足够大的 $p$。给 $1,2$ 各接 $m$ 个独立叶点，$T=\sqrt{(p-q)/m}$。另添 $m$ 个公共邻点，每个以 $T=\sqrt{q/m}$ 接到 $1,2$。这些外点没有其他边。把外点逐个积分，所得 $Z_0(x,y)$ 为
$$
 \begin{aligned}
 &I_0(2\sqrt{(p-q)x/m})^m I_0(2\sqrt{(p-q)y/m})^m\\
 &\qquad\cdot\int_0^{2\pi}
 I_0\!\left(2\sqrt{\frac q m(x+y+2\sqrt{xy}\cos\theta)}\right)^m
                    \frac{d\theta}{2\pi}.
 \end{aligned}
$$
由 $\log I_0(2\sqrt u)=u+O(u^2)$，它在单位方块上一致收敛到 (5) 所用的配分函数。$A,B_2,C$ 都只涉及正分母及有界积分，故对固定充分大的 $m$，(4) 已严格正。最后加上足够弱的两条 $s$ 边即得 (1)。

这里先把外点对普通开迹关闭，留下这些点对全图真空的作用。如果从原核 $G$ 开始直接对外点和 $s$ 同时做线性预测，早先横向上界中的松弛量仍可使用。(1) 没有计算该松弛量。它排除的是每次用当前避点核重新开始的无损证明，和[逐条恢复真实边的反例](../../large-charge/positivefailure.md)不同。
