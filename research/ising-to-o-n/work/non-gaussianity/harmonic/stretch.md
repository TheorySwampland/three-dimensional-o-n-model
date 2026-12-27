# 首越响应的双时刻分解与远近次序

**研究推导，待复核。** 沿用[两种释放](release.md#用到达时那一张角图)和[真首越响应](chainrow.md#对无穷远大响应的要求)的记号，任意固定整数 $N\ge3$。取 $p_0=x_0=x=9/8$ 的纪录，故 $\lambda=15/8$。在同一条开桥的**两处**切开中段，保留它的一个磁二点作权。以下把两个方向都可能给大的情形限制到一类按真时刻排序的两位置上。

## 结论

记 $y=y_l,\ \tau=\tau_l,\ \ell_i=1+|i-y|_\infty$。用平方半径向量
$$
 r_{s,t}=a_*+T_{[s,t]},\qquad W_l(s,t)=
       \partial_{r_i}\partial_{r_j}L_y(r_{s,t}),
 \qquad i=I_s,\ j=I_t,\quad \tau<s<t<T .
$$
令 $\mathcal C$ 表整路在固定大盒 $Q$ 中。取任意 $0<\gamma<10/21$，
$$
 P_l=\iint_{\tau<s<t<T}
       \mathbf1_{\{\ell_i<R^{11/20},\ \ell_j>R^{9/20},\
                             \ell_j>R^\gamma\ell_i\}}\,
                   (W_l(s,t))_+\,ds\,dt .
$$
失败时相关项置零。存在 $\delta>0$ 使
$$
 \boxed{\quad
    \mathbb E\left[\mathbf1_{\mathcal C}
       \sum_{l\in J}\big(L_{y_l}(a_{\tau_l})-P_l\big)_+\right]
                             \lesssim R^{1/2-\delta}.
    \quad}                                                         \tag{1}
$$
还可将 $P_l$ 中正部整个换成下式，$C$ 充分大，帽表只把 $i,j$ 和它们的邻点提到一，
$$
          C\sum_v f_v
            \widehat{\langle z_y\bar z_v z_j^2\bar z_i^2\rangle}_{r_{s,t}} .
                                                                    \tag{2}
$$
这里是**先近后远**，并且只留一支二荷。这个限制取决于所用中段和余图，未直接换到起表。

于是对充分小的 $\zeta>0$，若在某对[共同固定面](fixedheight.md#在每个指定高度读磁行)的两窗上，
$\mathbb P\{\mathcal C,\ P_l>R^{-1/2-\zeta}\}=o(1)$ 对每个固定充分大的盒倍率成立，$l$ 在允许高度中均匀，则 W 和[无死亡](outward.md#结论)下，对 $0<\zeta'<\zeta$ 有
$$
      \Pr_{0,\infty}\{H_{y_l}(q_{\tau_l})>
                               R^{(2-x_0)/2-\zeta'}\}=o(1).
$$
只需取 $\zeta<\delta$。先用 (1) 与 Markov 得到 $L_{y_l}(a_{\tau_l})$ 的对应上界，再逐行用[真首越后验](chainrow.md#只在选中位置使用角图)，换端、平移和移去留盒条件同该文。这里尚未给出 $P_l$ 本身所需的估计。

## 两处靠近时的另一界

对任意 $i,j$，包括同点，记 $g_r(y,v)=\langle z_y\bar z_v\rangle_r$，$\hat r$ 如 (2)。任给 $M>0$，
$$
       |\partial_i\partial_j g_r(y,v)|
             \lesssim_M (1+\log R)\,\partial_i g_{\hat r}(y,v)
                                           +R^{-M}.                  \tag{3}
$$
右侧是在升星后的表上求导。导数都对平方半径取。用[两套定向 (5)](../../../../phase-diagram/work/neutrality/euler.md#负二阶项的全部来源)及[合并表](arcpair.md#两份合并表)的记号，令 $Q'=y-v$，
$$
 A_i=\mathbf1_{i=y}+\mathbf1_{i=v}+\deg_i(M'),\qquad
 B_i=\mathbf1_{i=y}+\mathbf1_{i=v}+\sum_{a\sim i} h_a^2 ,
$$
$M'$ 为合并无向图，$a$ 为邻接的有编号副本。于是
$$
       2r_i\partial_i g_r(y,v)
           = Z_0^{-2}\sqrt{r_y r_v}
                        \sum_{M'}w(M') n_{Q'}(M')^2 B_i .
$$
再求导。分母项为 $-2(\partial_j\log Z_0)\partial_i g_r(y,v)$，第一因子有界，由无源偶度及升高 $j$ 的星即得。分子项在右侧和式内把 $B_i$ 换成 $B_i(A_j-2\mathbf1_{i=j})$，并在外面除以 $4r_i r_j$。两项均可逐项先吸收分子逆幂再升星。确实 $A_i$ 是偶数，$B_i\ne0$ 时 $A_i\ge2$，同点两次求导有贡献时 $A_i\ge4$。固定星的无源配分可比。升星后 $A_j$ 限于 $C_M(1+\log R)$，余下由[固定余荷重数矩](../../switch/visit/mark.md#余荷固定时的边占用矩)的指数尾及 $B_i\le A_i$ 取任意负幂。即得 (3)。按 $f$ 求和的多项式损失可预付。

## 两种释放的恒等式

写 $N_i=\mathbf1_{\ell_i\le R^{9/20}}$，$F_i=\mathbf1_{\ell_i\ge R^{11/20}}$，$H_i=1-N_i-F_i$，$U_i=\partial_i L_y(a_*)$。对固定终时 $t$ 及固定初时 $s$ 分别有
$$
   \frac{dD_l^+(t)}{dt}=U_j+\int_\tau^t W_l(s,t)\,ds,\qquad
   \frac{dD_l^-(s)}{ds}=U_i+\int_s^T W_l(s,t)\,dt .
$$
有限图真时刻的停留给分段微积分，半径为零的情形可取连续极限。故
$$
 \begin{aligned}
 L_y(a_\tau)-L_y(a_*)&=
     \int N_j\,dD_l^+(t)+\int F_i\,dD_l^-(s)
                    +\int_\tau^T H_i U_i\,ds\\
     &\qquad+\iint_{\tau<s<t<T}(1-N_j-F_i) W_l(s,t)\,ds\,dt .
 \end{aligned}                                                      \tag{4}
$$
由[释放 (1)](release.md#两个方向在同一条路的限制)，首两项及末表值在 (1) 的求和中有严格幂余量。下面每次只在 $Q$ 中计位置，正项可放开其他留盒限制。写 $\lesssim_*$ 表允许损失任给小幂，$a_d=X_d/d^3\lesssim_*d^{-\lambda}$。

固定 $y,i$ 估第三项。切开在 $i$ 的实际停留，删去首越入步，放开步列限制，得到 $w\to y'$、$y\to i$、$i\to f$ 三条物理桥，$y'\sim y$。余图的无源角表给 $U_i$。在这段距离内 $i$ 离窗，按[单星导数](release.md#正向释放)升星后所需的角表只有 $2i-y-v$，$v$ 按 $f$ 求和。用[逐边磁权](../returnpath/pair.md#结论)，三条体窗边给 $g^{3/2}$，两条 $i,y$ 边给 $a_{\ell_i}^2$。这里及下文恢复有限星用[两段的恢复法](release.md#正向释放)，三段的每个星点总次数超出对数时至少一段超出，可先读该段，其余两段质量对固定真端各有常数界。移回删边端点用[指定配对移步](../returnpath/offset.md#按指定配对移动一步)。当 $\ell_i\asymp D$，$y,i$ 求和后至多
$$
                        R^{3/16+o(1)}D^{-3/4} .
$$

## 同一段上有一枚额外角二点

固定 $y,i,j$。在 $s,t$ 分割实际时间，删首越入步。按[同一底层测度](../traceaxis/color.md#一份公共的底层测度)先读三条物理桥 $w\to y'$、$y\to i$、$j\to f$，在其后无源平面表 $r$ 上保留 $i\to j$ 的角桥，恰有 $r=r_{s,t}$。故估计 (4) 末项的绝对值时，在三旧桥的测度及 $r$ 上只须积分
$$
                    g_r(i,j)|\partial_i\partial_j L_y(r)|.
$$
这包含 $s,t$ 在同一次停留的情形，每个切口给一个时间坐标。记 $X=\widehat{\langle z_j\bar z_i\rangle}$，以下简写 $C(H)$ 为帽表的角荷矩，$H$ 中每个单位有实际长度，$-f$ 表一枚负窗腿。记 $d=1+|i-j|_\infty$，$L,D$ 分别是 $\min(\ell_i,\ell_j)$ 与 $\max(\ell_i,\ell_j)$ 所在的二进档，下式中 $d$ 也可按档使用。

先设 $i\ne j$。用[异星混合导数 (4)](arcpair.md#调两个平方半径)及角图 Ginibre，只须积两项 $X C_{\pm2}$，其中 $C_k=C(y-f+k(j-i))$。对 $j-i$ 或 $i-j$ 用[角荷凸性](../../../../phase-diagram/work/fieldpower/ribbon.md#二荷偶极的三次合并)在 $[-4,1]$ 取弦，按窗腿求和并用 Hölder，
$$
           X C_{\pm2}\le C_{\pm2}^{3/4} C_{\pm3}^{1/5}
                                                   C_{\mp2}^{1/20}.
                                                                    \tag{5}
$$
若 $k\ne0$，以 $u=i$ 表 $k>0$，$u=j$ 表 $k<0$。旧桥及平面表上的积分满足
$$
            \int C_k\lesssim_* g^{3/2}a_{\ell_i}
                          a_d^{|k|-1}(a_d+a_{\ell_u}),
                     \qquad |k|\in\{2,3\}.                         \tag{6}
$$
确实三旧桥费用 $g a_{\ell_i}$。在新增角表中，$y$ 或接终窗，或接 $u$，后一种另一处还有一条至窗的边。异处每一条指定边都有逐边磁权，重合处可各列一个有编号中心。窗内的真位置也可用 $\sum_v f_v a_{1+|j-v|}\lesssim \sqrt g$，见[负向释放](release.md#从实际前缀看后续下降)。以上先逐项恢复星和移回删边端，再对有限多个指定配对求和，不分开估计随机余图中的几条桥。

当 $D>8L$ 时 $d\asymp D$。对 (5) 再用 Hölder，将 (6) 代入，计入 $O(R^3L^3D^3)$ 个位置组。各档的费用除去 $R^{3/16+o(1)}$ 后为
$$
 \begin{array}{c|cc}
                         & X C_2 & X C_{-2}\\ \hline
       \ell_i\asymp L     &(D/L)^{21/32}& (L/D)^{33/32}\\
       \ell_j\asymp L     &(L/D)^{93/32}& (L/D)^{39/32}.
 \end{array}                                                       \tag{7}
$$
例如左上角计入 $a_L^{39/20}a_D^{5/4}$。只有左上角可在 $D/L$ 很大时产生问题，$\ell_j\le R^\gamma\ell_i$ 时该项也有严格幂余量。余下看 (4) 的系数，因 $N_j=F_i=0$ 才能在左上角非零，所得正部正是 (1) 留下的范围。由混合导数界及 (7) 右上角，也可只留 (2)。

## 距首达点同档的两处

若 $D\le8L$ 且系数非零，必有 $D\lesssim R^{11/20}$，两点均离终窗，且 $D\gtrsim R^{9/20}$。由 (5)、(6) 及 $O(R^3D^3 d^3)$ 种位置组，在 $i\ne j$ 时得到每档
$$
                \lesssim_* R^{3/16}(D/d)^{9/8}.
$$
再由 (3) 和[单星角导数](release.md#正向释放)，可改积 $X C(2i-y-f)$，允许损失任给小幂。对 $i-j$ 在 $[-3,1]$ 取弦，
$$
 X C(2i-y-f)\le C(2i-y-f)^{2/3}
        C(3i-j-y-f)^{1/4} C(3j-i-y-f)^{1/12}.
$$
三份各给一条跨度 $D$ 的边和一条体窗边，后两份各多一条跨度 $d$ 的边。连旧桥与位置数至多
$$
                 \lesssim_* R^{3/16} D^{-3/4}d^{19/8} .
$$
同点也有此界，直接用 $X\le1$。取两界之小，于 $d\asymp D^{15/28}$ 相遇，得
$$
            \lesssim_* R^{3/16} D^{117/224}
                    \lesssim_* R^{3/16+(11/20)(117/224)} .
$$
末幂严格小于 $1/2$。按二进档求和即得 (1)。
