# 多尺度上寻找同一张横向表的短连接

研究推导，待复核。取[横向磁窗交矩](tower.md)的三维有序点 $\beta$ 与选向纯态 $\nu$。取横向的 $k$ 维子空间 $P$，$k=1$ 或 $2$，含单位横轴 $Y$，令 $r_i=|\Pi_P s_i|$。记 $C_{B,\gamma}^r(x,y)$ 为有限盒 $B$ 中，固定半径后边强 $\gamma r_i r_j$ 的自由 Ising 或圆周模型的单位方向点积均值。全格自由极限用下标 $\infty$。定义
$$
                 d_\gamma(x,y)=-\log C_{\infty,\gamma}^r(x,y).
$$
几乎处处各半径为正，故 $\gamma>0$ 时此量有限且非负，满足三角不等式，见[轴向距离](../resample/mass.md#平移不变态中的轴向距离)。

## 齐向边界和自由截断的代价

在 $Q_l$ 外把方向固定为同一轴，以 $\partial$ 表示此齐向边界。外半径可取一。记 $m^\partial_{B}(x)$ 为盒 $B$ 在临界冻结耦合 $\gamma=\beta$ 时的单位方向磁化。则
$$
 \boxed{\quad
    \nu\, m^\partial_{Q_l}(0)\le C l^{-1/6},\qquad
    \nu\big[C_{\infty,\beta}^r(x,y)-C_{Q_l,\beta}^r(x,y)\big]
                  \le C l^{-1/6}\qquad(x,y\in Q_{\lfloor l/2\rfloor}).
        \quad}                                                        \tag{1}
$$

取 $h>0$，加方向场 $h r_i$，令 $Z_B^\partial(h),Z_B^0(h)$ 表示齐向与自由配分。对边长 $l$ 的任一立方盒 $B$，
$$
       |B|^{-1}\nu\log\frac{Z_B^\partial(h)}{Z_B^\partial(0)}
                              \le P_{k,0}(h)+C/l ,
$$
其中 $P_{k,0}$ 是[冻结压强](../thermal/frozen.md#哪些记录可以冻结)。确实去掉齐向边界及将大自由盒切成平移小盒后，在两份对数配分中每点都只损失 $O(1/l)$，再用平稳性。左边由凸性至少为 $h|B|^{-1}\sum_{i\in B}\nu[r_i m^\partial_B(i)]$。由该文 (1) 取 $h=l^{-5/6}$，得到加权磁化的盒平均至多 $C l^{-1/6}$。在每个 $i$ 用外半径一的 $i+Q_l$ 代替 $B$ 只会减小磁化。可给定大盒内其余角后用[任意相位的齐向比较 (3)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)和 Ginibre；Ising 用 FKG。再用平移不变性和单点密度补偿，因 $m^\partial$ 随本点 $r_i$ 不减，可在均值中去掉 $r_i$，得首式。

对第二式，在更大自由盒给定外角或外符号，用相同比较知点积至多为小盒齐向边界值。对 Ising，齐向边界下截断二点由 GHS 至多为自由二点。对圆周，齐向边界等价于单向非负场。此时纵向截断二点至多为横向二点，见[实场比较 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。横向二点本身不超过自由值，因为给定横向绝对值后是无场符号二点乘两端绝对值，随此表逐点不减。振幅表满足格条件，新增纵场的符号配分比随横向绝对值不增。故两种模型都有
$$
   0\le C_{\infty,\beta}^r(x,y)-C_{Q_l,\beta}^r(x,y)
                             \le m^\partial_{Q_l}(x)m^\partial_{Q_l}(y).
$$
首个不等式为自由扩盒单调性。用一个内点的磁化上界即得 (1)。

## 沿任意确定位置链的联合估计

固定正整数 $d$。取 $R$ 充分大及
$$
                 0\le\beta-\gamma\le R^{-40}.
$$
取任意 $n$ 个互不相同的二次幂 $\sqrt R\le l_j\le R$，任取确定的 $x_j,y_j\in Q_{5R}$，$|x_j-y_j|_\infty\le l_j$。记 $E_j$ 为如下事件，
$$
 \exists\, x'\in x_j+Q_{2^{-d}l_j},\quad
          y'\in y_j+Q_{2^{-d}l_j}
                     \quad\text{使得}\quad d_\gamma(x',y')\le 3\log R .
$$
有 $c,C>0$ 使
$$
              \boxed{\qquad
               \nu\left(\bigcap_{j=1}^n E_j^c\right)
                            \le C e^{-cn}+ C R^{-1}.
               \qquad}                                               \tag{2}
$$
第二项也可吸收进第一项，只须缩小 $c$，因为 $n\le1+\log_2R$。

证明取 $S=\lceil R^{12}\rceil$。由有限图实能量有界，$|\partial_\gamma C_{Q_S,\gamma}^r(x,y)|\le C S^3$。由 (1) 因而对全部所需位置有
$$
          \nu[C_{\infty,\beta}^r(x,y)-C_{Q_S,\gamma}^r(x,y)]
                                                 \le C R^{-2}.       \tag{3}
$$
令 $\mathcal F$ 是 $P$ 外的全部坐标。给定 $\mathcal F$，
$$
                \nu(Y_iY_j\mid\mathcal F)
                    = k^{-1}r_i r_j C_{\infty,\beta}^r(i,j)
$$
由[横轴符号唯一](../../../ising-to-o-n/work/continuity/resample.md#每根横轴的符号唯一)及[横向平面的条件律](radius.md#有序侧及临界点)。取[交矩 (2)](tower.md#结论)的归一磁窗 $X_j,X'_j$。把 $\nu(X_jX'_j\mid\mathcal F)$ 写成此式求和，再将 $C_{\infty,\beta}^r$ 换为 $C_{Q_S,\gamma}^r$。每项损失非负，由 (3) 每窗的损失均值至多 $C l_j R^{-2}\le C/R$，这里两窗各有 $O(l_j^3)$ 个点并乘 $l_j^{-5}$。所以总损失超过 $c_1 n/2$ 的概率至多 $C/R$。另一方面在 $E_j^c$ 上，由自由扩盒单调性替换后的该窗值至多 $C l_j R^{-3}\le C/R^2$。由所引交矩的下尾即得 (2)。这里给定的是原温度的记录，把给定后的二点换成稍弱耦合只在一个量级固定为 $R^{12}$ 的有限盒中操作。
