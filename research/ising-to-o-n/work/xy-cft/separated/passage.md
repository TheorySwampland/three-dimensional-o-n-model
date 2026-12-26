# 先积掉内带的角荷恒等式

**研究推导，待复核。** 零场最近邻自由 XY。将两侧的真实角流移到一条只在内带走的普通开路上。它在抵达两张边面之前不能碰到任何一面。保留下来的磁读数在有径向削弱的原图中计算。与[两层镜像角差](../kelvin/chord.md)不同，这里允许角差两端的切向位置不同。

## 有限图恒等式

有限图分为 $A,D,B$ 三部，$A$ 与 $B$ 无边直连，边强 $J_{uv}\ge0$。$x\in A$，$y\in B$，$G(x,y)=\langle s_x\cdot s_y\rangle$，$C(P)$ 表角荷 $P$ 的归一化读数。$S_{uv}=\sin(\theta_u-\theta_v)$。对 $u\in A,v\in B$，写
$$
   d\nu_{uv}(p)=\tfrac12\sum_{i,j\in D}J_{ui}J_{jv}\,
                 d\mu_{ij}(\gamma\subset D,\,p).
$$
$\mu_{ij}$ 为原图普通点积桥，未限制时总质量 $G(i,j)$。$p$ 是[抽路后各点保留的半径](../../continuity/noisy-path.md#一条带削弱参数的路)，$D$ 外全为一。桥权已含余图配分比，故 $\langle\,\cdot\,\rangle_p$ 表对所有边取耦合 $p_i p_jJ_{ij}$ 后重新归一的期望。则
$$
 \boxed{\qquad G(x,y)=\sum_{u\in A,v\in B}
              \int \langle S_{xy}S_{uv}\rangle_p\,d\nu_{uv}(p).
       \qquad}                                                       \tag{1}
$$
还可取依赖 $A\cup B$ 的任意 $C^1$ 读数 $F$，右端的 $S_{xy}$ 换成 $F$，左端换成 $\langle\sum_{x\in A}\partial_{\theta_x}F\rangle$。

给定外角，内图受到实场 $h_i=\sum_{u\notin D}J_{iu}s_u$。条件期望满足
$$
               \langle s_i\rangle_{D,h}
                  =\sum_{j\in D}K^\circ_{ij}(h)\,h_j .
$$
确实在球面实配对中，从唯一的一枚标记出发必然归于某个场腿。指定那个副本后留下[单色开路](../../continuity/real-wick.md#被标记的一条路)，没有颜色闭圈乘数。对外部 $A$ 同时旋转，内图配分的对数导数就是
$$
 \sum_{u\in A,i\in D}J_{ui}s'_u\cdot\langle s_i\rangle_{D,h}
       =-\sum_{u\in A,v\in B}
            S_{uv}\sum_{i,j\in D}J_{ui}K^\circ_{ij}(h)J_{jv}.
$$
落回 $A$ 的项由 $K^\circ$ 对称消去。带上 $F$ 后分部积分，乘回原图密度，条件开路的分母消去。给定各步和削弱参数，外角积分正按同一个 $p$ 计算，因为削弱同时乘在普通边和所有到外部的场腿上。把单色改为点积桥付 $1/2$，得到 (1)。

由[四标号定向](../../switch/identity.md#四个外腿)及复荷 Wick，逐个 $p$ 都有
$$
 \begin{aligned}
   2|\langle S_{xy}S_{uv}\rangle_p|
       &\le C_p(x+y-u-v)\le C(x+y-u-v),\\
   C_p(x+y-u-v)
       &\le G_p(x,u)G_p(y,v)+G_p(x,v)G_p(y,u).
 \end{aligned}                                                       \tag{2}
$$
第一行后半是 Ginibre 增边。前半是另一对带荷四点之差的绝对值不超过第三种取向。全式允许重合腿。对 $\nu_{uv}$ 所支的每一图，不需要 $p$ 关于镜面对称。

## 绝对穿越数

有一个保留全部取向的读法。沿一条从 $x$ 到 $y$ 的普通桥，依次记它落在 $A\cup B$ 的位置。相继两个记录在异侧就记一次穿越，记总数为 $N$。则
$$
    \boxed{\quad
       \tfrac12\sum_{u,v}\int C_p(x+y-u-v)\,d\nu_{uv}(p)
                           =\int N\,d\mu_{xy}.
          \quad}                                                    \tag{3}
$$
事实上先在右侧选出一次穿越，记两端为 $u,v$，中间开路 $\gamma$ 完全在 $D$ 内。拆开两条进出边后，外段必连接 $x$ 到 $u$、$y$ 到 $v$，或连接 $x$ 到 $v$、$y$ 到 $u$。两种外段的和正是左端中 $C_p$ 允许的两种配对。具体地，先按标签抽出中段，进出边在重边表中按标号选取，抵消对应阶乘，留下 $J_{ui}J_{jv}$。外段即使再穿越也保留原图的边，不作任何删减。每条正负荷间的实坐标收缩付二，外段合计付四，原来的一条点积开路只付二，故有左端系数。所拆的边端只是换成标号，在各点不增减配对分母。给两种外段相反符号时，右边 $N$ 换成正反穿越数之差，恰为一。这也给出 (1) 的路径证明。

## 无返内段的行和

以下在三维全格自由 $\beta_\chi$。取第一坐标为时间。对整数 $l\ge1$ 定义
$$
    b_l(d)=\frac{\beta_\chi}{2}
             \mu_{(1,0),(l,d)}
                  \{\gamma\subset [1,l]\times\mathbb Z^2\},
      \qquad B_l=\sum_{d\in\mathbb Z^2} b_l(d).
$$
这里的无返只指在连回时间 $0,l+1$ 的两条指定边之间没有再访问这两个外面。允许反复访问时间 $1,l$。用全格桥权，不能将 $b_l$ 换成自由薄层二点。则
$$
                  b_l*b_m\le b_{l+m},\qquad
                  0<B_l\le1 .                                      \tag{4}
$$

把第一条路和时间平移 $l$ 后的第二条路以一条法向边相连，两段没有公共点，拼接的路恰好穿过该界一次，可以完整恢复。步权多出 $\beta_\chi/2$。两段的径向配分比在拼接后不小于原比值之积，见[实际时间拼接](../axis/peak.md#合并)。直接地，第一段的半径从削弱值恢复至一时，第二段也取一的对数配分增量更大，因为每条边的变化率更大且点积期望随边强非减。故有首式。在全格先限有限条固定步列，再用单调收敛。固定 $l$，截断到 $|d|_\infty\le L$ 后连用 $k$ 次，得
$$
       \left(\sum_{|d|_\infty\le L} b_l(d)\right)^k
                 \le\sum_{|d|_\infty\le kL} b_{kl}(d)
                 \le \tfrac{\beta_\chi}{2}(2kL+1)^2 .
$$
先令 $k\to\infty$，再令 $L\to\infty$ 即得第二式的上界。正下界只指每个 $l$，取直线路即可。

在任一有限横截面 $\Sigma$、时间无限的自由柱也有
$$
     b_l^\Sigma(i,j)=\frac{\beta_\chi}{2}
                 \mu^\Sigma_{(1,i),(l,j)}
                  \{\gamma\subset [1,l]\times\Sigma\},
        \qquad \|b_l^\Sigma\|_{\ell^2\to\ell^2}\le1 .               \tag{5}
$$
因时间反射矩阵对称，且 $(b_l^\Sigma)^k\le b_{kl}^\Sigma$ 逐项成立，右侧各项至多 $\beta_\chi/2$。固定截面、令 $k\to\infty$ 即得。柱中可先取时间有限自由盒的极限，普通桥的无穷远尾由其端点的真实触面质量控制，或只传递驻留于给定有限带的步列。后一情形的长度尾由有限带上触边重数的阶乘界得到。

## 柱中下界

取 $x=(R,0),y=(-R,0)$，
$$
    X_R=\sum_{Q_R}G(0,z),\quad a_R=X_R/R^3,\quad A_R=X_R/R,
       \qquad g_r=G(0,r e_1).
$$
设 $g_{2R}\ge c_0 a_R$。令 $L=L(c_0)$ 为充分大的固定整数，$\Sigma=[-LR,LR]^2\cap\mathbb Z^2$。则对 $1\le s\le R/2$，
$$
       \boxed{\quad
         \frac{c}{A_R}\ \le\
            B_{R,s}:=\frac{\mathbf1^\mathsf T b_{2s-1}^\Sigma\mathbf1}
                                  {|\Sigma|}\ \le 1 .
        \quad}                                                       \tag{6}
$$
事实上柱中 $G^\Sigma(x,y)\ge g_{2R}-4 g_{2LR}$。保留全格桥中不碰四张切向侧面的部分，每条这类步列移到柱中权重不减，见[步列权](../../large-charge/twotrail.md#一条和两条开迹的权)。碰面的部分由[单面反射](../drift/image.md)及坐标压缩给出。

由[滑动红外](../../infrared/scale.md)有 $g_{2LR}\lesssim a_R/L$，从而 $G^\Sigma(x,y)\ge c_0 a_R/2$。取 $D=\{|t|<s\}$，在 (1)–(2) 中用 $u=(s,i),v=(-s,j)$，有
$$
   G^\Sigma(x,y)\le \frac{\beta_\chi}{2}
       \sum_{i,j\in\Sigma} b_{2s-1}^\Sigma(i,j)\,
                                  C_{\rm full}(x+y-u-v).            \tag{7}
$$
(1) 可先在有限柱做，右边先用 Ginibre 换上全格四点再送柱高趋于无穷。所有正负腿相距至少 $R/2$，故四点至多为 $C a_R^2$。用 $|\Sigma|\asymp_L R^2$ 得 (6)。

还可只用两张端面上的一对点，先在 $A\cup B$ 的任意正权下平均 $x,y$，或保留 (7) 中的四点而不取上确界。特别是以下任一条件均足以排除相应的相对增长障碍。

* 若在所有 $g_{2R}\ge c_0a_R$ 的母半径及 $s\le R/2$ 上有 $A_s B_{R,s}\le C$，则所有尺度上 $A_l/A_r\le C'$ 对 $l\le r$ 成立。这里 $c_0$ 取足够小的固定常数，柱宽按上文选取。事实上给定 $r$，在 $R\ge r$ 的二进半径上选取 $A_R$ 最小点。由[全部半径下界](../growth.md)它存在，且 $A_R\lesssim A_r$。由[右方近极小](../kelvin/chord.md#右方近极小值)，它满足所需 $g_{2R}$ 下界。在 $l\le R/2$ 用 (6)，其余 $l\le r$ 由固定倍率比较即可。

* 在前一条件下，若没有严格超一次相对增长，则[长平台取根](../kelvin/chord.md#长区间上的有界振幅比)给出一份平稳经验极限。若另有
  $$
     \sup_i A_s\sum_j b_{2s-1}^\Sigma(i,j)\le C,\qquad
     \lim_{M\to\infty}\ \sup_{R,s}
       \frac{A_s}{|\Sigma|}\sum_{|i-j|_\infty>Ms}
                      b_{2s-1}^\Sigma(i,j)=0,                      \tag{8}
  $$
  则该经验极限只能由高斯磁场律组成。

为证第二项，所有充分大半径由第一项均满足 $g_{2R}\gtrsim a_R$。若所得常数比原先的 $c_0$ 小，将第二项柱宽取到足以再次保证 $G^\Sigma(x,y)\gtrsim a_R$，并在此宽度要求 (8)。反设可在经验极限支撑内取到一份有[同号点裂消失](../kelvin/orbit.md)的非高斯律。按平台内部的实际半径实现它，固定 $k\ge 2$，$s=2^{-k}R$，$A_R/A_s$ 有与 $k$ 无关的统一上界。在 (7) 除以 $a_R$，$|i|_\infty\le\delta R$ 的贡献由 (8) 至多为 $C\delta^2+o(1)$。$|i-j|_\infty>Ms$ 的贡献随 $M\to\infty$ 一致消失。

在余下项，先固定 $M,\delta,k$ 送 $R\to\infty$，按[分离核收敛](../../ward/flux/chart.md)可用相应极限的四点上确界代替 $a_R^{-2}C_{\rm full}$。再令 $k\to\infty$，两负腿间距至多 $(M+2)2^{-k}$，且其切向位置距原点至少 $\delta/2$。可取一张法向为切向分量的平面，将两负腿同两正腿以固定正间距隔开。反射 Cauchy 及[同号两点合并](../drift/collision.md)使此上确界趋零。确实若有坏列，先取两负腿共同极限点，用同一张分隔平面，两负腿的反射范数趋零，两正腿的反射范数有界。于是 (7) 右边趋零而左边远离零，矛盾。

(4)–(6) 无须柱曲率。尚未取得 $A_s B_{R,s}$ 的统一上界或 (8)，即使取得 (8)，仍须处理长平台中的高斯律。直接把 (1) 中的削弱拿掉后在极限使用高斯 Wick 抵消并不成立，(2) 控制的同号读数在高斯情形不消失。
