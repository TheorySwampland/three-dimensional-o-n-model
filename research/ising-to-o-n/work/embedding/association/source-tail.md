# 一荷有向流与单轴加权振幅的尾平凡性

取三维最近邻零场铁磁 XY 自由盒极限，$\beta_\chi\le\beta\le\beta_m$。采用[双真空与首次访问](alpha-prefix.md)的记号。$\mathcal Q_P$ 是总荷一的整数荷表 $P$ 的有向流测度，质量 $a_P>0$，$\mathcal R_U$ 是中性荷表 $U$ 的有向流测度，质量 $c(U)>0$。$\nu_i$ 是[对齐盒、弱场和普通远腿共有](../../xy-threshold/box.md)的单轴加权振幅平方概率。

## 结论

对于任一有向重数尾事件 $E$，存在与 $P$ 无关的 $\varepsilon(E)\in\{0,1\}$，使
$$
              \boxed{\qquad
                 \mathcal Q_P(E)=\varepsilon(E)a_P
                       \quad\text{对所有总荷一的 } P .
              \qquad}                                                \tag{1}
$$
这里尾事件是对任意有限边改动不变的可测事件，不要求平移不变。结论也适用于单源加上逐点独立配对的整图尾事件。

在任一 $\nu_i$ 下，整格 $t_x=X_x^2$ 的尾代数平凡。因而以下事件的概率对全部根同时为零或同时为一。
* 第一色冻结铁磁 Ising，边强 $\beta\sqrt{t_xt_y}$，最大态有正磁化。
* 这一冻结图的自由随机簇在正概率下存在无穷簇。
* [无根测度](unrooted.md)给定 $t$ 后具有有限总质量。

以下证明不假设所读事件能由单轴振幅的单调测试逼近。

## 远处带源时的固定窗口

置 $p_z=\mathcal Q_z(E)$，单点源 $z$ 有 $a_z=1$。任取固定中性荷表 $U$，则
$$
           \mathcal Q_{z+U}(E)=p_z c(U)+o(1)
                        \quad (|z|\to\infty).                        \tag{2}
$$
误差可对全部重数尾事件一致。先记无权等式
$$
                      a_{z\pm U}=c(U)+O_U(G(z)).
$$
确实在 $\mu(Z_{\pm U} Z_{z-b})$ 对中性两团用[因子化 (6)](../../xy-threshold/separation.md#固定局部更改下的短程项)，余项至多 $C_U G(z)G(b)$，再用固定平移比。

证明 (2) 时，选有限连通边集 $L$，容纳 $U$ 的支撑，取箭头重数 $k$ 支在其中，$\partial k=U$。反向重数记为 $\bar k$。在 $\mathcal Q_z$ 下给定 $L$ 外的重数，$L$ 内的散度为某个中性表 $q$。令 $c_L$ 为只留 $L$ 这些边的自由图 Fourier 矩。给定外部，两个缩放下降阶乘的均值为
$$
  \mathbb E[D_k\mid L^c]=\frac{c_L(q-U)}{c_L(q)},\qquad
  \mathbb E[D_{\bar k}\mid L^c]=\frac{c_L(q+U)}{c_L(q)} .
$$
由[两份独立圆周图的 Ginibre 比较](../../infrared/charged.md#证明)，两者乘积至少是 $c_L(U)^2$。这里 $q$ 的大小不需任何控制。事件 $E$ 在 $L$ 外可读，故 Cauchy 和[降阶乘等式 (2)](alpha-prefix.md#有向流的记号)给
$$
    \mathcal Q_{z+U}(E)\,\mathcal Q_{z-U}(E)
                           \ \ge\ p_z^2 c_L(U)^2 .
$$
令 $L$ 耗尽，得到右端 $p_z^2 c(U)^2$。对 $E^c$ 也成立。于是两项 $\mathcal Q_{z\pm U}(E)$ 的算术平均至少为 $p_z c(U)$，至多为 $p_z c(U)+O_U(G(z))$。两项半差的平方为算术平均的平方减去乘积，故至多 $O_U(G(z))$。这就给出 (2)。

## 多壳平均传递尾事件

固定 $i$，写 $P=U+i$，在
$$
                 \mathcal D^U_{i\infty}
                     =\mathcal Q_{U+i}\otimes \mathcal R_{-U}
$$
上对和方向逐点独立均匀配对。记整格开迹访问 $z$ 的指示为 $I_z$。以 $E$ 表示红流的同一尾事件。由[首次访问的整格换源 (7)](alpha-prefix.md#单端的整格换源)及 (2)，
$$
 \begin{aligned}
      \mathcal D^U_{i\infty}(1)&=d,\qquad d=a_Pc(U),\\
      \mathcal D^U_{i\infty}(I_z)&=c(P-z)a_{U+z}
                                        =(d+o(1))G(z),\\
      \mathcal D^U_{i\infty}(I_z\mathbf1_E)
               &=c(P-z)\mathcal Q_{U+z}(E)
                                        =(d\,p_z+o(1))G(z).
 \end{aligned}                                                       \tag{3}
$$
这里 $c(P-z)/G(z)\to a_P$ 是[单远腿极限](../../xy-threshold/separation.md#结论)。

取该文[好壳 (3)](../../xy-threshold/separation.md#二点的固定平移和好壳)，写 $A_r=Q_r\setminus Q_{\lfloor r/2\rfloor}$、$m_r=\sum_{z\in A_r}G(z)\asymp\sum_{Q_r}G$、$V_r=m_r^{-1}\sum_{z\in A_r}I_z$。在同一无穷列好壳中再抽取一列使
$$
                 \frac{\sum_{z\in A_r}G(z)p_z}{m_r}\to p_* .          \tag{4}
$$
它完全不依赖 $U,i$。有
$$
   \sup_r\mathcal D^U_{i\infty}(V_r^2)<\infty,\qquad
   \limsup_{r\to\infty}\limsup_{s\to\infty}
              \mathcal D^U_{i\infty}(V_rV_s)\le d .                  \tag{5}
$$
这是[多壳估计 (12)–(13)](../../xy-threshold/separation.md#多壳下界的系数)的整格形式。为明确系数，双访的右侧是两项的平方根之和再平方，第一项和第二项分别为
$$
          T(z,w)=\frac{c(P-z)c(U+z-w)a_{U+w}}{c(U)},
                       \qquad T(w,z).
$$
这由该文 (9) 乘 $c(U)^2/G(b)$ 后取极限。中性因子化给 $c(U+z-w)=c(U)G(z-w)+O_U(G(z)G(w))$，故同一壳用 $\sum_{w\in A_r}G(z-w)\le\sum_{Q_{2r}}G\lesssim m_r$ 得有界。不同壳先把 $w$ 的半径 $s$ 送远，用 $G(z-w)/G(w)\to1$，随后送远 $z$ 的半径 $r$，加权求和后第一项趋于 $d$。反序在固定 $r$ 时已被 $C_r\sum_{w\in A_s}G(w)^2/m_s\to0$ 控制，交叉项也由 Cauchy 趋零。全程只取真正整格轨道的访问点。

对任意 $\epsilon>0,k\ge1$，按 (3)–(5) 依次选 $k$ 个壳，使每壳的一阶矩、带 $E$ 的一阶矩分别与 $d,d p_*$ 相差至多 $\epsilon$，异壳乘积至多 $d+\epsilon$。令 $V$ 为这些 $V_r$ 的算术平均。则
$$
          \mathcal D^U_{i\infty}[(V-1)^2]\le 3\epsilon+C_{P,i}/k.
$$
用 Cauchy 乘上 $\mathbf1_E$，再令 $k\to\infty,\epsilon\to0$，给出
$$
          c(U)\mathcal Q_P(E)
                  =\mathcal D^U_{i\infty}(\mathbf1_E)=d p_* .
$$
因此所有 $P$ 上的归一概率相同。取 $P=i$，对任意有限 $k$ 由降阶乘换源，
$$
            \mathcal Q_i(D_k\mathbf1_E)
                    =\mathcal Q_{i-\partial k}(E)
                    =p_*\,\mathcal Q_i(D_k).
$$
局部指数矩保证这些等式使 $E$ 与每个重数柱事件独立，故与自身独立，$p_*\in\{0,1\}$。这就证明 (1)。

## 从箭头到振幅

取单点源 $\mathcal Q_i$。给定有向重数，用独立均匀数在每边编号、每点配对，再备好各边副本及各点的独立均匀数。重数与这些附加数合在一起仍有平凡的尾。事实上给定扩大窗口以外的条件期望在重数测试和附加数测试的乘积上分解，两个因子分别由 (1) 及独立尾律趋于常数。乘积测试稠密，逆鞅收敛给出结论。有限改动重数及局部所用均匀数只会有限改动配对图，故也给出配对图的尾平凡性。

忘掉方向，把余下的无色配对图记为 $S$。它正是[对齐标号图](aligned.md#删窗之后的外端测试)的极限律。可以先在零场有限图取两端 $i,b$，实颜色图的根读数是 $X_iX_b$，方向图则用 $z_i\bar z_b$。在给定无色配对后，每个闭圈在两种表示中分别有两种颜色或两个方向，开链在两种表示中都只有一种选择。实颜色图的每个内点 $2d_x$ 枚半边含外腿，配对后给 $2^{-d_x}/d_x!$。方向图给 $1/d_x!$，每条边多一因子 $1/2$。由 $\sum_xd_x=1+\sum_e n_e$，其中和式按无向底边的总重数计，实颜色图的总权正好是方向图的一半，归一后两图相同。先穷竭再送远 $b$，固定内部模式的实图外端测试就是[对齐图 (2)](aligned.md#删窗之后的外端测试)的 $F_H$ 再乘 $X_b$，归一分母 $G(b-i)/2$。由[固定窗一荷系数](../../xy-threshold/box.md#一荷及固定窗)，该极限与普通对齐盒一致。

由[唯一无穷根线](aligned.md#恢复颜色与振幅)，在 $S$ 中自 $i$ 出发的轨道无穷，其余全部为有限圈。把无穷线标成第一色，给各有限圈独立公平颜色。给定每点的两色配对数 $a_x,b_x$，独立取
$$
                 t_x\sim{\rm Beta}(a_x+1/2,b_x+1/2).
$$
这正给出 $\nu_i$，见[条件颜色与振幅](involution.md#两个条件分布)。用各有限圈中按固定顺序最小的副本所附的均匀数选色，每点另用一个均匀数实现 Beta 抽样。

任何两份具有上述轨道性质且只差有限数据的输入，给出的 $t$ 也只差有限个坐标。确实有限改动只涉及有限多个有限圈及无穷根线的一段有限前缀，离开所有改动点后的无穷尾完全相同。未变的圈仍用同一枚均匀数。于是 $t$ 的任一尾事件在这个满测集上只读输入的尾。严格地说，固定任一有限窗口，给定外部独立重抽两次内部，两份几乎必然都在该满测集，事件指示相同，所以它在模零意义下可由窗外读取。沿增大窗口用逆鞅收敛即可。因此 $\nu_i$ 的尾代数平凡。

最后，最大磁化是否非零在有限个非退化振幅改动下不变，是[冻结规格的有限改动](involution.md#两端的有序事件)。自由随机簇律在有限个边强度的严格正有限改动前后互相绝对连续，直接在有限图上作有界密度的重加权再取极限即可。条件总质量的有限性由[无根测度的有限分支](unrooted.md#有限总质量分支的平移结构)在每个有限窗外可读。三者都有尾代表，且各根的振幅律等价，得开头的三个二择一。

本文尚未排除最大磁化正事件的概率为一。尾平凡性只把可能的有序限制在整律发生的情形。
