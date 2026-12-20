# 移动第二根腿与二荷系数的饱和

取[二荷局部秩一](rank-two.md)的三维 XY 自由态及假设
$$
            \kappa>0,\qquad k_\alpha=0,\qquad k_\delta=1 .
$$
沿用[单臂的精确剩余系数](exact-cost.md)的 $\mathbb P_i,p,\Lambda_j(p)$。在任意两个固定点 $i,j$，有
$$
          \boxed{\qquad \mathbb E_i[p_j\Lambda_j(p)]
                                =\tfrac\kappa2 b_{i+j} .\qquad}             \tag{1}
$$
作为推论，
$$
      \lim_{R\to\infty}\frac1{X_R}\sum_{x\in Q_R}
                  G(x)\left(\frac2\kappa-b_{0+x}\right)=0.                 \tag{2}
$$
每一项非负。即在按一荷二点取样的位移上，$b_{0+x}$ 在均值中饱和[逐腿交换上界](rank-two.md#一枚固定距离的读数)。当 $i=j$ 时 (1) 正是精确剩余系数。

## 一枚随动的负腿

对固定的 $i,j$，设 $r_n\in(0,1]^{\mathbb Z^3}$ 逐点趋一，$x_n$ 远离两点。则
$$
  a_{i+j-x_n}(r_n)
   = b_{i+j}\,a_{2i-x_n}(r_n)+o(G(x_n)).
                                                                         \tag{3}
$$
这里 $a_P(r)$ 按[远腿定义](exact-cost.md)先取远端再耗尽削弱。为证，按该定义同时逼近两项，只需考虑有限处改动 $r_n$ 和两枚随动的负腿 $x_n,y_n$，其中 $|y_n|$ 可远大于 $|x_n|$。目标是
$$
 c^{r_n}(i+j-x_n-y_n)
    = b_{i+j}\, c^{r_n}(2i-x_n-y_n)
                   +o(G(x_n)G(y_n)).
$$
在带源 $2i-x_n-y_n$ 的归一流上，沿固定路径作降阶乘换源即可表示左边与右边荷矩的比。路径从 $i$ 至 $j$，所用的缩放因子按当时边强取。由[固定荷数时的重数矩](../../switch/visit/mark.md#余荷固定时的边占用矩)，该比一致有界，因而只需考虑 $c^{r_n}(2i-x_n-y_n)\gtrsim G(x_n)G(y_n)$ 的列。未改图同一荷矩也有该下界，故未改图的归一流局部趋于 $\mathcal Q_i^{(2)}$。改图比值的正下界使改图归一流的任一局部聚点都受常数倍 $\mathcal Q_i^{(2)}$ 支配。确实，对固定重数模式删去对应全部边，剩余荷矩由 Ginibre 夹住，固定真空配分比趋于未改图的相应值。这就是[精确模式论证](tail-cost.md#远去的改动与固定窗的独立性)，这里用两荷的归一分母及两荷尾平凡。$r_n$ 在固定窗内趋一，故任一极限保有相同条件核，密度必为常数。于是降阶乘期望也趋于 $b_{i+j}$，证得 (3)。

## 在两个起点分别切开

对固定 $x\ne i,j$，按[插入第二根远腿](exact-cost.md#用一次切开插入第二根远腿)的相同方法，有
$$
 \mathbb E_i[T_x p_j\Lambda_j(p)]
   +\mathbb E_j[T_x p_i\Lambda_i(p)]
       =\mathbb E_x[p_i p_j p_x a_{i+j-x}(p)] .                           \tag{4}
$$
确实先在整条后段上条件化。在剩余图中，荷表 $i+j-x-b$ 的两条开迹分别按哪一根正腿接 $x$ 分成两项。各自在 $x$ 拼入后段，正给出左边的两次时间积分。两项有相同的三枚端点半径因子。传递无穷后段及远端的细节同所引 (4)–(5)。

把 (4) 在 $x\in Q_R$ 求和，略去固定点，除以 $X_R$。由[耗时平均 (7)](exact-cost.md#两个期望的夹逼)及 $A(x)/G(x)\to\kappa$，左边极限为
$$
     \tfrac\kappa2
        \left(\mathbb E_i[p_j\Lambda_j(p)]
                    +\mathbb E_j[p_i\Lambda_i(p)]\right) .
$$
固定平移造成的盒边层代价趋零，因为 $G(z)\le C X_R/R^3$ 在该层成立。两项期望由点反射相同。

对于右侧，$\mathbb P_x$ 下的 $p$ 当 $x$ 远去时在每个固定窗内依概率趋一。按子列用 (3)，归一化后的量又都被常数控制，故可将 $a_{i+j-x}(p)$ 换为 $b_{i+j}a_{2i-x}(p)$，总误差为 $o(X_R)$。同理把 $p_j$ 换为 $p_i$。于是右侧可用 (4) 的 $i=j$ 情形计算，除以 $X_R$ 后极限为
$$
                  \kappa b_{i+j}\mathbb E_i[p_i\Lambda_i(p)]
                       =\tfrac{\kappa^2}2 b_{i+j}.
$$
相等即得 (1)。最后用[远点平均 (2)](exact-cost.md#结论)中 $1-\Lambda_x(p)$ 的小量，且 $\mathbb E_0(1-p_x)\le A(x)$，得到 (2)。
