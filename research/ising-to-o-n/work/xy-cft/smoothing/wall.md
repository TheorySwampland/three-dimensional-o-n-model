# 一张局部角流反射检验推出中间正场屏蔽

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。假设[非零全格距磁极限](../normalization.md)和[标准柱曲率](../../os/vector/twist.md)一致有界。取 $X=\cos\theta,Y=\sin\theta$，$a_s^2=E X_0 X_{s e_1}$，则 $a_s$ 正则变化，次数 $-\Delta$，$1/2<\Delta<3/4$。以下只需给**一枚零场局部角流**减去一份磁多项式，在一个坐标方向检验其远处反射范数。四次幂已经足够。这里尚未证明这项检验。

## 读数

取光滑非降函数 $p$，$p(t)=0$ 于 $t\le-1/2$，$p(t)=1$ 于 $t\ge1/2$。置 $b(t)=p(t)-p(t-1)$，取[一小片净流](../pole/hidden.md#同一个小窗)对应的真实角流
$$
 \begin{split}
   j_{x,k}&=\beta_\chi\sin(\theta_{x+e_k}-\theta_x),\\
   J_r&=\sum_x
     [p((x_1+1)/r)-p(x_1/r)]\,b(x_2/r)b(x_3/r)\,j_{x,1}.
 \end{split}
$$
设 $P_r$ 为支在 $Q_{Ar}$ 中的固定次数磁多项式，$A\ge3$ 固定。每项同时有奇数枚 $X$ 腿和奇数枚 $Y$ 腿。对 $k$ 腿项，要求任意位置表的系数模至多 $C_k/(r^3 a_r)^k$，允许重合。固定任意一根坐标轴，以 $t_h$ 表距原点 $h$ 的垂直整镜面的[反射半范数](../screen/crossbox.md)。假设对某个 $q>6-4\Delta$ 有
$$
    \boxed{\qquad
      \limsup_{\substack{r\to\infty\\h/r\to z}}
          t_h(J_r-P_r)\le C z^{-q}
                    \qquad(z\ge 8A).
          \qquad}                                                   \tag{1}
$$
可取 $q=4$。不要求 $h/r\to\infty$ 时原格误差的联合速率。检验只用零场上的一项二流、单流磁词与纯磁词，自反射方向可以平行于流也可与流正交。

设 $u,v\ge0$ 分别支于 $Q_R,\ \partial Q_{8R}$，可在最后趋至硬钉扎。令 $K_H$ 为纵场 $X_H$ 中的横向二点。则 (1) 推出
$$
   \boxed{\quad
     \lim_{t\to\infty}\limsup_{R\to\infty}
       \sup_{u,v}u^{\mathsf T}K_{u+v+w}v=0,\qquad
          w=\frac{t}{R^3 a_R}\mathbf 1_{Q_{6R}\setminus Q_{2R}} .
       \quad}                                                       \tag{2}
$$
事实上对 $t$ 有严格幂次上界。若磁极限另有共形律，由[三荷检验](../wall.md)即得三荷幂降及 $2\Delta<D_2<3/2$，无需匹配报告。

## 只把一端转到第二轴

以下可先在任意充分大的自由耗尽盒计算。先将 $w$ 换成任意支于中间环的非负场。写 $l=v+w,\ H=u+l$。以 $E_\perp$ 表场项为 $Y_u+X_l$ 的异轴模型，置
$$
       U_i=(K_H u)_i,\qquad D=l^{\mathsf T}K_H u .
$$
有 $D\le C$，因为可将全部 $l$ 作为一端，[两端接线比较](../../lee/phase/rayleigh.md#标签相位与重定向)和柱曲率界适用。并且
$$
             U_i\le E_\perp Y_i\le4^D U_i,\qquad
             E_\perp X_i\le m_i(H),\qquad \sum_i w_i U_i\le C .     \tag{3}
$$
第一式按 $Y_i$ 的实际配偶抽路，它必接到 $u$。与[异轴路的强度比](orthogonal.md#测度比较)相同，余图和原图两份相位配分比给 $[1,4^D]$ 中的因子。第二式由撤掉横场使纵磁化增加，再沿纵轴补 $u$ 即得。撤场可给定 $Y_i^2$ 用[振幅格条件](../amplitude/ward.md#一个逐窗估计)，下节也会用到。

若格点函数 $\phi$ 在 $Q_R$ 为零，$\partial Q_{8R}$ 为一，且 $0\le\phi\le1$，记 $d_k\phi(x)=\phi(x+e_k)-\phi(x)$。逐点转角得
$$
        -E_\perp\sum_{x,k}d_k\phi(x) j_{x,k}
                 =E_\perp Y_{v+\phi w}
                 \ \ge\ u^{\mathsf T}K_H v .                        \tag{4}
$$
故只需控制一枚流的期望。中间场的贡献和所需项同号。

## 两色奇的磁多项式

在边长 $O(r)$ 的盒 $B$ 内若 $m_i(H)\le C a_s$，$r\le s$，以 $\overline U_B=|B|^{-1}\sum_{i\in B} U_i$ 记平均。对任一支于 $B$ 的上述磁多项式，有
$$
    |E_\perp P_r|\le C_P\,\frac{a_s\overline U_B}{a_r^2}.           \tag{5}
$$
这里 $B$ 可取模板的固定倍数扩大，半径与 $r$ 可比。证明时取系数绝对值。所有实磁单项式期望非负，并且
$$
        E_\perp\prod X_i\prod Y_j
           \le E_\perp\prod X_i\ E_\perp\prod Y_j .
$$
给定全体第二色平方，符号独立，两个单项式的条件均值分别递减和递增。两种非负场都可接到固定正号，故条件 Griffiths 与振幅正关联给出上式。

对任一色的奇数枚腿，至少一枚必须接向相应场腿。指定这枚标签，抽掉通到场的路，按所有选择求和可得上界。抽路质量正是该点单色磁化。对余下同色单项式先撤掉正交场，再恢复全部振幅和同向场，最后统一用全纵场 $H$ 上的纵向单项式作上界。第一步仍用振幅格条件，后两步用 Ginibre。$k-1$ 枚腿在 $B$ 分别均匀平均时，这一上界为 $O_k(a_r^{k-1})$。确实沿盒上非负场 $t\mathbf1_B/(|B|a_r)$ 增压，纵向连通二点至多为零场核，零场盒均值方差至多 $C a_r^2$，初均值至多 $C a_s\le C'a_r$。取 $t=1$，留指数展开的一项即可。用 (3) 估两色指定标签均值，再乘系数界就得到 (5)。

## 单镜余量的用途

记 $Z_r=J_r-P_r$，取一枚平移后的模板，中心 $z$。若所有场离中心至少 $8L$，且 $L/r\to M\ge16A$，则
$$
    \limsup_{r\to\infty}|E_\perp\,\tau_z Z_r|\le C M^{-q}.          \tag{6}
$$
允许同时作任一坐标置换。为证此式，在距中心 $L$ 的立方壳先取内部预测。再在**无场**图上对壳和全部场点的记录应用[删边比较 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)，切掉 $Q_{4L}(z)$ 的穿界键。[固定比例代价](../stress/volume.md#一张切口的代价)一致有界。删后两组独立，内部绝对值期望为 $m_L(Z_r)$，用[六臂比较](../screen/crossbox.md)的记号。外部配分比至多为
$$
        \frac{E_{\rm cut} e^{Y_u+X_l}}{E e^{Y_u+X_l}}
          \le\frac{E e^{X_H}}{E e^{Y_u+X_l}}\le4^D .
$$
第一步先对齐，由实色配对非负，再用 Ginibre 补回普通边。故只须控制 $m_L$，未把零场删边比较直接用于给定外场的图。

由[自由盒内的流预测](../screen/slab.md#给定外部的任意固定阶矩)及普通磁矩上界，$m_{\lceil4Ar\rceil}(Z_r)\le C$。所引预测论证可直接在该自由盒中做，因为只用内部相位代价及未给定角的真实配分比。对 $h\ge 2\lceil4Ar\rceil$ 也有 $t_h(Z_r)\le C$，由[真流二点](volume.md#分离窗与真实键)和同色 Wick 即得。用[六臂比较 (11)](../screen/crossbox.md#任意幂的传递)取幂 $q$，达到最大值的 $h/r$ 沿子列有界收敛，应用 (1) 即有 (6)。

## 有场和空白交替

先取充分大的整数 $N$ 和 $M\ge16A$。取 $s=\lfloor R/N\rfloor$，$r=\lfloor\eta s/M\rfloor$，$L=Mr$，其中 $\eta>0$ 为固定小常数。中间加场的剂量为 $h_s=1/(s^3a_s)$，但暂时在下列空带撤场。令 $d_j=3R+64Lj$，取使 $3R\le d_j\le5R$ 的整数 $j$。在 $||x|_\infty-d_j|\le16L$ 的各带内撤场，其余中间环保持 $w_i=h_s$。

取 $d$ 遍历所有满足 $|d-d_j|\le2L$ 的 $r$ 的正整数倍，共 $K\asymp R/r$ 项。定义
$$
 \phi_d(x)=1-\prod_{k=1}^3
                [p((x_k+d)/r)-p((x_k-d)/r)],\qquad
 \phi=\frac1K\sum_d\phi_d .
$$
显然可用于 (4)。每个方向差分在该坐标只留两面，在每个横坐标作 $2d/r$ 项望远镜，恰将 $\sum d_k\phi_d\,j_{x,k}$ 展成带正负号的 $J_r$ 的平移和坐标置换之和。合并各 $d$，模板中心有 $O((R/r)^3)$ 个，按间距 $r$ 的格网计重数有界。每个中心的 $Q_{Ar}$ 都在相应空带中，距场点超过 $8L$。用 $\mathcal B$ 表这些小盒的表。

有
$$
               \sum_{B\in\mathcal B}\overline U_B\le C M^3 a_s .   \tag{7}
$$
先用间距 $L$ 的格网将全部小盒分组，每组含于一座半径 $3L$ 的盒 $E$ 内。沿一个使中心最大范数增加的坐标方向外移 $24L$，所得同样大小的 $F$ 位于有场带。各个 $F$ 的重叠数有界。包含 $E,F$ 的边长 $64L$ 的盒中，$m_i(H)\le C a_s$ 由[自然剂量上界 (4)](bias.md#计数触及小盒的开路)给出，这里两种磁单位在全格距条件下可比。先取 $\eta$ 充分小，使该上界小于这座盒的磁单位乘[局部 Harnack 比较 (5)](../channel/harnack.md#三维应用)所需的小常数。由此 $\overline U_E\le C\overline U_F$，用的是全同向的核和外端 $u$。在 $E$ 内的小盒平均之和至多 $C M^3 \overline U_E$。于是由 (3)，
$$
       \sum_{B\in\mathcal B}\overline U_B
        \le C M^3 L^{-3} h_s^{-1}\sum_i w_iU_i\le C_\eta M^3 a_s .
$$
全过程允许先取充分大的耗尽图，常数统一于端场强度。

## 求和

对 (4) 中每一片用 (5)、(6)，再用 (7) 及 $a_s/a_r\to(\eta/M)^\Delta$，得到
$$
   \limsup_{R\to\infty}\sup_{u,v} u^{\mathsf T}K_{u+v+w}v
           \le C\big[N^{-1} M^{2-2\Delta}+N^2 M^{2-q}\big].        \tag{8}
$$
这里 (6) 允许逐项取最坏值，在固定 $N,M$ 后只有有界项数。补回所有空带只会使左边减小，因横向二点随纵场逐点下降。取
$$
             \frac{2}{q-2}<\kappa<\frac1{2-2\Delta},
                      \qquad M=\lceil N^\kappa\rceil .
$$
区间非空恰是所用的 $q$ 条件。右边为 $N$ 的负幂。由于 $h_s R^3 a_R\to N^{3-\Delta}$，用单调性取 $N$ 为 $(t/2)^{1/(3-\Delta)}$ 的整数部分即可推出 (2)。

同一推导给一个更局域的充分条件。若在这些空带内，每枚半径 $\asymp L$ 的光滑标准流片的期望绝对值至多 $C(\overline U_E/a_s)^\xi$，其中 $2/3<\xi\le1$，$E$ 为该片所在的固定比例盒，则直接取 $r=L$。由 (7) 与 Hölder，(4) 的右边至多 $C N^{2-3\xi}$。这项条件仍需带外端的数据，(1) 则把问题全部移到了零场。
