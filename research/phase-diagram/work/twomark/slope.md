# 把负号留在全体近邻一起增温的磁化率分子中

研究推导，待复核。固定任意整数 $N\ge3$。在偶周期三维最近邻图上先给每条无向边一个变量 $J_b$，写
$$
 Z(J)=\mathbb E_0\exp\sum_b J_b s_i\cdot s_j,\quad
 \chi(J)=|V|^{-1}\sum_{x,y}\langle s_x\cdot s_y\rangle_J,\qquad
 \mathcal E=\sum_b J_b\partial_{J_b}.
$$
$J_b=\beta$ 时 $\mathcal E$ 就是齐次的 $\beta\partial_\beta$，$\chi$ 就是入口的周期磁化率。对任意预定实数 $a$ 考虑
$$
    F=Z^2\chi,\qquad W_a=Z^2(a+\mathcal E)\chi .
$$

## 结论

存在偶周期图上一列不重复的边集 $B$，记 $J_B=\prod_{b\in B}J_b$，使得 $|B|\to\infty$，
$$
     [J_B]F>0,\qquad
       \limsup\frac{[J_B]W_a}{|B|[J_B]F}<0.                         \tag{1}
$$
这里周期也可随边集增长。即使预先把**所有**热导数的真键位置和磁化率的两个端点都加起来，再作任意固定对数斜率补偿，仍有负的逐边次数系数，损失可达边数的一次量级。这也适用于单独一对预定远处磁点，或将 $a=1$ 用于[物理列温导 (1)](../dilation/column.md#删除一枚与体温导数)所测的同一个导数。不同展开的逐项符号没有据此互推。

## 将一个指定的真键拉长

取[两个负号反例](negative.md)的图 $H$ 与边 $e,f$。可取两标记互不接触。删去 $f$，保留它原来的两个端点 $x,y$，另将 $e$ 换成长为 $m$ 的格路。所有其余边也按该文末段细分成互不相交的格路，长度都先固定。$e$ 取最高的一层来接通，两个端口的竖线同时增高即可使 $m$ 任意大。所用全部实际格边构成 $B$。$B$ 中仅 $x,y$ 为奇度，给定外端距离的下界可预先将原顶点放得充分远。取周期充分大使其不受绕回影响。

在独立的两份先验上记 $S_b,A_b$ 如前，允许 $f=xy$ 不在最近邻图内。有
$$
 \begin{aligned}
  2Z^2\langle s_x\cdot s_y\rangle_J
      &=\mathbb E_0 S_f\exp\sum_b J_b S_b,\\
  2Z^2\mathcal E\langle s_x\cdot s_y\rangle_J
      &=\mathbb E_0 A_f\left(\sum_b J_b A_b\right)
                                                \exp\sum_b J_b S_b.
 \end{aligned}
$$
求 $J_B$ 系数时，每点两份同时反号迫使磁端点为且仅为 $\{x,y\}$。故 $\chi$ 的求和让分子和分母同乘一个常数。令 $H_B=B\cup\{f\}$，$W_0$ 表示无负号时的系数。得到
$$
              \frac{[J_B]W_a}{[J_B]F}
        =a+\sum_{b\in B}\frac{I_N(H_B;b,f)}{W_0(H_B)}
        =a+m\frac{I_N(H;e,f)}{W_0(H)}+O_H(1).
$$
最后一步因同一条格路上的任意一枚标记都在二价点积分后给出相同读数，这些积分的常数全部相消。其余已固定的格路总长有界。由 $W_0(H)>0$ 和 $I_N(H;e,f)<0$ 得 (1)。

这里没有将 $J_b$ 全部置为同一数再取该数的幂系数。那样会混入同次的其它图，甚至同一底图上的其它边重数。也未推得实际磁化率随逆温有任何下降。
