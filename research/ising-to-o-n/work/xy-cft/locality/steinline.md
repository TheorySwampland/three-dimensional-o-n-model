# 沿一条切向坐标的高频高斯分部积分

**条件引理，研究推导待复核。** 取[二次读数集中](stripmoment.md)的三维最近邻临界自由 XY、柱曲率条件、单层或双层信号 $Z$ 及 $\kappa>0$。以下指数可选为
$$
    0<\rho\le\kappa/1000,\qquad n=\lceil L^\rho\rceil,\qquad
          l=\lceil L^{2\rho}\rceil,\qquad R=\lceil L^{5\rho}\rceil .
$$
在切向坐标 $x$ 上取 $K=(I-K_l)^{*n}$，$K_l$ 是 $\{1,\ldots,l\}$ 的均匀律与反射的卷积。$K$ 的从零至 $2n-1$ 阶矩均为零，支撑半径至多 $nl$，乘子在 $[0,1]$。由 Parseval 和 Cauchy，$\|K\|_1\le C\sqrt{nl}\le L^{2\rho}$。它在 $|p_x|\ge c L^{-\rho}$ 时满足 $\widehat K(p_x)\ge 1-C n/(l|p_x|)^2\ge1/2$。

取实向量系数 $c,a_1,\ldots,a_d$，$d\le L^{\rho/4}$，各支撑点数至多 $L^{C_0}$，各自 $\ell^2$ 范数至多固定常数，并且
$$
                     b_x=\|c(x,\cdot)\|_2\le L^{-1/4}.
$$
置
$$
      B=\sum_{x,y,k}K(k)c(x,y)\cdot Z_{x+k,y},\qquad
           U_j=\sum_{t,y}a_j(t,y)\cdot Z_{t,y},\qquad T=U+v
$$
其中 $v\in\mathbb R^d$ 任取。只要求 $B$ 的系数在行之间分散，其余各读数可很集中。记 $\lambda_j=E[B U_j]$。对任意 $D>0$，
$$
    \boxed{\quad
        \left|E[B f(T)]-\sum_{j=1}^d\lambda_j E[\partial_j f(T)]\right|
                \le C_D L^{-\kappa/2}\big(E F(T)+L^{-D}\big).
         \quad}                                                     \tag{1}
$$
以下两类测试适用。

* $F\equiv1$，$f$ 及其一、二阶坐标偏导数绝对值至多一。
* $F$ 是 $[0,1]$ 值可测函数与固定正方差各向同性高斯的卷积，$f=\partial_i F$。此处允许 $E F(T)$ 随 $L$ 按幂次趋零。

任意独立附加读数可先给定，$v$ 及测试可依赖它。证明只对高频行利用真实转移留出的空隙，因而不要求对任意整环外条件有尖锐的内点导数界。

## 两端都有留白的分部积分

记 $D_x=\sum_{y,k}K(k)c(x,y)\cdot Z_{x+k,y}$，$Y_x$ 为 $U$ 中只用 $|t-x|\le R$ 的部分。则对任意固定 $D'>0$，
$$
               |E[D_x f(T-Y_x)]|\le C_{D'} L^{-D'} .                \tag{2}
$$
同式适用于任一 $(U-Y_x)_j$ 代替 $f$。以 $x$ 为时间。先把余下测试取成 $x-R$ 以前与 $x+R$ 以后两端的乘积，各自模至多一。由[整层 Markov 性](../../ising-ii/plane.md)，以 $P$ 为正的整层转移，$M_x$ 为单时刻乘以 $\sum_y c(x,y)\cdot Z_{0,y}$ 的算子，所求期望绝对值至多
$$
             \left\|\sum_k K(k) P^{R+k} M_x P^{R-k}\right\|.
$$
算子值函数 $P^{R+z}M_x P^{R-z}$ 在 $|z|<R$ 解析，范数至多 $\|M_x\|\le C L^{C_0/2}$，零转移谱取零。由 Cauchy 和 $K$ 的消矩，所显示的范数至多
$$
           C L^{C_0/2}\|K\|_1 (2nl/R)^{2n}\le e^{-c L^\rho\log L}.
$$
为处理 $f(T-Y_x)$，把左端 $d$ 个读数按步长 $L^{-C_1}$ 的网格舍入。各坐标绝对值至多 $C L^{C_0/2}$，这里固定移位 $v$ 放在右侧。故误差至多 $C d L^{-C_1}$，$C_1$ 可按 $D',C_0$ 增大。舍入后只要至多 $\exp(C d\log L)$ 项以上乘积，按左端格号乘相应的右端函数求和即可。因 $d\le L^{\rho/4}$，总费用被消矩余量吸收，证明 (2)。单个线性读数只需两个乘积。

## 给小概率读数保留相对误差

对上述两类测试，任意 $D'>0$，$|z|\le L^{-\rho}$ 时有
$$
       |f(t+z)|+\max_j|\partial_j f(t+z)|
                       +\max_{i,j}|\partial_{ij} f(t+z)|
                         \le C_{D'} L^\rho (F(t)+L^{-D'}).          \tag{3}
$$
只需证明第二类。各项可在以 $t$ 为中心的高斯下积分原 $[0,1]$ 值函数，乘以平移密度比及至多三阶的 Hermite 因子。后两项只涉及 $z$ 方向和至多三根坐标的高斯投影。把这些投影限在 $C_{D'}\sqrt{\log L}$ 内，密度比有界、多项式至多为对数幂。余下部分按 Cauchy 和高斯尾估计即可。

写
$$
     u_x^2=\sum_{j,|t-x|\le R,y}|a_j(t,y)|^2,
        \qquad \sum_x u_x^2\le C d R,\qquad
                 \sum_x b_x^2\le C .
$$
由[同色 Wick](../../os/cluster.md#分量不等式)及线内二点行和有界，对任意固定 $p\ge2$，
$$
        \|D_x\|_p\le C_p L^{2\rho} b_x,\qquad
                    \||Y_x|\|_p\le C_p\sqrt R\, u_x .
$$
第二项先沿时间求和取 Cauchy，再按读数作平方和。因此可在下文各个求和中使用
$$
             |D_x|\le L^{3\rho} b_x,\qquad |Y_x|\le L^{4\rho}u_x  \tag{4}
$$
而只损失任意小的 $O_{D'}(L^{-D'})$。确实所涉非零行数、各自绝对值及求和项数至多为固定多项式，取足够高的固定 $p$ 和并界即可。

## 线性项和二次读数

先略去 $u_x>L^{-1/32}$ 的行，其数至多 $C d R L^{1/16}$。由 (3)、(4)、$\sup b_x\le L^{-1/4}$、$u_x\le C\sqrt d$，这些行在
$\sum D_x f(T)$ 及 $\sum D_x Y_x\cdot\nabla f(T)$ 中的总贡献均至多
$$
              C_{D'} L^{-1/8}(F(T)+L^{-D'}).
$$
对余下的行，$|Y_x|\le L^{-\rho}$。把 $f(T-Y_x)$ 在 $T$ 处作一阶展开，再用 (2) 去掉常数项的期望。由 (3)、(4)，Taylor 误差总和至多
$$
     C_{D'} L^{12\rho} d (F(T)+L^{-D'})\sum_x b_x u_x^2
                    \le C_{D'} L^{-1/8} (F(T)+L^{-D'}).
$$
因此只需在 $\sum_j E[Q_j\partial_j f(T)]$ 中将
$$
                      Q_j=\sum_x D_x (Y_x)_j
$$
替为 $\lambda_j$。由线性读数的 (2)，$|E Q_j-\lambda_j|$ 比任意负幂小。对每个固定 $k$ 和 $t-x$，把 $Q_j$ 中相应的行对取出后，正是[二次读数高矩 (1)](stripmoment.md#分散行系数的二次读数高矩集中)，所需行距为 $t-x-k$。故任意固定 $p$ 有
$$
          \|Q_j-E Q_j\|_p\le C_p\|K\|_1 R L^{-\kappa}
                                 \le C_p L^{8\rho-\kappa}.
$$
取充分高的固定阶，在任意小幂次概率的例外集以外，对全部 $j$ 有 $|Q_j-\lambda_j|\le L^{-\frac34\kappa}$。在该集外用 (3)，集内用多项式界，取 $D'$ 足够大，求和得到 (1)。
