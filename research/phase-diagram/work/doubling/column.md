# 两份真键下逐列的转动分部

研究推导，待复核。取任意有限铁磁球面图，$N\ge2$。设 $J_{ij}\ge B_{ij}\ge0$ 是两组边强，$J,B$ 均指对称零对角阵。每次只在无向边上加一次作用。原图使用 $J$。取一个 $a$ 维的隐子空间，$a=1,2$ 且 $a<N$，其中一根轴记作 $Y$。自旋投影到可见的正交补后记作 $p_i$，其中一根轴记作 $X$，坐标为 $x_i$。隐半径为 $r_i=\sqrt{1-|p_i|^2}$。可加任意非负场 $\sum_i h_i x_i$，期望记作 $\mu_h$，无场时为 $\mu$。

给定可见记录 $p$，隐方向是边强 $J_{ij}r_i r_j$ 的单位符号或圆周。以
$$
     K^J_{ij}=\mathbb E_J(Y_iY_j\mid p)
           =r_i r_j G^J_{ij}(r)/a
$$
记单轴的物理二点，其中 $G^J$ 是条件单位方向的点积。用 $B$ 代替 $J$ 定义 $K^B$。它们只读 $r$。记
$$
  D=K^J-K^B\ge0\quad\text{逐项},\qquad D_{ii}=0,\qquad
  d_i=\frac a{r_i^2}\sum_l(J_{il}K^J_{il}-B_{il}K^B_{il})\ge0 .
$$
符号来自 Griffiths 或 Ginibre。$d_i$ 在 $r_i=0$ 处连续延拓。给定其余方向后，在该点展开指数，隐方向积分仅余各点偶次半径，有两个 $Y$ 插入时也包括外腿的半径。

## 任意一列都可单独取测试

对可见记录上的任意光滑实函数 $A$ 及每个固定 $j$，
$$
 \boxed{\quad
 \mu_h[x_j A]
   =\mu_h\sum_i K^B_{ij}\left(\partial_{x_i} A+
           A\left[h_i+\sum_l (J-B)_{il}x_l-d_i x_i\right]\right) .
           \quad}                                                     \tag{1}
$$
取 $B=J$ 再减，得到
$$
   \mu_h\sum_i D_{ij}\left(\partial_{x_i} A+h_i A\right)
     =\mu_h\sum_i K^B_{ij} A
                      \left[\sum_l (J-B)_{il}x_l-d_i x_i\right].
                                                                    \tag{2}
$$
特别地，$j$ 不必是 $A$ 所用的点。各列分别选择 $A$ 再相加时无需构成某个函数的梯度。与[投影分部](../inequality/mobility.md)相比，这里也用到条件密度比沿每个可见坐标的显式导数。

证明取 $Q$ 为 $J$、$B$ 的两份零场记录密度之比的对数，共同先验消去。直接有
$$
             \partial_{x_i}Q=\sum_l(J-B)_{il}x_l-d_i x_i.
$$
在 $B$ 的零场完整自旋律下，转动全部 $X,Y$，取 $R x_i=Y_i,\ RY_i=-x_i$。对 $Y_j A\exp(Q+\sum h_i x_i)$ 使用期望下的 $R$ 导数为零，即得 (1)。全程在球面上转，无须对球内有奇性的先验做边界分部。

例如 $A$ 是 $r$ 的非负逐点不增函数，且对平方半径光滑。给定各坐标绝对值后，$X$ 符号是非负场 Ising，故 $\mu_h\sum_i D_{ij}\partial_{x_i}A\ge0$。于是
$$
 \mu_h\sum_i K^B_{ij} A\,\partial_{x_i}Q
                       \ \ge\ \mu_h\sum_i h_i D_{ij} A .
$$
可对每列分别用 $A=(\varepsilon+\sum_i K^J_{ij})^{-1}$，其中 $\varepsilon>0$。交换两图后也有以 $B$ 图的有场期望积分、左侧改用 $K^J$ 的同向不等式。

## 没有外场时的核

令 $K=\mu K^J$，每项为原点积的 $1/N$。置 $\bar K=\mu K^B$，后者的记录仍由 $J$ 给出。取 $A=x_k$ 得到
$$
 \boxed{\quad
       K-\bar K
           =\mu[ K^B(J-B-\operatorname{diag} d)\,V],
        \qquad V_{lk}=\mathbb E_J[x_l x_k\mid r] .
             \quad}                                                  \tag{3}
$$
矩阵按所写次序相乘。注意 $V$ 只给定隐半径，没有给定可见的方向。它逐项非负，由补读各坐标绝对值后的符号图即知。因而右边的对角修正对每项都是非正的。

若 $N-a\le2$，还有逐项比较
$$
                    K\le\bar K+\bar K(J-B)K .                      \tag{4}
$$
确实，隐、显两块都是符号或圆周。$r^2$ 的律满足[两块的格条件](../resample/spray.md#半径的最大外界和最小外界)，$K^B$ 逐项递增而 $V$ 逐项递减，故去掉 (3) 里的对角修正后，可以在每项中分离期望。这个论证也允许有可见场时对 (1) 取 $A=1$，得到
$$
        m\le \bar K_h [h+(J-B)m],\qquad
         m_i=\mu_h x_i,\qquad \bar K_h=\mu_h K^B.                    \tag{5}
$$
可见圆周有场时用场接到同一外点再用 Ginibre。

## 只在可见方向重抽并加场

另有一项不需要 $N-a\le2$ 的比较。在可见空间中选含 $X$ 的一或二维块，半径 $s_i$。取原来的零场记录，在此块内使用原图强度，另加非负场 $h$。记带半径的条件 $X$ 均值为 $m_i^s(h)$。则
$$
 \boxed{\quad
      \mu m_j^s(h)\le\mu\sum_i K^B_{ij}
                   \left[h_i+\sum_l (J-B)_{il}m_l^s(h)\right].
        \quad}                                                       \tag{6}
$$
左右均无先验上的场重权。事实上取 (1) 的原律为无场，测试为
$$
       A=\frac{\exp(\sum_i h_i x_i)}{Z_s(h)/Z_s(0)} ,
$$
分母是这份可见块的条件增压的指数。它关于各 $s_i^2$ 不减。对数配分导数中的场项非负，边项对应的有场方向二点不小于无场，由场边的 Griffiths 或 Ginibre 即得。故在 $\partial_{x_i} A$ 中，分母微分给 $-2 A x_i\partial_{s_i^2}\log[Z_s(h)/Z_s(0)]$。给定各块半径及块外资料后，按可见块的有场均值积分，$x_i$ 的均值非负。于是此项和 (1) 里的 $-d_i$ 项都可以去掉。这就得到 (6)。

在齐次偶周期上取 $J$ 为逆温 $\theta$ 的最近邻键，$B$ 为逆温 $\theta-\delta$，$0<\delta<\theta$，$h$ 为常数。以 $\bar\chi=\sum_i\bar K_{ij}$ 记零场原记录上重抽图的单轴行和。因为 $m_i^s(h)\le1$，(6) 给所有 $N$ 的下界
$$
             \bar\chi\ \ge\ \frac{\mu m_j^s(h)}{h+6\delta}.
$$
若可见和隐空间维数都不超过二，用 (4) 直接有
$$
            \bar\chi\ \ge\ \frac{\chi}{1+6\delta\chi},
               \qquad \chi=\sum_i K_{ij}.
$$
这里原图的单轴行和也按 $1/N$ 归一。全格零场下界及更大分量的直接估计见[两种截断](shell.md)。上述比较改变的是同一份真实记录上的条件图，还没有比较不同温度的记录分布。
