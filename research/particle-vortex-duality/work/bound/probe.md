# 总方向闭迹检验与高斯磁极限

**条件推导，待复核。** 补齐[高斯磁核的三次检验](gaussian.md)中内闭迹矩的限制。采用同一页的输入 1、2，**无须输入 3**。特别允许磁轴值在趋近零的倍率上远超过固定倍率的幂律预期，未假设平方泡图、真空流方差或分离流二点有界。证明使用[总方向闭迹的尾界](../current/loop.md)。

## 结论

在三维最近邻铁磁 XY 自由态，沿 $0<\beta_R\le\beta_\chi$ 的一列 $R\to\infty$，记 $b=g(R)$ 为磁点积轴值，$X_R$ 为半径 $R$ 的盒内点积和。设

* $g(\lfloor cR\rfloor)\asymp_c b$ 对每个固定 $c>0$ 成立，$X_R\lesssim R^3 b$，且有[无磁接触 (1)](three.md#触面总权的三阶一致可积与同迹消失)。
* 互异点紧集上的二、四、六磁腿矩按每腿 $b^{-1/2}$ 归一后，局部一致趋于圆对称中心复高斯的 Wick 配对。协方差 $G$ 有[正质量谱表示 (1)](gaussian.md#所用输入)，非零且每个正距有限。

则存在固定 $d>0$ 使
$$
                 \boxed{\quad
                \liminf_R R^4 N(\lfloor dR\rfloor)>0 .
                 \quad}                                                \tag{1}
$$
$N(l)=-\langle j_0(0)j_0(l e_0)\rangle$。与[同温两轴比较](../../../ising-to-o-n/work/infrared/normal.md#转移空间上的恒等式)合用，切向轴值也有同一下界。这里的比例 $d$ 可依赖整列。

总质量谱重无限时，[一余弦两正弦的符号检验 (9)–(10)](gaussian.md#一余弦两正弦消去无穷总谱重)已经证明 (1)。以下只需处理**总谱重有限**的情形。于是 $G(v)\le C/|v|$，分离收敛及无磁接触给
$$
      \limsup_R\frac1{R^3 b}\sum_{|v|_\infty\le\delta R}
                 G_{\rm lat}(v)
                =\int_{|u|_\infty\le\delta}G(u)\,du\le C'\delta^2 .
$$
这里 $G_{\rm lat}$ 为全格点积。该估计用于闭迹尾界中先固定 $\delta$ 再送格距极限的步骤。

## 一张图上保留两种配对

先取关于过格点镜面 $H$ 对称的自由盒，$x'$ 表示左内点 $x$ 的镜像。写 $G_{ij}$ 为盒内点积，$F_{a_1\ldots a_n;b_1\ldots b_n}$ 为盒内复磁矩，分号前正腿、后负腿。用[折叠](../../../ising-to-o-n/work/sector/fold.md#有限图的折叠参数)的无向带标号重图。固定此图后，两套定向独立。差方向 $\alpha$ 只在内部平衡并配对，总方向 $\eta$ 在包括镜面在内的全图平衡并配对。两套配对及[单纯形权](../../../ising-to-o-n/work/sector/residue/fold-moment.md#共同实现)也分别独立抽样。沿用 $\Lambda_x$ 表示 $\alpha$ 在触面迹上的局部时间和。对互异左内点 $y,z$ 定义
$$
                 P_{yz}=2\sum_{p\text{ 为 }\eta\text{ 闭迹}}
                                       L_p^\eta(y)L_p^\eta(z).
$$
允许 $p$ 经过镜面。固定无向图后
$$
               \mathbb E[P_{yz}\mid\text{无向图}]
                     =\frac{N^\eta_{2(y-z)}}{N^\eta_0},                \tag{2}
$$
其中 $N^\eta_s$ 为散度 $s$ 的定向数。确实，暂不在 $z$ 处配对，在 $y$ 加一枚标记，标记所在迹到达 $z$ 时反转一端至 $z$ 的段，恰得到 $2(y-z)$，反向时两外端必去 $z$。若到达，补配 $z$ 后该段与一枚新标记同循环的概率为 $1/2$，见[固定重图的计数](../../../ising-to-o-n/work/sector/residue/affinity.md#固定重图的三角不等式)。目标定向要求每点偶度，故出现目标项时原图一定有平衡定向。

因此在任何只依赖无向图、$\alpha$ 及其辅助变量的期望中，乘 $P_{yz}$ 等于只把 $\eta$ 散度改为 $2(y-z)$，仍除以原真空配分。改荷后两物理层各加 $y-z$，第二层的点取镜像。再用[触面标记换向](../../../ising-to-o-n/work/sector/residue/fold-moment.md#任意阶镜面读数)，得到
$$
     \mathbb E P_{yz}=F_{y y';z z'}=:V,\qquad
     \mathbb E[\Lambda_xP_{yz}]=F_{x y y';x' z z'}.                   \tag{3}
$$

## 加两枚触面标记只付一条短边

取左内点 $x,w,y,z$，允许 $x=w$。除 $x,w$ 与 $x',w'$ 两对外，八个带标签位置间的点积均至多 $B$，写 $a=G_{xw}$。有绝对常数 $C$ 使
$$
        \boxed{\quad
          \mathbb E[\Lambda_x\Lambda_w P_{yz}]
                                \le C B^3(a+B).
                \quad}                                                \tag{4}
$$
若 $x=w$，用 $\Lambda_x^2\le\Lambda_x$、(3) 及复 Wick 即可。现设 $x\ne w$。

在 $\eta$ 改荷下，按[触面两标公式 (6)](../../../ising-to-o-n/work/sector/residue/fold-moment.md#二点的精确式)披露所有 $\alpha$ 触面迹及其 $\eta$ 定向。未披露部分的两物理层有相同的内区荷 $q$，其中已含 $y-z$。拆配对阶乘后记删弱内图为 $K$，$p=\sqrt{t_x t_w}$，$0\le t_i\le1$ 为分配给余图的参数。用包括原真空归一在内的正披露权作内积，写
$$
       Z=Z_K(q),\quad X=Z_K(q+x-w),\quad Y=Z_K(q+w-x).
$$
与原公式一样，切开两标后全通面的项给同号两标，恰有一条直连的项给同迹质量的两倍，两条直连给余图两层相反移荷与四外腿因子 $p^2$。只改 $\eta$ 散度不影响这三类的标签数，故
$$
 \begin{aligned}
   2\mathbb E[\Lambda_x\Lambda_wP_{yz}]
     &=S_1+S_2-\langle pX,pY\rangle,\\
   S_1&=F_{x w y y';x' w' z z'},\qquad
   S_2=F_{x w' y y';w x' z z'},\\
   \|Z\|^2&=V,\qquad
   \|X\|^2=F_{x x' y y';w w' z z'},\qquad
   \|Y\|^2=F_{w w' y y';x x' z z'} .
 \end{aligned}                                                        \tag{5}
$$
最后两个平方仅给 $\eta$ 另加 $\pm2(x-w)$，$\alpha$ 无外腿，故不用因子 $p$。

这里 $S_1\le C B^4$。其余三枚八点 $S_2,\|X\|^2,\|Y\|^2$ 各有上界
$$
                         a^2 V+C B^3(a+B).                            \tag{6}
$$
采用[复 Wick (2) 的第一步](../../../ising-to-o-n/work/loop/overlap.md#极点以内)，先对来自 $x,w$ 的正腿作一条配对上界。若配了短边，再对 $x',w'$ 的正腿作同样一步。两条均配短边时停下，保留余下的四点 $V$，其系数恰为 $a^2$。其他情形用完整 Wick 都至多一条短边。若一开始就将 $V$ 继续拆成两条点积，误差会失去 (4) 的一次短边性质。

还需首阶移荷。在 $\eta,\alpha$ 同时加 $x-w$，$\alpha$ 新外端直连的质量为 $\langle pX,Z\rangle$。否则两端都通面，反转 $w$ 端至面的差方向，所得物理矩为 $F_{x y y';w' z z'}$。故
$$
        \langle pX,Z\rangle
           \ge F_{x y y';w z z'}-F_{x y y';w' z z'}
           \ge F_{x y y';w z z'}-C B^3 .
$$
交换 $x,w$ 得 $\langle pY,Z\rangle$ 的相应界。令 $A=p(X+Y)/2$，对 $\cos(\theta_x-\theta_w)$ 和 $\cos(\theta_y+\theta_{y'}-\theta_z-\theta_{z'})$ 用 Ginibre，得 $\langle A,Z\rangle\ge a V-C B^3$。于是
$$
 \begin{aligned}
       \|A\|^2&\ge 2a\langle A,Z\rangle-a^2V
                  \ge a^2V-C' a B^3,\\
       \langle pX,pY\rangle
          &=2\|A\|^2-\tfrac12(\|pX\|^2+\|pY\|^2)
                  \ge a^2 V-C'' B^3(a+B).
 \end{aligned}
$$
代回 (5) 即得 (4)，所有步骤都不除以 $V$ 或余图配分。

## 一阶尾界已足够

取同一左侧紧盒 $K$ 内的三个时间带 $K_1,K_2,K_3$，到镜面有固定正距，带间距至少 $1/k$，$k$ 为充分大的整数。下文 $\limsup_R$ 对辅助概率均先在固定 $R$ 取自由盒耗尽上极限。写
$$
   \Lambda_R(f)=\frac1{R^3 b}\sum_x f(x/R)\Lambda_x,\quad
   P_R(h,l)=\frac1{R^6 b^2}\sum_{y,z}h(y/R)l(z/R)P_{yz},\quad
   T=P_R(\mathbf1_{K_2},\mathbf1_{K_3}),\quad
   M=\Lambda_R(\mathbf1_{K_1}).
$$
有
$$
 \limsup_R\mathbb E[M^2T]\le C_K(1+k)^{12},\qquad
 \limsup_R\mathbb E[T\mathbf1_{T>L}]
                             \le C_K(1+k)^q L^{-\epsilon}\quad(L\ge1), \tag{7}
$$
其中 $q<\infty,\epsilon>0$ 固定。第一式用 (4)，因 $B\le C_K(1+k)^3 b$ 可取，由坐标压缩和 $X_R\lesssim R^3b$ 即得。对 $a$ 的一次行和至多 $C_K R^3 b$。第二式正是[总方向闭迹一阶尾](../current/loop.md)，$T$ 为该重叠量的两倍。

若 (1) 不成立，按轴值单调性对 $d=1/j$ 对角取列，所有正距的 $R^4N(\lfloor dR\rfloor)$ 均趋零。于是[同触面迹消失和二阶公式 (6)](gaussian.md#同迹重叠的二阶消失)给
$$
 \lim_R\mathbb E\Lambda_R(f)^2=
     \iint f(x)f(w)
           [G(x-x')G(w-w')+G(x-w')^2]dx\,dw .                       \tag{8}
$$
这一步只用了输入 1、2。右侧在整个 $K^2$ 上核光滑，包括 $x=w$。

取[三条时间带的实窗](gaussian.md#一次横向高频检验)
$$
 f_i(s,u)=\tau(k(s+1)-3i)\,\chi(u)
                   (\cos(k u_1)+\cos(2k u_1)),\qquad i=1,2,3,
$$
$s$ 为负时间，$u$ 为两维横坐标，$\tau$ 为 $(0,1)$ 中非负非零光滑紧支函数，$\chi=\psi*\psi^\vee$，$\psi$ 为横向非负非零光滑紧支函数。取 $K_i$ 包住对应窗。由 (8) 横向分部积分，$\lim_R\mathbb E\Lambda_R(f_1)^2$ 随 $k$ 以任意次幂衰减。按 $T\le L$ 与 $T>L$ 分割，用 $|P_R(f_2,f_3)|\le C T$、$|\Lambda_R(f_1)|\le C M$ 和 Cauchy，
$$
 \left|\mathbb E[\Lambda_R(f_1) P_R(f_2,f_3)]\right|
   \le C L(\mathbb E\Lambda_R(f_1)^2)^{1/2}
        +C(\mathbb E[M^2T])^{1/2}
                        (\mathbb E[T\mathbf1_{T>L}])^{1/2}.
$$
对任意目标幂次，取 $L=(1+k)^D$，$D$ 是依赖该幂次的充分大常数。故左边的 $\limsup_R$ 也以任意次幂衰减。

## 分离六点给相反的读数

由 (3)，上述期望的极限正是三个窗乘以连续六腿矩的积分。写 $g_{ab}=G(a-b)$，$r_{ab}=G(a-b')$，其 Wick 核为
$$
 \begin{aligned}
   &G(x-x')(g_{yz}^2+r_{yz}^2)\\
   &\quad +g_{yz}(g_{xz}r_{xy}+g_{xy}r_{xz})
              +r_{yz}(g_{xy}g_{xz}+r_{xy}r_{xz}).
 \end{aligned}                                                        \tag{9}
$$
这里 $x,y,z$ 分别在三条不同的时间带中，六腿全分离。每项与三个实窗的积分均非负，因为每条边在正时间间距的横向 Fourier 密度非负可积，横窗的变换是 $|\widehat\psi|^2$ 的平移之正和。

只保留 $r_{xy}g_{yz}g_{zx}$，按 $xy,yz,zx$ 的次序令动量各落在 $0,k e_1,-k e_1$ 的固定小邻域。三处横窗的变换在相应动量差上有统一正下界。镜像边的密度有固定正下界，另两边各至少 $c/k$，由正谱表示限制在一个正质量的有界质量区间即可。三条时间带再付 $c' k^{-3}$。因此 (9) 的积分至少为 $c'' k^{-5}$，与上节矛盾。

证明只需先固定时间带与截断，再取自由盒和格距极限，最后送 $k\to\infty$。总方向闭迹只作辅助变量，未要求它本身有连续极限。
