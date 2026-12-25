# 在同点双弱接入臂上看一枚三荷

**研究推导，待复核。** 取三维最近邻铁磁球面、固定有限整数 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)及 W，先送热力学极限。取[两条臂都非空](live.md)的全部假设。特别地，$r\ll s$ 是可积二荷牛顿纪录，$sg_s/(rg_r)\to1$，$w$ 距原点正比 $s$，在内端磁窗的单位下
$$
   h\asymp b_s^2/b_r,\qquad
          \langle\bar z_w^2 z_f z_g\rangle/h\longrightarrow
                                  \textstyle\int f\int g .
$$
本页另用下文的**内向三荷纪录及档数**。记 $k_l=\langle z_0^3\bar z_{l e_1}^3\rangle$，$z=s^1+\mathrm i s^2$，$X=\sqrt2 s^1$，$Y=\sqrt2 s^2$。以下小写 $k_l$ 不是[直接系数](finite.md#结论)。

## 结论

以固定光滑非负磁窗 $F$ 为两臂的共同内端，按
$$
   d\pi=\frac2h d\Pi(w,F;w,F),\qquad
   M=\frac1{r^3\sqrt{k_r}}\sum_{x\in Q_r}
                             T_x^{(1)}\widetilde X_x
$$
读。$T_x^{(1)}$ 是第一臂在 $x$ 的实际总时间，用格点单位。$\widetilde X$ 是两臂以后的真实余图第一轴，未乘磁单位。对某个支在严格正卦限紧集的 $F$（可取两个相离小盒的和），
$$
 \boxed{\qquad
       \limsup_r\int M^2\,d\pi<\infty,\qquad
       \liminf_r\int M\widetilde X_F\,d\pi>0 .
       \qquad}                                                       \tag{1}
$$
并且在第一式的二访展开中，距离至多 $\epsilon r$ 的项对格距上极限只贡献 $O(\epsilon^\zeta)$，某个 $\zeta>0$。还有真实的相对量
$$
 \boxed{\qquad
        \frac1{r^3}\sum_{x\in Q_r}
                 \langle\bar z_w^2 z_x^3\bar z_F\rangle
                                         \asymp h\sqrt{k_r}.
       \qquad}                                                       \tag{2}
$$
不论 $c_s/c_r\to0$ 或有正极限，都使用上式的同一分母。

给两臂分别用第一、第二色补开，记 $c$ 为第一色含 $w$ 的块，$u_c$ 为其磁质量。则
$$
                 \liminf_r\pi\{u_c(F)>\delta\}>0                     \tag{3}
$$
对某个 $\delta>0$ 成立。本页没有断言该块在每一份样本中都有非零磁质量。

## 内向三荷纪录及档数

设 $\delta_0=10^{-4}$。在二进档 $1\le l\le r$ 有一组好档 $\mathcal G$，含 $r$，满足下列条件。

* 除 $1$ 外，好档的最小值趋于无穷。任一好档列皆为共同常数的可积二荷牛顿纪录，有[三荷的分离取等](../replica/transverse.md#结论)，有共同常数的三荷向内界
  $k_p\lesssim k_l(l/p)^{3+1/8}$，$1\le p\le l$。只在好档 $l$ 要求这些条件。
* 在好档 $l>1$ 要求 $\sqrt{l g_l/(r g_r)}\lesssim \xi_l$，其中 $\xi_l=(r/l)^{\delta_0}$。每个 $i\le j=\log_2 r$，区间 $(i,j]$ 中非好档数不超过 $\delta_0(j-i)$。在本项及下文的二访界中约定 $1$ 也为好档，并要求 $1/\sqrt{r g_r}\lesssim\xi_1$。

对于 $N=3,4$ 且磁盒和的上指数为二，在[频繁三荷纪录](../replica/frequent.md#结论)同一列 $J$ 上，$J/2\le j\le J$ 去掉 $o(J)$ 处即可满足上列附加条件。确实先用该页三荷部分的合格档，留下固定向内倍率所需的条件，再由[不交段计数](../summable/record.md#从普通磁振幅到宽纪录)删掉坏档回看比例过大的点。对该页递减的 $M_i$，同样以 $\log_2(M_i/M_{i+1})$ 为权再作一次不交段计数，要求 $\log_2(M_i/M_j)\le2\delta_0(j-i)$。总权为 $o(J)$，在好档 $l g_l\asymp M_{\log_2 l}$，故满足第二条。这里始终还要另选匹配的外端 $s$。对一般 $N$，本页只使用所列的额外假设，不作选档断言。

## 标号、窗和单位

采用按[共纵轴零方向](visible.md#结论)标号的表
$$
   A_{ijk}^{P_1\cdots P_m}
       = \left\langle (a\cdot\mathbf S_w)^i
             (b\cdot\mathbf S_x)^j(c'\cdot\mathbf S_y)^k
                   \prod_{\nu=1}^m (v_\nu\cdot\mathbf S_{P_\nu})
                                                 \right\rangle .
$$
$\mathbf S=\sqrt2 s$。$a,b,c'$ 两两不同，$v_\nu$ 在用到的地方另选。所有不同方向之间的双线性内积有固定正底。每个位置没有自配，每份指定接法的权非负，因此若只是上界，各有编号的普通窗都可以另选与其余方向不同的新零方向。要排除某些配对时则特意用相同方向。相同字母作位置窗及颜色时，下文均明说哪项要求同色。用[任意标号移表 (3)](charge.md#任意标号同时换表)，每次都冻结写明的共有标签，四个活动标签时直接用平方后的三项上界。相同窗仍可编号使用。

对好档 $l$ 写
$$
 \begin{gathered}
     u_0=1,\quad u_1=\sqrt{g_l},\quad u_2=b_l,\quad u_3=\sqrt{k_l},
          \qquad W_l=V(w,0)/\sqrt{g_l},\qquad
                 h_l=h\,g_r/g_l ,\\
     V(w,0)=\langle\bar z_w z_0\rangle,\qquad
       \epsilon=\epsilon_{l,d}=\sqrt{g_d/g_l}
                      \lesssim\sqrt{l/d}\quad (l\le d,\ d\in\mathcal G) .
 \end{gathered}
$$
最后式由[普通轴值比较](../../continuity/prediction.md#逐点的尺度比较)。$h_l$ 仅为上界单位，未假设 $l g_l$ 匹配 $s g_s$。由[二荷比界 (1)](../twoplane/regular.md#结论)及[三点上界 (2)](joint.md#内盒三点的统一上界)，在固定倍 $r$ 盒内有
$$
      K(w,x)=\langle\bar z_w^2 z_x^2\rangle\lesssim h_l b_l,\qquad
                 \langle\bar z_w^2 z_x z_y\rangle\lesssim h_l g_l .
                                                                    \tag{4}
$$
对 $l=1$ 可把各 $u_j$ 当作常数。

固定充分大的 $D$。以 $P_{l,z}$ 表两枚非负光滑窗的和，各枚总质量可比 $1/\sqrt{g_l}$，其母窗分别支在
$$
                   z+[20l,40l]^3,\qquad z+[D r,2D r]^3 .
$$
即分别把高度有界的固定光滑母窗按 $l^{-3}/\sqrt{g_l}$ 及 $(D r)^{-3}/\sqrt{g_l}$ 取格点值。取两份包络，窄者支在
$z+[26l,34l]^3,z+[1.3 D r,1.7 D r]^3$，各自内部一座开盒上有正底。宽者记 $P_{l,z}^+$，盖住窄者在中心位移至多 $3l$ 后的全部窗。需要时允许固定放宽以上内距。最终 $F$ 取 $P_{r,0}^+$。

以下 $x,y\in Q_r$，距离在 $(l/2,l]$，若 $l=1$ 亦允许同点。记 $H=P_{l,x}$。对于 $d\ge l$，$U,V$ 各是一份 $P_{d,z}^+$，其中 $|z-x|\vee |z-y|\le 2d$，这里 $V$ 不带括号时表示位置窗。也允许把 $U,V,H$ 中任意一份换成其中的一个分窗作上界。

## 一根外腿和两个分母

以下是估计中用到的粗界，$0\le j,k\le3$。记 $P$ 是 $H,U,V$ 的某个子表，每个字母至多一次。有
$$
 \begin{aligned}
 A_{1jk}^P&\lesssim \xi_l W_d u_j u_k,
             & A_{1jk}^{H},\ A_{1jk}&\lesssim \xi_l W_l u_j u_k,\\
 A_{0jk}^{U}&\lesssim \xi_l \epsilon u_j u_k,
             & A_{0jk}^{HU}&\lesssim u_j u_k .                       \tag{5}
 \end{aligned}
$$
有 $W_d$ 的第一式也可给同一 $d$ 的窗重复固定次。第二式的 $H$ 若重复亦同。没有 $x$ 或没有 $y$ 时，保留另一枚点的单位。

说明所用反射范数。取 $x,y$ 处的标签作 $B$，另附固定个数的普通窗，所有窗都在上述正卦限的分盒上。取距 $x$ 为所有所用分盒最大半径 $t$ 充分大固定倍数的六张坐标面。各面反射范数至多
$$
                           C u_j u_k\prod_P \sqrt{g_{t_P}/g_{l_P}} ,
$$
其中 $t_P=l_P$ 或 $Dr$ 是分窗的实际半径，$l_P=l$ 或 $d$ 是分窗的质量单位，未附普通窗时取 $t=l$。普通窗的各固定磁矩给出所写乘积。具体地，取一张横向坐标面，在距 $x$ 约 $5l$ 处分开所有普通窗及其镜像与 $B$ 及其镜像。在反射 Cauchy 的后者一边，需估计 $B$ 在两张正交镜面上形成的矩形。用[三荷两访 (5)–(6)](cubic.md#一枚远腿的中间尺度)的取面及缩边证明即可。这里 $t$ 可以远大于 $l$，第二张面的间隙只需 $\gtrsim l$，其中面对角分割仍在第一张远镜面所用的平面内完成。
将含普通窗的奇数词传至 $s$ 级远镜，额外付 $C\sqrt{t/s}\sqrt{g_s}$。若 $t=Dr$，用一枚该分窗质量中的 $\sqrt{g_{Dr}/g_{l_P}}$ 抵消，即至多 $C W_{l_P}$。若 $t=l,d$ 则至多 $C\xi_t W_t$。这给 (5) 第一行。第三式在 $d\gg l$ 时将奇数词 $B$ 从 $l$ 级传向 $d$ 级，增益 $\sqrt{l/d}\lesssim \xi_l\epsilon$。若 $d$ 可比 $l$ 则直接反射。第四式用上列反射范数控制均值即够。特别若普通窗 $J$ 支在 $Dr$ 级而总质量为 $1/\sqrt{g_l}$，与 $l$ 级本地词 $B'$（可含 $l$ 级分窗）相乘，有
$$
          |\langle B' z_J\rangle|\lesssim
                 u_j u_k \sqrt{l/(Dr)}\sqrt{g_{Dr}/g_l}.
                                                                    \tag{6}
$$
本式和下段中，$D$ 的常数不随所取的大固定 $D$ 增长，因先送格距，对每个固定 $D$ 都有 $g_{Dr}/g_r\to1/D$。奇数词的传播用[六面传播](../../continuity/prediction.md#结论)。

这里列出稍后用到的下界。给 $H$ 取不同于 $a,b,c'$ 的另一零方向，
$$
      A_{011}\gtrsim g_l,\quad A_{022}\gtrsim b_l^2,\quad
      A_{111}^H\gtrsim W_l g_l,\quad
      A_{122}^H\gtrsim W_l b_l^2,\quad
      A_{120}^H\gtrsim W_l b_l .
                                                                    \tag{7}
$$
前两项由好档的分离核即可。有界距离（$l=1$）用固定近路。最后一项只用 $H$ 的本地分窗 $H_0$。用[一访矩阵](../traceaxis/active.md#一访的矩阵)
$$
  U_x(p,q)=\frac{\langle z_x^2\bar z_p\bar z_q\rangle}
                              {2V(x,p)V(x,q)}=1-(e_p,e_q)
$$
及 $\|e_p\|\le1$，有 $2U_x(w,H_0)\ge U_x(H_0,H_0)$。后者至少 $c b_l/g_l$，由分离二荷的单点投影。$V(x,w)\asymp V(0,w)$ 和 $V(x,H_0)\asymp\sqrt{g_l}$ 即给末项。

为证中间两项，先取共轭平面标签。写 $J$ 为 $H$ 的 $Dr$ 级分窗，令 $B_n=\langle z_x^n\bar z_y^n\rangle$、
$D_n=\langle z_w z_x^n\bar z_y^n \bar z_J\rangle$。则 $D_0\gtrsim W_l$，
$$
   B_n D_{n-1}\lesssim D_n B_{n-1}
           +\langle z_x^n\bar z_y^{n-1}\bar z_J\rangle
                     \langle z_w z_x^{n-1}\bar z_y^n\rangle ,
                    \qquad n=1,2 .
$$
这是冻结 $x,y$ 各 $n-1$ 枚后的四标签式。由 (6) 及 (5) 前的原传播界，误差至多
$$
 C(u_n u_{n-1})^2
       \sqrt{l/(Dr)}\sqrt{g_{Dr}/g_l}\sqrt{l/s}\sqrt{g_s}
   \le \frac C D\, W_l (u_n u_{n-1})^2 .
$$
故 $D$ 充分大时逐次得 $D_n\gtrsim W_l u_n^2$。这些接法都包含在互异方向的表中，且有固定正颜色系数，这就证明了 (7)。

还需一枚与 $H$ 分开编号的 $J$，用与其它方向均不同的新零方向。有
$$
                        A_{121}^{HJ}\gtrsim W_l b_l\sqrt{g_l}.
                                                                    \tag{7a}
$$
在上述 $n=2$ 的 $B_2,D_2$ 中把一枚 $y$ 换成本地分窗 $H_0$，保留 $B_1,D_1$ 不变。此时 $B_2\gtrsim b_l\sqrt{g_l}$，因为 $2U_x(y,H_0)\ge U_x(H_0,H_0)$。同一四标签式的误差至多
$C W_l b_l g_l^{3/2}/D$，仍由 (6) 和原传播界，故得 (7a)。

## 一次混合量和直接项的交换

给定任一 $l$ 级窗 $P=P_{l,z}^+$，$|z-x|\le 2l$。取三个互异的共纵零方向 $a,b,e$，令 $a_w=a\cdot\mathbf S_w,\ b_x=b\cdot\mathbf S_x,\ e_P=e\cdot\mathbf S_P$。有
$$
 \begin{aligned}
   \langle a_w b_x^3 e^{t e_P}\rangle
                       &= C t^2+D' t^4,\\
   \langle a_w^2 b_x^3 e^{t e_P}\rangle
                       &= L t+M' t^3+P' t^5 .
 \end{aligned}
$$
系数非负，每个幂次只含一种各位置之间的配对数，因为零方向不自配。由[共纵轴稳定性](../insert/phase.md)加一枚外标签，第二式除第一式在右半平面实部非负。于 $t=\mathrm i\sqrt{C/D'}$ 的留数非负，故
$$
                           L D'\le M' C .                           \tag{8}
$$
事实上还可保留 $P'C^2/D'$ 于左边。全式可先在有限图证明，再取热力学极限。$C,D'>0$ 由连通性。

有 $C\lesssim \xi_l W_l u_3$，由 (5)。同时
$$
                              D'\gtrsim W_l u_3 .
$$
为证，把 (7) 后的 $y$ 标签换为 $P$ 的本地分窗，把 $J$ 换为 $P$ 的 $Dr$ 级分窗，仍在共轭平面。此时
$B_n\asymp u_n$ 对 $n=1,2,3$ 成立，因好档的三荷磁投影。
在 $l=1$ 用固定域的正配对。相同四标签误差至多 $C W_l u_n u_{n-1}/D$，由 (6) 及本地词的传播。于是 $D_3\gtrsim W_l u_3$，该表的所有接法都在 $D'$ 内出现。

用 $\Pi(ij,\ldots)$ 表各个有编号点对按该接法所取的无色质量。这里
$$
 L\asymp \langle\bar z_w^2 z_x^3\bar z_P\rangle,\qquad
 M'\asymp \Pi(wP,wx,xP,xP).
$$
还有
$$
 \begin{aligned}
 K(w,x)\langle\bar z_w z_x^3\bar z_P^2\rangle
      \le 4 \langle\bar z_w z_x^2\bar z_P\rangle
                    \langle\bar z_w^2 z_x^3\bar z_P\rangle .
 \end{aligned}                                                       \tag{9}
$$
确实在左边冻结 $\bar z_w z_x^2$，移动第一表中另一枚 $\bar z_w$，伙伴只能是第二表的两枚 $\bar z_P$ 之一。特别在 $l=r$，单外腿的三荷取等由[单远端三荷式 (4)](../replica/majorization.md#一根远磁腿)给出，故 $C\gtrsim W_r u_3$。若 $x$ 在 $Q_r$ 中变化，本地窗的中心仍与 $x$ 保持三坐标正间隙，可用一枚共同的小包络下界后平移。由 $K(w,x)\asymp h b_r$、(5)、(8)、(9) 得
$$
                         L,\ M'\gtrsim h\sqrt{k_r}
                                        \qquad(l=r).                \tag{10}
$$
定义
$$
       B_l(x)=\frac{\langle\bar z_w^2 z_x^3\bar z_{P^+_{l,x}}\rangle}
                            {h_l\sqrt{k_l}} .
$$
以 $\mathcal C_l$ 为边长 $l$ 的格点胞与 $Q_r$ 的交，给每胞取一枚 $P$ 同时盖住其中各 $P^+_{l,x}$。可把宽窗的支撑放大到 $[16l,44l]^3$ 和 $[0.9 Dr,2.1 Dr]^3$，仍在适用范围，(5)–(10) 照旧。$l=r$ 时可把整个 $Q_r$ 当作一个胞，或取一枚还盖住 $F$ 的大窗。按 (8)，每个胞中有
$$
           B_l(x)\lesssim \xi_l\,
                    \frac{\Pi(wP,wx,xP,xP)}{h_l\sqrt{k_l}} .
                                                                    \tag{11}
$$

## 二访的短距收益

记 $U,V$ 如 (5)，在本节给 $U$ 用方向 $a$，$V$ 用与 $a,b,c'$ 均不同的方向。非负量
$$
 J(x,y;U,V)=\int T_x^{(1)} T_y^{(1)}
                        V_q(x,y)\,d\Pi(w,U;w,V)
$$
中的 $V_q(x,y)=\langle\widetilde X_x\widetilde X_y\rangle_q$ 为两臂以后的余图二点。断言
$$
   \boxed{\quad
       J(x,y;U,V)\lesssim
        \xi_l^{12} h_d k_l\sqrt{l/d}
                                  \big[1+B_l(x)+B_l(y)\big] .
         \quad}                                                     \tag{12}
$$
事实上将第一臂按两次时间切开，按次序得
$\Pi(wV,wx,xy,xy,yU)$ 及交换 $x,y$ 后的一项，参见[一次切开](../replica/smoothing.md#两枚三荷)。即使 $x=y$ 也保留两份次序和标号。两项都在 $A_{233}^{UV}$ 中出现，配色系数有正下界。

先列所需的三种界。将 $A_{ijk}$ 除以 $u_j u_k$，并在 $i=1$ 时再除 $W_l$、$i=2$ 时再除 $h_l$，所得记为 $\widehat A$。每次交换，若一处次数为 $j,j'$，用在下文的换表都只会保留或互换这两个数，所以单位抵消。对 $P=U,V$ 写
$$
                         e_U=\epsilon,\qquad e_V=1/\epsilon .
$$
则
$$
 \begin{array}{ll}
 \widehat A_{1nn}^{P}\lesssim \xi_l^3 e_P
                                       &(1\le n\le3),\\
 \widehat A_{222},\ \widehat A_{221}^{H}\lesssim\xi_l^3,\qquad
   \widehat A_{222}^{HP}\lesssim \xi_l^5 e_P ,\\
 \widehat A_{232}^{H}
                        \lesssim \xi_l^6(1+B_l(x)).
 \end{array}                                                        \tag{13}
$$
可同时交换 $x,y$，仍用 $H=P_{l,x}$ 的窄窗。因 $|x-y|\le l$，该窗也被 $P_{l,y}^+$ 盖住。(5)、(7) 的常数不变。

第一行对 $V$ 直接用 (5)。对 $U$，在 $A_{1nn}^{U}$ 与 $A_{0,n-1,n-1}$ 间冻结两处各 $n-1$ 枚。移动 $w$，伙伴 $U,x,y$ 依次给
$$
  \widehat A_{0nn}\widehat A_{1,n-1,n-1}^{U},
  \qquad
  \widehat A_{0,n-1,n}^{U}\widehat A_{1,n,n-1},
  \qquad
  \widehat A_{0,n,n-1}^{U}\widehat A_{1,n-1,n} .
$$
第一项从 $n=1$ 的 $\widehat A_{100}^{U}=0$ 递推，另两项由 (5) 付 $C\xi_l^2\epsilon$，分母用 (7)，第一行即证。

为核对第二行，在下列各次交换中先写出用到的两表，再写须移动的标号。冻结两表共同的全部标号。

* $A_{221}^{H}$ 与 $A_{110}$，移动 $w$。它的伙伴为 $x,y,H$。第二表分别得到 $A_{220},A_{211},A_{210}^H$，除单位后由 (4) 有界，第一表用 (5)。分母 $\widehat A_{110}\gtrsim1$。同样的界适用于 $A_{212}^H$。
* $A_{222}$ 与 $A_{111}^H$，移动 $w$。伙伴为 $x,y$ 时用上项和 (5)，为 $H$ 时用 $A_{211}$ 及 $A_{122}^H$。分母用 (7)。
* $A_{211}^{PH}$ 与 $A_{110}$，移动 $w$。伙伴 $y,H$ 给出 $\widehat A_{110}^{PH}\widehat A_{211}$ 及 $\widehat A_{111}^P\widehat A_{210}^H$。前一项的普通四腿由普通配对付 $C e_P$。具体地，$w$ 不能接 $U$，而 $U$ 到 $x,H$ 的二点分别至多为 $C\epsilon\sqrt{g_l},C\epsilon$，由 $d$ 档的普通磁核及窗积分即得。对 $V$ 则还可由 $w$ 接 $V$，至多付 $W_d=W_l/\epsilon$。若伙伴为 $P$，得到 $\widehat A_{111}^H\widehat A_{210}^P$。第二因子在 $P=U$ 时为零，因两根 $w$ 不能接 $U$，在 $P=V$ 时由 (4) 至多为 $C/\epsilon$。
  故此小项除单位后至多为 $C\xi_l^3 e_P$。
* $A_{112}^{PH}$ 与 $A_{011}$，移动 $P$。所得三项分别为
  $$
    \widehat A_{012}^H\widehat A_{111}^P,\qquad
    \widehat A_{111}^H\widehat A_{012}^P,\qquad
    \widehat A_{112}\widehat A_{011}^{PH}.
  $$
  末因子为普通四点，至多 $C\epsilon$，所以这次得到 $C\xi_l^3 e_P$，其中第一项用了第一行证明中的 $n=1$ 的 $\xi_l^2 e_P$ 版本。
* $A_{222}^{HP}$ 与 $A_{111}^H$，移动 $w$。伙伴为 $P$ 时得 $\widehat A_{122}^H\widehat A_{211}^{PH}$，为 $x,y$ 时得 $\widehat A_{112}^{PH}\widehat A_{221}^H$ 及互换项。上面前一小项已给 $\widehat A_{221}^H\lesssim\xi_l$，故 (13) 第二行成立。

第三行使用 (7a) 的额外分窗 $J$。以下 $J$ 作上标时只代表此窗。把 $J$ 当作 $d=l$ 的 $V$ 分窗，第二行已给
$\widehat A_{222}^{HJ}\lesssim \xi_l^5$。由 $A_{220}^{HJ}$ 与 $A_{110}$ 移动 $w$，其伙伴只能为 $x,H,J$，用 (4)、(5) 给出
$\widehat A_{220}^{HJ}\lesssim \xi_l$。

先在 $A_{231}^{HJ}$ 与 $A_{120}^H$ 间移动 $w$，由 (7) 得
$$
 \widehat A_{231}^{HJ}\lesssim
      \widehat A_{121}^{HJ}\widehat A_{230}^H
       +\widehat A_{130}^{HJ}\widehat A_{221}^H
       +\widehat A_{131}^H\widehat A_{220}^{HJ}
                      \lesssim \xi_l^2(1+B_l(x)).
$$
其中 $\widehat A_{230}^H\lesssim B_l(x)$，因为 $x$ 的三枚腿必须恰接 $w,w,H$。再取 $A_{232}^H$ 与 $A_{121}^{HJ}$，移动 $w$，由 (7a) 得
$$
 \widehat A_{232}^H\lesssim
       \widehat A_{122}^H\widehat A_{231}^{HJ}
       +\widehat A_{131}^H\widehat A_{222}^{HJ}
       +\widehat A_{132}^{HJ}\widehat A_{221}^H .
$$
由 (5) 得到第三行。这里第二表要先冻结一枚 $y$，否则拆开两枚 $y$ 会损失 $g_l/b_l$。

现在用 $A_{233}^{UV}$ 与 $A_{122}^H$，冻结共同的五枚真标签，移动 $w$。由 (7) 得
$$
 \begin{aligned}
  \widehat A_{233}^{UV}\lesssim{}&
        \widehat A_{133}^{UVH}\widehat A_{222}
       +\widehat A_{123}^{UV}\widehat A_{232}^H
       +\widehat A_{132}^{UV}\widehat A_{223}^H \\
       &+\widehat A_{133}^{U}\widehat A_{222}^{HV}
        +\widehat A_{133}^{V}\widehat A_{222}^{HU} .
 \end{aligned}
$$
前三项的第一因子由 (5) 付 $C\xi_l/\epsilon$，末两项的 $e_U e_V=1$。因此 (13) 及 $h_l=\epsilon^2 h_d$ 给出 (12)。在全过程中只给 $U$ 指定与 $w$ 同向。若允许两枚内磁端都接 $w$，最后两项可能同时付 $1/\epsilon^2$，就没有所需的短距收益。

## 各内档同时估计

写
$$
   R_l=\frac1{|Q_r|}\sum_{x\in Q_r} B_l(x),\qquad
                 R_*=\max_{l\in\mathcal G}
                                   (l/r)^{1/8}(1+R_l) .
$$
这里 $1$ 总列入 $\mathcal G$，有限尺度先作此最大值。对好档 $d$ 的各胞 $C\in\mathcal C_d$，取 (11) 中的一枚共同 $P=P_C$，写
$$
 \begin{aligned}
      d\pi_C&=\frac2{h_d}d\Pi(w,P;w,P),\\
      M_C&=\frac1{d^3\sqrt{k_d}}\sum_{x\in C}
                                         T_x^{(1)}\widetilde X_x .
 \end{aligned}
$$
有
$$
                  \int \widetilde X_P^2\,d\pi_C\lesssim 1 .
                                                                    \tag{14}
$$
确实余图加一条 $P,P$ 桥所得的无色质量可由
$\langle a_w^2 X_P^4\rangle$ 的正配对控制，$X$ 是共纵轴。与 $\langle a_w X_P\rangle$ 配表，冻结两枚共有标签，移动一枚 $w$，只剩
$\langle a_w^2 X_P^2\rangle \langle a_w X_P^3\rangle$ 的固定倍数。前者由 (4) 至多 $C h_d$，后者由普通配对至多 $C W_d$，原分母至少 $c W_d$。

令
$$
        S_d(L)=\sum_{C\in\mathcal C_d}
                      \sum_{x,y\in C,\ |x-y|_\infty\le L}
                                      J(x,y;P_C,P_C) .
$$
若每胞最大距离为 $d$，则
$$
 \frac{S_d(d)}{|Q_r|d^3 h_d k_d}
                               \lesssim R_* (r/d)^{1/6} .            \tag{15}
$$
在好档 $l\le d$ 用 (12) 对距离在 $(l/2,l]$ 的点对求和，$l=1$ 包括对角项。每个 $x$ 的伙伴至多 $C l^3$ 个，除以左边分母后得到
$$
    C\,\xi_l^{12} (l/d)^{3/8} (1+R_l)
        \le C R_* (l/d)^{3/8}(r/l)^{1/8+12\delta_0} .
$$
这里用 $k_l/k_d\lesssim(d/l)^{3+1/8}$。在坏档 $l$，用[二访平方的胞间 Cauchy](cubic.md#任意分量在坏档直接求和)，各 $C$ 内部分别有
$S_d(l)\le 7^3 S_d(l/2)$，因每个给定两臂后的矩阵
$\operatorname{diag}(T^{(1)}) V_q \operatorname{diag}(T^{(1)})$
逐项非负且半正定。
由较大坏档引入的乘数至多 $(r/l)^{\delta_0\log_2 343}$，几何求和即得 (15)。同一论证若 $d=r$ 且用 $S_r(L)$，$L\le r$，可在右边多留 $(L/r)^{1/5}$。用整盒 $Q_r$ 为胞时最大距离可为 $2r$。距离属于 $(r,2r]$ 的部分直接由一次 $S_r(2r)\le343 S_r(r)$ 控制，无须把 $2r$ 列入好档。此时 (12) 所用 $P_C$ 的中心到两端仍在 $2r$ 内。

按[实际时间切口](../replica/smoothing.md#一枚三荷和一枚二荷)，有
$$
      \int M_C\widetilde X_P\,d\pi_C
                =\frac2{d^3 h_d \sqrt{k_d}}\sum_{x\in C}
                                        \Pi(wP,wx,xP,xP).
$$
因此按 (11) 和 Cauchy，
$$
 \begin{aligned}
    R_d^2
     &\lesssim \xi_d^2\,\frac{d^3}{|Q_r|}
                           \sum_{C\in\mathcal C_d}\int M_C^2\,d\pi_C\\
     &\lesssim \xi_d^2 R_* (r/d)^{1/6}.
 \end{aligned}
$$
第一行用 (14) 及胞数 $O(|Q_r|/d^3)$。第二行直接由 (15)，这里虽把胞截在 $Q_r$ 内，分母仍用 $d^3$。乘以 $(d/r)^{1/4}$ 后取最大值，因 $1/6+2\delta_0<1/4$，有 $R_*^2\lesssim 1+R_*$，故 $R_*\lesssim1$。

在 $d=r$ 用固定 $F$ 和整盒 $Q_r$，(15) 同样给 (1) 前半及其短距结论。
用 (10) 的 $M'$ 及上面的切口等式得到后一半。用 (10) 的 $L$ 给出 (2) 下界，上界由相同固定 $F$ 的 (8) 再用 (1)、(14) 即得。

## 第一轴块必须有正概率留下磁质量

在 $\pi$ 中保留两臂、余图的开边及第一色的一套独立块符号。第一臂用第一色加回，第二臂用第二色加回。记余图第一轴各块为 $j$，其磁测度为 $\tilde u_j$，独立符号为 $\sigma_j$。则
$$
          \widetilde X_F=\sum_j \sigma_j\tilde u_j(F),\qquad
                   M=\sum_{j\ {\rm 被吸收}}\sigma_j m_j,
                     \qquad m_j\ge0 .
$$
确实 $m_j$ 只在第一臂到达的点上有贡献，所有这些点都已属 $c$；按[余图补开](../reconnect/join.md#给定路径后仍有一份余图开边)使用的同一组额外均匀数，吸收指示不读符号。故
$$
  \left(\int M\widetilde X_F\,d\pi\right)^2
          \le \int M^2\,d\pi\,
              \int\sum_{j\ {\rm 被吸收}}\tilde u_j(F)^2\,d\pi
          \le \int M^2\,d\pi\int u_c(F)^2\,d\pi .
$$
由 (1) 得到一致正的二阶下界。$u_c(F)$ 在 $\pi$ 下四阶有界，由[有号磁腿比较](upper.md#有号磁腿给正量上界)或直接按正符号项用 $\langle X_wY_w X_F^5 Y_F\rangle$ 上界。故 (3) 成立。实际上中间的被吸收块平方和本身也有同样的正概率下界。
