# 直接比较同一段的两次开口

**条件定理，研究推导待复核。** 采用[有限半矩形的背景差](frame.md)的磁空间，比较 [Ising 等末端替换中的总费用](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/WordExterior.lean#L60)。把开口留在趋向光面的类空片上，直接用**同一份有限输出**比较两个不同的外部。无需先把旧段和新段各分成同一只平面矩形及同一个余部。特别可跳过[两份矩形同时切分](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Pressure/Variation/Pairing.lean#L27)及其用到的矩形内外相对闭性。这里不推导整个运动管的对偶。

## 一条收敛引理

对代数 $P\subset Q$，$Y$ 与 $Q$ 对易，取
$$
    c(P,Q;Y)=\sup_{\Psi:M_d\to Y}
                    \{I(\Psi:Q)-I(\Psi:P)\}.
$$
读数取所有有限维数的保幺完全正映射。定义中只对同一读数作差。所用的测试代数 $Y$ 可同时逼近有限多次试验，含义见[共同有限读数](../fixed/matrix.md#一次读数可以同时恢复任意有限份试验)。故对 $P\subset Q\subset T$，有
$$
                  c(P,T;Y)=c(P,Q;Y)+c(Q,T;Y).                        \tag{1}
$$
证明如该处的[链式法则](../fixed/matrix.md#一边读数的互信息)，对 $Y$ 中两张接近上确界的试验用同一张细读数，后处理不增大任一差。$P,Q,T$ 不用内逼近。

若 $Q\subset Q_i\subset T$，$Q_i$ 的单位球的每个弱算子极限点都在 $Q$ 内，且 $c(P,T;Y)<\infty$，则
$$
                       c(P,Q_i;Y)\longrightarrow c(P,Q;Y).          \tag{2}
$$
这里的极限点指沿 $i\to\infty$ 抽取的极限。事实上对固定 $\Psi$，$I(\Psi:Q_i)\to I(\Psi:Q)$，下界由包含，上界由[弱极限与相对熵的有界二次式](../fixed/edge.md#从一份近最优输出控制全部输出)，不需 $Q_i$ 单调。对固定 $\Psi$ 取 $I(\Psi:T)-I(\Psi:Q_i)$ 的极限，再取上确界，得 $\liminf_i c(Q_i,T;Y)\ge c(Q,T;Y)$。用 (1) 从同一有限总量中减去即可。特别允许 $Q_i\subset V_i Q V_i^*$，其中 $V_i$ 是强趋于一的酉。对单位球序列两侧乘 $V_i^*,V_i$ 不改变矩阵元极限。

## 共同开口的费用

在同一坐标中有两份外部，编号 $a=1,2$。旧外楔 $U_a$ 扩大为 $U_a^+$，测量端 $Y_a$ 不变，满足
$$
   U_a\subset U_a^+,\qquad
   Y_a\subset (U_a^+)',\qquad U_a\vee Y_a=A'.
                                                                    \tag{3}
$$
$A$ 是同一个旧段。比较的量为 $c(U_a,U_a^+;Y_a)$。设有共同的 $X_i\subset X_*\subset A$，使
$$
 \begin{aligned}
   U_a^+ &\subset U_a\vee X_i\subset V_{a,i}U_a^+ V_{a,i}^*,
                      \qquad V_{a,i}\longrightarrow1\quad\text{强},\\
   c(U_a,A';X_*)&<\infty,\qquad
      \sup_{\Phi:M_d\to X_i}|I(\Phi:U_1)-I(\Phi:U_2)|\longrightarrow0.   \tag{4}
 \end{aligned}
$$
$X_i,X_*,Y_a$ 取上述可逼近测试代数，使用[对易端的条件对称性](../fixed/matrix.md#定义与结论)。这里只对加入的两端使用对称，底代数保留不动。结论是
$$
       \boxed{\quad c(U_1,U_1^+;Y_1)=c(U_2,U_2^+;Y_2)<\infty.\quad} \tag{5}
$$

确实 $X_i$ 和 $Y_a$ 均与 $U_a$ 对易，且彼此对易。由对称性
$$
 \begin{aligned}
 c(U_a,U_a\vee X_i;Y_a)
    &=c(U_a,A';X_i)\\
    &=\sup_{\Phi:M_d\to X_i}
                   [I(\Phi:A')-I(\Phi:U_a)] .
 \end{aligned}
$$
同样 $c(U_a,U_a\vee X_*;Y_a)=c(U_a,A';X_*)$ 有限。用 (2) 令 $i\to\infty$，左边收敛到目标。右边两种放置的差趋零，因为试验、正项完全相同，负项用 (4)。这一步没有把两种外部中不同的 $Y_1,Y_2$ 认作互相包含。

## 沿背景取一张倾斜图

下面在[标记坐标的几何](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Variation/Window.lean#L37)中实现 (4)。用[前页光坐标和 $\Gamma_\pm$](frame.md#两种切口都在这一区间内)。$N$ 是包含磁网 $M$、与它相对局域、Poincaré 协变的可加局域网。对开平面片 $P$，$\operatorname{dev} P$ 是以 $(z,x)$ 为心、半径 $|t|$ 的闭球全在 $P$ 内的时空点集。条件如下。

* $g_a$ 为两个 $\mathrm{AffineRemote}(128w)$ 背景，$f$ 是同一非负 Lipschitz 增量，支在 $|x|\le w/64$，高至多 $w/64$。$U_a=N(\Gamma_-(g_a))$、$U_a^+=N(\Gamma_-(g_a+f))$。旧切口满足 $U_a=N(\Gamma_+(g_a))'$。$Y_a$ 由与 $\operatorname{dev}K$ 严格类空的开区域生成，$K$ 用前页 $r=8w$ 的上半框。用 (3)。没有假定 $N$ 的一切区域均有 Haag 对偶。
* 用[类空图的传播](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Propagation.lean)及其局部直缝去除。具体地，若一片开域的每点在一张全局严格类空 Lipschitz 图上的全部因果投影都在另一开集的局部可读区域内，则前者的代数包含于后者的代数中。局部可读指有一个开邻域的代数在其中。还须在一张平面小盘上，移去过盘的直线后，两侧任意小厚度开邻域的代数仍生成整盘发展代数。这个去缝条件只在 $q=v=0$ 的平直区使用，并允许整体推进。
* 对 $0<d\le2w$，$N(\operatorname{dev}((-8w,8w)\times(0,d)))$ 上的有限读数满足[前页 (1)](frame.md#矩形的两端)的强实现。开口及固定上盖是可逼近测试代数。真磁网和[双锥楔交扩网](join.md#时空中的同一代数)的这项强实现见前页，尺度上界 $\Lambda(8w)<\infty$ 由[逐档求和](../selection/bootstrap.md#闭口与局部求和)给出。若在全部物理空间使用本页，只须改用[物理网中的同一估计](physical.md)。[共同标记段的比较](matched.md)在物理空间实现了本页的条件，并进一步移除横宽和高度之间的比例要求。

取共同 $L\ge1$ 上盖 $g_a,g_a+f$ 的 Lipschitz 常数。用 $0<\rho\le1$，$\rho L<1$。设
$$
 \begin{aligned}
 B_\rho(q,x,v)&=(\rho q,x,v/\rho),&
 b_\rho&=f/(1-\rho^2 L^2/4),\\
 E_\rho&=\{(x,z):0<z<\rho b_\rho(x)\},&
 X_\rho&=N(B_\rho\operatorname{dev} E_\rho),\\
 X_*&=N(\operatorname{dev}((-8w,8w)\times(0,2w))).
 \end{aligned}
$$
$f=0$ 时 (5) 平凡，以下取 $f\ne0$。在 $B_\rho\operatorname{dev} E_\rho$ 内有 $|x|< w/32$、$0<q<\rho^2 w/32$、$0<v<w/32$，从而 $X_\rho\subset X_*$。$X_*\subset A$ 由 (3) 及两端同 $\operatorname{dev}K$ 的类空性得到。旧楔的类空性用[背景的投影条件](frame.md#两种切口都在这一区间内)。

固定一份背景 $g$，置 $h=g+f$。用整张图
$$
                    q=\rho^2(v-g(x)).                              \tag{6}
$$
这是严格类空的全空间图。写成 $t$ 关于 $z,x$ 的函数，梯度长度平方至多
$$
                \frac{(1-\rho^2)^2+\rho^4L^2}{(1+\rho^2)^2}<1 .
$$
图上 $q<0$ 的点都在 $\Gamma_-(g)$，因为
$$
         v=g(x)+q/\rho^2<g(x)+qL^2/4
$$
并可对横向变量配方，见[斜率包络](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Wedge/Plane.lean#L23)。考察图上 $q\ge0$ 的点 $(q,x,v)$，若它同 $\Gamma_-(h)$ 中的 $(-p,y,u)$ 因果相连，则
$$
             v\le u-\frac{(x-y)^2}{p+q},\qquad p>0.
$$
在 $q>0$ 时取 $s=(p x+q y)/(p+q)$。由 $u<h(s)+(y-s)^2/p$ 和两段平方相加，
$$
         v<h(s)-\frac{(x-s)^2}{q}\le h(x)+qL^2/4 .
$$
$q=0$ 时直接用 $s=x$ 得 $v<h(x)$。代入 (6) 得
$$
            0\le v-g(x)<b_\rho(x).
$$
故必在 $f(x)>0$ 的范围，$g$ 在此邻域恒为零。若 $q>0$，该点在 $B_\rho$ 所送的开片 $E_\rho$ 上。若 $q=0$，此处 $v=0$，在倾斜平面上取足够小的盘。盘的正侧位于开片，负侧严格在旧楔。由直缝去除，中心属于 $U_g\vee X_\rho$ 的局部可读区域，这里 $U_g=N(\Gamma_-(g))$。由整图传播，
$$
               N(\Gamma_-(h))\subset U_g\vee X_\rho .                \tag{7}
$$
两份图可以不同，两张开片始终相同。

反向只需一个趋于零的平移。令 $m=w/32$，$a=2m\rho^2$，$b=4m(1+L^2)\rho^2$，$\tau(q,x,v)=(q+a,x,v+b)$。若点在 $B_\rho\operatorname{dev} E_\rho$，则 $0<v<b_\rho(x)$，因在未推进的发展内取影子中的同横坐标点 $z=v_{\rm 原}$ 即可。由 $g(x)=0$，
$$
       q-a<0,\qquad v-b<h(x)+(q-a)L^2/4 .
$$
配方给此点属于 $\tau\Gamma_-(h)$。此外 $\Gamma_-(h)\subset \tau\Gamma_-(h)$。为核对最后包含，在原点 $(-p,y,u)$ 上，被减小的上界为 $\inf_s[h(s)+(y-s)^2/(p+a)]$。取一枚达到最小的 $s$，以 $s'=(a y+p s)/(p+a)$ 分成两段，得
$$
 \begin{aligned}
  u&< h(s')+(y-s')^2/p\\
   &\le h(s)+(y-s)^2/(p+a)+aL^2/4 .
 \end{aligned}
$$
这里用了 $L|s-s'|-(s-s')^2/a\le aL^2/4$。$b>aL^2/4$ 给严格余量，故仍在开内部。于是
$$
          U_g\vee X_\rho\subset N(\tau\Gamma_-(h)).
$$
平移的酉实现强趋于一，这正是 (4) 第一行。

## 费用落在一只静止框内

在原标记系，$\widehat M(D)\subset U_a$，而 $U_a\vee Y_a=A'\subset\widehat M(K)'$，因为两者都由与 $\{0\}\times K$ 类空的开区生成。对 $X_*$ 取 $r=8w,d=2w$，由[有限半框 (1)](frame.md#矩形的两端)得
$$
                         c(U_a,A';X_*)\le C\Lambda(8w).
$$
再把 $X_\rho$ 和两种旧楔一起用 $B_\rho^{-1}$ 送回。测试宽度不变，高度不超过 $\rho w/32$，背景成为 $\rho g_a$。由[两种背景的区间 (2)](frame.md#两种切口都在这一区间内)及几何对偶的协变性，对这同一批读数有
$$
        \sup_{\Phi:M_d\to X_\rho}
            |I(\Phi:U_1)-I(\Phi:U_2)|\le C\rho\Lambda(8w).
$$
此处 $d$ 遍历矩阵维数。于是 (4) 成立，(5) 得证。全部过程先定开口、背景和坐标，再送 $\rho$，没有对不同词的斜率或不同局部宽度要一致极限。

这个证明只用两份旧楔的对偶。若不先认定光面切口代数的几何来源，直接验证 (3)、(4) 第一行及 $U_a\vee Y_a\subset\widehat M(K)'$ 即可用同一论证，要求旧楔在原标记系和推进后的区间有[前页的包含](frame.md#两种切口都在这一区间内)。有号费用的可加性及用实际两臂拼出段的交换代数是另一步。
