# 从任意少量面窗中分出高频峰并换成独立高斯

**条件定理，研究推导待复核。** 取[高频分部积分](steinline.md)的全格自由 XY、标准柱曲率条件和参数
$0<\rho\le\kappa/1000$。取单层或相邻双层信号 $Z$，各层权固定有界。令
$$
        T=A Z,\qquad A A^\top\le I_d,\qquad
                       d\le L^{\rho/8},
$$
各行实系数 $a_i$ 支在同一直径 $O(L)$ 的面片上。固定 $\theta=1/50$。可取频率域中的对称可测集 $E$ 使
$$
 \begin{gathered}
    E\subset\{|p|\ge L^{-\rho}/2\},\qquad
      \sup_{p\notin E,\ |p|\ge L^{-\rho}}\sum_i
                          |\widehat a_i(p)|^2\le L^{2-\theta},\\
     T=S+B,\qquad S=A_o Z,\quad B=A_e Z,\qquad
          \widehat A_o=\mathbf1_{E^c}\widehat A,\quad
                    \widehat A_e=\mathbf1_E\widehat A .
 \end{gathered}                                                      \tag{1}
$$
对 $G$ 取独立于原格、与 $B$ 同协方差的中心高斯向量。任意 $D>0$，有
$$
   \boxed{\quad
      |E F(S,B)-E F(S,G)|
           \le C_D L^{-\kappa/3}
                       \big(E F(S,B)+L^{-D}\big)
         \quad}                                                       \tag{2}
$$
其中 $F$ 可为任意 $[0,1]$ 值函数与固定正方差各向同性高斯的卷积。对所有函数值及前三阶坐标偏导数绝对值一致有界的实 $F$，有相应的绝对误差 $C L^{-\kappa/3}$。第一类例如
$$
          F(s,b)=E_N f(s+b+N),\qquad F(s,b)=\operatorname{Var}_N f(s+b+N)
$$
前者取 $0\le f\le1$，后者取 $|f|\le1$，$N$ 是独立标准高斯。方差时用两份噪声，先固定它们的差后平均，余下均值仍是方差 $1/2$ 的高斯，故只多固定因子。实际应用需要在均值为 $O(1/L)$ 时仍然保留相对误差。

## 选择频率集

把面片平移至原点附近，Fourier 变换用归一 Haar 测度。每行
$\|\widehat a_i\|_\infty\le C L$、$\|\nabla\widehat a_i\|_\infty\le C L^2$。将频率环面分成边长 $\asymp L^{-1-2\theta}$ 的方格，分割与反号对称。若格内存在一点同时满足
$$
         |p|\ge L^{-\rho},\qquad \sum_i|\widehat a_i(p)|^2
                                             \ge L^{2-\theta},
$$
便选入 $E$。由导数界及 $d\le L^{\rho/8}$，整格上仍有
$\sum_i|\widehat a_i(p)|^2\ge L^{2-\theta}/4$。由 Parseval，总共至多 $C d L^{5\theta}$ 个格子，$E$ 在每个轴上的投影长度至多 $C d L^{-1+3\theta}$。按中心点模较大的坐标 $r=1,2$ 分成对称的 $E_r$，可忽略零测交线。于是 $E_r$ 上 $|p_r|\ge c L^{-\rho}$。

对每个 $r$ 和每个 $i$，引入
$$
         \widehat c_{ir}(p)=
             \mathbf1_{E_r}(p)\widehat a_i(p)/\widehat K(p_r)
$$
其中 $K$ 为[高阶消矩核](steinline.md#沿一条切向坐标的高频高斯分部积分)，在所用频率处乘子至少 $1/2$。故 $\|c_{ir}\|_2\le2$。以 $r$ 为行坐标 $x$，先对 $p_r$ 的积分用 Cauchy，再对另一轴用 Parseval，得
$$
       \sup_x\|c_{ir}(x,\cdot)\|_2
                            \le C \sqrt d\,L^{(-1+3\theta)/2}
                            \le L^{-1/4}.
$$
所以 $B_i$ 是两个[分部积分 (1)](steinline.md)所用的高频读数之和。由[面谱权](frequency.md#面内权重)及频率支撑不交，
$$
           \operatorname{Cov}(S,B)=0,\qquad
             \Sigma=\operatorname{Cov}B\preceq C L^{\rho\alpha} I .
                                                                     \tag{3}
$$

## 使系数有有限支撑

给定任何固定 $P>0$，在 $c_{ir}$ 中只留各坐标不超过 $L^{C_P}$ 的项，再卷积 $K$，得到的 $B_i$ 近似在 $L^2$ 中误差至多 $C_P L^{-P}$。行范数约束不变。$S$ 同时取原 $T$ 减去近似的 $B$。

确实，$\widehat c_{ir}$ 上确界、每条坐标线上的总变差均至多 $L^{C_2}$，取对格数、内部导数和跳跃的多项式界即可。对单个坐标先作 Fourier 展开，系数在下标 $k\ne0$ 时至多为 $L^{C_2}/|k|$。因此方形截断的平方和损失至多 $C L^{2C_2-C_P}$。截断的乘子上确界至多 $C L^{C_2}\log^2(2L^{C_P})$，由两个一维 Dirichlet 核的绝对积分界得到。二点权 $W(p)\le C |p|^{-\alpha}$，先在 $|p|\le L^{-C_3}$ 用上确界和可积性，选 $C_3$ 足够大，再在补集用平方和界并增大 $C_P$。乘子 $\widehat K$ 至多一，故得到断言。原 $T_i$ 的二阶范数至多 $C\sqrt L$，相应协方差误差亦可为任意小负幂次。对函数及一阶导数期望中的误差，用固定阶导数界、Cauchy 及 $d$ 的多项式界即可。由此下文可直接对 $S,B$ 使用分部积分，必要的截断误差均吸收到 $O_D(L^{-D-2})$。

## 高斯插值

置 $T_t=(S,\cos(t) B+\sin(t)G)$，$0\le t\le\pi/2$，
$m(t)=E F(T_t)$，用下标 $i,j$ 表第二组变量的偏导。则
$$
        m'(t)=\sum_{i=1}^d E[(\cos(t)G_i-\sin(t)B_i) F_i(T_t)] .
$$
第一项按高斯分部积分等于 $\cos(t)\sin(t)\sum_{ij}\Sigma_{ij}E F_{ij}(T_t)$。第二项先固定 $G$，对每个 $B_i$ 的两部分分别用[分部积分 (1)](steinline.md#沿一条切向坐标的高频高斯分部积分)，再相加。由于 $2d\le L^{\rho/4}$，参数适用。由 (3)，与第一组变量的交叉项恰好为零，第二组给
$-\sin(t)\cos(t)\sum_{ij}\Sigma_{ij}E F_{ij}(T_t)$。所以
$$
              |m'(t)|\le C_D d L^{-\kappa/2}
                                         (m(t)+L^{-D})
$$
在非负平滑测试下成立，绝对误差版本则去掉括号。积分即得 (2)。第一类测试也可随确定参数变化，界只依赖固定高斯强度和范数界。
