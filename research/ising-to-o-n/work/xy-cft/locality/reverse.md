# 有界总角次数的反向加噪比较

**研究推导，待复核。** 取三维最近邻零场自由 XY，任意固定 $\beta>0$。$X,Y$ 是两张相邻整层，$Z$ 为独立的标准高斯实向量，每点两个坐标独立。对有限组位置上的复角多项式
$$
             F(X)=\sum_{\sum_i |n_i|\le d}
                   c_n \prod_i e^{i n_i\theta_i}
$$
记 $F^\natural$ 为直角坐标空间上的规范多项式。把各点的正幂换成 $z_i=X_i^1+iX_i^2$ 的幂，负幂换成 $\bar z_i$ 的幂，同一点上没有两者的混合积。令 $\nabla$ 作用于这个延拓上的全部实坐标。

## 结论

设 $D(F)=E|F(X)-F(Y)|^2$，$d\ge1$。则有只依赖 $\beta$ 的常数 $C$，
$$
 \boxed{\begin{split}
        E|\nabla F^\natural(X)|^2&\le C d^2 D(F),\\
  E\operatorname{Var}(F(X)\mid X+\sigma Z)
       &\le E|F^\natural(X+\sigma Z)-F(X)|^2\\
       &\le \sum_{k=1}^d\frac{(C\sigma^2)^k}{k!}
                  \left(\frac{d!}{(d-k)!}\right)^2 D(F).
 \end{split}}                                                        \tag{1}
$$
对复变量的方差取模平方。无须柱曲率、尺度律或任何磁矩渐近。这与[辅助半层的加噪上界](../virial/noise.md#半层条件独立)在 $\sigma^2=1/\beta$ 给同一能量的双侧比较。右端不依赖系数、矩阵秩或截面点数。也可取有限维或可分 Hilbert 空间值的读数，按正交分量相加。

总费用不超过 $(1+C\sigma^2 d)^d-1$，因为 $d!/(d-k)!\le d^k$。例如 $D(F_L)\le C/L$，固定 $\sigma$，允许
$d\le c\,\log L/\log\log L$，任意 $0<c<1$，则误差平方至多 $L^{-1+c+o(1)}$。若 $d$ 固定，可使 $\sigma$ 增长至 $o(L^{1/(2d)})$。此处对微观原角加噪，未得到仅给宏观磁窗时的恢复。

## 条件积律中的角频率

在乘积概率 $\nu=\bigotimes_i \nu_i$ 下，设每个 $\nu_i$ 相对 Haar 概率 $m$ 的密度介于 $c_0,C_0$ 两个统一正常数之间。令 $Q_{i,j}$ 表在第 $i$ 点按 $\nu_i$ 向不超过 $j$ 次的三角多项式作正交投影，$Q_{i,-1}=0$。有
$$
          \int|\nabla F^\natural|^2 d\nu
                 \le (2C_0/c_0)d^2 \operatorname{Var}_\nu(F).          \tag{2}
$$
事实上固定其余点，按第 $i$ 点的 Haar 律计算，直角梯度平方积分恰是角导数平方积分的两倍。正负幂各次导数的交叉项在两坐标求和后为零，同号的不同频率由 Haar 正交。角导数平方积分等于
$$
            \sum_{j=1}^{d} (2j-1)
               \inf_{\deg V<j}\int|F-V|^2\,dm .
$$
对梯度积分和各个逼近误差分别换到 $\nu_i$，得到
$$
  \int|\nabla_i F^\natural|^2d\nu
     \le (2C_0/c_0)\sum_{j=1}^d
                    j^2 \|(Q_{i,j}-Q_{i,j-1})F\|_{L^2(\nu)}^2 .
$$
在乘积正交分解的每一项中，频率级数表 $(j_i)$ 满足 $\sum_i j_i\le d$。这是因为原来每个张量单项式在第 $i$ 点都属于不超过 $|n_i|$ 的子空间。对 $i$ 求和用 $\sum_i j_i^2\le d^2$，常数项权重为零，得 (2)。

## 棋盘分解与噪声

固定 $X$ 中 $F$ 所用的偶点以外的全部自旋，包括其余层。偶点条件独立，单点条件场模不超过 $6\beta$，故可用 (2)，取 $c_0=e^{-12\beta}$、$C_0=e^{12\beta}$。由条件方差极小性，平均条件方差不超过 $D(F)$，因为 $F(Y)$ 已给定。对奇点同理，得到 (1) 第一式。用 $E F$ 替代 $F(Y)$，另得
$$
        E|\nabla F^\natural(X)|^2\le C d^2\operatorname{Var}(F).
$$
每个规范偏导仍是总角次数至多 $d-1$ 的规范多项式。故以第一式起步，再用方差不超过二阶矩，得到
$$
      E\|\nabla^k F^\natural(X)\|_{\rm HS}^2
             \le C^k\left(\frac{d!}{(d-k)!}\right)^2D(F).
$$
由于 $F^\natural$ 关于每个平面坐标对都是调和多项式，高斯卷积保持 $F^\natural$ 及其全部偏导。条件于 $X$ 按高斯 Hermite 正交展开，$k$ 次部分的平方积分恰为
$\sigma^{2k}\|\nabla^k F^\natural(X)\|_{\rm HS}^2/k!$。给定 $X$ 的常数项是 $F(X)$，故求和得到 (1)。所有估计实为局部条件估计，第一式所用的上下层可以任意固定。对一般半层振幅而无逐点 Gibbs 条件和次数限制，[反向障碍](obstruction.md)解释了困难。
