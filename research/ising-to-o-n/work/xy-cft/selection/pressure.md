# 用一段短弧管读出平静势的绝对值

**条件定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。采用[固定物理试验与平静列 (1)、(2)](../secant/collar.md#固定的物理试验)的全部条件，包括几何臂长的可和下界。该下界由[实际运动表](pulse.md#在-xy-中使用的表)及[短词递推 (8)](pulse.md#幂次下界和全时间窗)取得。设平静中心 $s_i$ 上的方差单位场律 $Y_{s_i}\to P$。则
$$
             \boxed{\qquad m_i=M_{k_i}(s_i)\longrightarrow m(P)
                            \quad\text{为有限实数}.\qquad}           \tag{1}
$$
在同一套试验中极限只由 $P$ 决定。没有用 $P$ 已经伸缩不动、磁网等于物理网或 W。尤其[同场平静端点](endpoint.md#三项条件与选择)的势差条件在这些输入下成立。

记 $\ell=\pi/8$，$r=e^{s_i+t}, R=\kappa r,d=R+r$。$t$ 的概率密度非负、$C_c^1$，$\kappa$ 的概率密度有界、紧支于 $(1/2,2)$，二者独立，均固定。沿用[回路试验](../secant/loop.md#试验与结论)的 $F(\psi)=S(T_\psi)$ 和 $J,P_a$，其中 $T_\psi$ 为长角 $\psi$ 的圆弧的开 $r$ 邻域，中心轨道半径为 $d$。$h_D$ 是活动端圆盘的读数，$h_\psi(\theta)$ 为该处活动半圆上弧管的读数，$\theta$ 从内侧相切点量起。所有熵均取共同格胞和转角平均。写
$$
          j_i=\mathbb E_{\kappa,t}J(R,r),\qquad
          p_{i,a}=\mathbb E_{\kappa,t}P_a(R,r).
$$
[全角区间的结论 (3)](../secant/collar.md#固定的物理试验)已经给出
$$
      \omega(a):=\limsup_i|p_{i,a}-(j_i-2m_i)|
                             \longrightarrow0\qquad(a\downarrow0).
                                                                    \tag{2}
$$
下文不用证明每一只固定 $a$ 的内压都各自有唯一极限。先给两种短臂的内部读数，再在一只完整的半圆上作差。

## 固定正角上的直臂短接触

记 $I$ 为任一固定紧区间，$I_i=s_i+I$。用[直臂 (2)](../modular/sweep.md#直臂)的 $J_w$，它随相对臂长 $w$ 增大而增大，$J_0=0$。对每个 $a>0$ 有
$$
       \lim_{w\downarrow0}\limsup_i
           \int_{I_i}\int_a^{\pi/2} J_w(e^x,\theta)\,d\theta\,dx=0 .
                                                                    \tag{3}
$$
这里只取 $0<a<\pi/2$。该式保留原始量，没有除以包含整只圆盘导数的费用。

记 $\mathcal G_b(x)=G_b(e^x)$ 为[半径变分](../modular/fillet.md#公式)中的单半径量，$\mathcal U_b$ 为[单肩误差](../modular/solo.md#误差)。有
$$
 \begin{aligned}
      \lim_{w\downarrow0}\limsup_i
         \left|\int_{I_i}(F_w-X)(x)\,dx\right|&=0,\\
      \lim_{b\downarrow0}\limsup_i
       \left[\left|\int_{I_i}\mathcal G_b(x)\,dx\right|
                             +\int_{I_i}\mathcal U_{2b}(x)\,dx\right]&=0.
 \end{aligned}                                                       \tag{4}
$$
事实上对任意 $l_i\to\infty,\ l_i\le k_i$，由[较早的一张表 (4)](../secant/collar.md#任意较早的一张表)仍有[平静窗 (1)](../secant/quiet.md#窗口)。故对 $w=v_{l_i}$ 用该文 (6) 及其后的区间积分，对 $b/\epsilon_{l_i}$ 在固定正紧区间内用该文 (2)、(7)。若 (4) 任一式不成立，先取违反该式的一列固定参数趋零，再对每个参数取足够晚的 $i$，使参数所在的相邻两档指标都不超过 $k_i$。角度可直接用相邻档的固定比例，割线由凹性夹在两档之间，即与上述结论矛盾。

写 $Y^{>\eta}(x)=\int_\eta^{\pi/2}J_\infty(e^x,\theta)\,d\theta$。用[径向下界 (3)](../modular/angle.md#半径方向)取 $b=2\eta$，由 (4) 及 $X\lesssim1$ 得
$$
          \limsup_{\eta\downarrow0}\limsup_i
                    \int_{I_i}(Y^{>\eta}-X)\,dx\le0 .              \tag{5}
$$
对 $0<\eta<a$，逐半径有
$$
  \int_a^{\pi/2} J_w\,d\theta
      \le Y^{>\eta}
              -\frac1w\int_w^{2w}\int_\eta^{\pi/2}
                            (J_\infty-J_v)\,d\theta\,dv .
$$
将内角下界移到零时，多出的量至多 $2L_{\eta,2w}$，用[实际割线的硬截角 (8)](../secant/local.md#真实割线少掉的小角)。对固定 $0<w<1/2$，其在 $I_i$ 的积分一致为 $O_I(\eta^{1/32})$，因充分小的 $\eta$ 满足 $2w\ge\eta^{1/16}$。换完后的双积分除以 $w$ 正是 $2F_{2w}-F_w$。先送 $i$，再送 $\eta$，最后送 $w$，由 (4)、(5) 得 (3)。

## 固定内切点，整段改变活动圆的半径

对每个固定 $0<a<\pi/2$ 有
$$
   \boxed{\quad
    \lim_{h\downarrow0}\limsup_i
      \sup_{0<u\le2h}
       \mathbb E_{\kappa,t}\left[
            r^2\int_a^{\pi-a}\sin\theta\,(h_D-h_u(\theta))\,d\theta
                             \right]=0 .
   \quad}                                                           \tag{6}
$$
曲臂不直接包含在同半径的直臂内。以下将它多出的一片放在一段静止直边外面，然后才改变半径。

在逆格距 $N=e^{s_i}$ 的物理单位中令 $\rho=r/N$，$D_0=d/N=(1+\kappa)\rho$，取固定 $0<\rho_-<\rho<\rho_+$ 覆盖 $t$ 的支撑。将内切点放在原点，当前圆心为 $(0,-\rho)$，前进方向为正水平。弧管由半径 $\rho$、圆心如下的盘组成，
$$
       (-l,-\rho+b),\qquad
       l=D_0\sin v,\qquad b=D_0(1-\cos v),\qquad 0\le v\le u .
$$
取充分大的固定 $K$ 和充分小的 $h$，用 $A_\rho$ 表圆盘向左平移一段 $2Kh$ 扫过的直管。存在固定 $C$ 使物理弧管包含于
$$
       A_\rho\cup W,\qquad
       W=\{(x,y):-Kh<x<0,\ 0<y<Cx^2\}.                              \tag{7}
$$
取舍边界不影响积分。$K,C$ 只依赖半径及比例的固定范围。尤其 $W$ 和直段长度均与正在改变的 $\rho$ 无关。

验证 (7)。有 $l^2+b^2=2D_0 b$，$b\le C_1h^2$，$l\le C_1h$。若在上列某一盘内且 $x\ge0$，到当前圆心的平方距离与到移动圆心的平方距离之差为
$$
            -2xl-l^2-b^2+2b(y+\rho)\le0 ,
$$
因为 $y\le b$ 且 $\rho+b<D_0$。若 $-2Kh\le x\le0$，则 $-2\rho<y\le0$ 的部分在直管内。若 $y>0$，则
$$
             (x+l)^2\le 2\rho b-b^2\le(\rho/D_0)l^2 .
$$
$\rho/D_0$ 一致小于一，故 $|x|\gtrsim l$，也有 $|x|\lesssim l$，所以 $y\le b\lesssim x^2$ 且 $|x|<Kh$。最后 $x<-2Kh$ 时，水平距离平方从 $(x+l)^2$ 降到 $(x+2Kh)^2$ 至少省下 $(2Kh-l)^2$，竖向距离平方至多增加 $2b(\rho+b)$。取 $K$ 足够大即可由直管的左端圆盘覆盖。

由反单调性，(6) 的差上盖为 $h_D-h(A_\rho)$ 加 $h(A_\rho)-h(A_\rho W)$，这里对各图按物理坐标乘 $N$ 后在同一前弧读数。第一项按正弦权积完正是[直臂](../modular/sweep.md#直臂)上相对臂长 $2Kh/\rho$ 的 $J$ 在 $[a,\pi/2]$ 上的积分，利用上下对称。用较大的 $2Kh/\rho_-$ 和 (3)，便得到所需小量。

第二项不用求边界在单个半径上的一致导数。$\rho$ 从 $\rho_-$ 变到 $\rho_+$ 时，$A_\rho$ 递增，因为每只盘都保持上切点不变，圆心以单位速度下降。$W$ 始终在直管外。前半圆的外法向速度正是 $1-\cos\theta$，在 $[a,\pi-a]$ 上有正下界。按格点进入次序展开，全部活动边给出的两份根增量之差非负。故
$$
 \begin{aligned}
 &\int_{\rho_-}^{\rho_+} N^2\rho
    \int_a^{\pi-a}(1-\cos\theta)
           [h(A_\rho)-h(A_\rho W)]\,d\theta\,d\rho\\
 &\qquad\le
   \big\langle I(W:A_{\rho_+}\setminus A_{\rho_-}\mid A_{\rho_-})
                                                     \big\rangle
     \lesssim h .
 \end{aligned}                                                       \tag{8}
$$
第一步对格胞平移积分，面积元是格步法向速度乘格步弧长。静止边无贡献，活动圆弧及下直边上并列穿越只排除零测放置，同[刚性移动](../modular/trapezoid.md#刚性移动)。$W$ 为固定附加条件，亦无运动项。

证明末步。将 $W$ 按 $l<-x<2l$ 二进分段，$l=2^{-j-1}Kh$。每段落在静止平边外高 $4Cl^2$ 的带内。把横段再分固定多个小段，在平边上各以自身中心取尺度为 $l$ 的充分小固定倍数的方框。框内 $A_{\rho_-},A_{\rho_+}$ 均为完整下半框，另一端的新增区都在框外。先前读过的 $W$ 格点若在框中，亦位于同阶的薄带。为保留平直余量，可将本次和此前相邻部分按下段的有序加入法一起估计。

具体地，将 $l$ 档从较远端向原点依次给定，框内已给定与本次活动的上沿是一段高度至多 $4Cl^2$ 的二次图，可能在该段的两端竖直截断。也可把每个小段分别由左向右加入。以小段为中央，框的两个余量中分别看到已加满的二次图和未改变的水平线，在 $x=-Kh$ 的首小段左余量也为水平线。小段取等长 $l/M$，$M$ 为充分大的固定整数，局部框的半宽参数取 $H=3l/(4M)$。框外框宽为 $4H$，余量只在相邻小段内部，邻段若在上一档则更长。该处相对厚度为 $O_M(l)$，两侧导数的模量为 $\omega(s)\lesssim_M ls$。故以固定 $\delta$ 使用[两端有光滑余量的薄带 (1)](../secant/rim.md#结论)，每个小段只付 $O_M(l)$。若首段靠固定端点，取 $M$ 足够大使整个框仍在直边之内。逐次用链式公式，按 $l$ 求和就得 (8)。在原点的一段可最后用单点熵乘面积，先在固定 $N$ 下送其宽度到零。这里无须在竖截线上的共同条件中挖去一条空隙。

$t$ 的密度有界，$dt=d\rho/\rho$，$r=N\rho$，故 (8) 正给第二项至多 $C_a h$。合计得 (6)，一致于所用的 $\kappa$ 及 $u$。

## 整个半圆读出的两端条件信息

固定 $0<h<\ell/4$，记
$$
       B_h(i)=16\,\mathbb E_{\kappa,t}
                \frac1h\int_h^{2h}du\int_{3\ell}^{4\ell}d\psi\,
                                      [F'(u)-F'(\psi)] .
$$
这里 $F$ 随 $i,\kappa,t$ 改变。对每个固定 $h$，
$$
                    B_h(i)\longrightarrow B_h(P)                   \tag{9}
$$
存在且有限，右侧只依赖磁聚点和试验。为此固定 $z=\psi-u$，置
$$
           \alpha=\max(h,3\ell-z),\qquad
           \beta=\min(2h,4\ell-z).
$$
在 $3\ell-2h\le z\le4\ell-h$ 上，内层沿同一差值积分恰为
$$
        F(\beta)-F(\alpha)-F(\beta+z)+F(\alpha+z) .
$$
这是在长角 $\alpha$ 的弧管两端分别加长 $\beta-\alpha,z$ 的条件互信息。两处新增区在基管两端的外侧，相隔正距。确实按圆心的极角，基管两端的法截线之间为完整环扇。两处新增在两根截线的各自外侧，半径至少为 $R$，极角间距至少为 $\alpha\ge h$，从另一侧绕行也留有固定余量。基管和单端加长后的形状均为有限段直线或圆弧的正则边界。在基管中段取一条径向截线，按[两处有限变化 (1)](../cofinal/cut.md#两处有限变化)得相应的极限。$\beta=\alpha$ 时直接取零。固定 $h$ 后，截线与两端有统一余量，沿用[回路的支配上盖](../secant/collar.md#同场端点)即可对紧标签集及 $z$ 积分。具体地，固定一只足够窄的缝，四个普通读数由[正距曲边极限](../cofinal/arc.md#结论)有共同上界。缝的两份测后费用只需固定正距的矩形分离，未测端片只需固定框内的光滑余量。由此证明 (9)。这种沿差值的积分没有通过极限去读单个半径或单个角上的熵导数。

## 两种截角次序

按[回路的整圆帽导数](../secant/loop.md#环的精确分割)，
$$
         F'(u)-F'(\psi)
              =dr\int_0^\pi \sin\theta\,
                               [h_u(\theta)-h_\psi(\theta)]\,d\theta .
$$
将活动端圆盘对齐，$T_u\subset T_\psi$，故被积量非负。只留 $a\le\theta\le\pi-a$，用 $h_u=h_D-(h_D-h_u)$ 及 (6)，得到
$$
       \lim_{h\downarrow0}\limsup_i [p_{i,a}-B_h(i)]_+=0
                                  \qquad(a>0\text{ 固定}).            \tag{10}
$$
另一方向取 $0<a'<c h$。在两个相切点各取局部双弧的开角 $b=c_1 h$，其中 $c_1$ 为充分小固定常数。由[回路的两处接点 (3)](../secant/loop.md#两处接点的局部读数)，
$$
                         B_h(i)\le p_{i,a'}+C a'/h .               \tag{11}
$$
事实上中央段只用 $h_u\le h_D$。在端段，$h_\psi,h_u$ 都可换为同一联合双肩的读数，各付一次 (3) 的代价。所引证明对 $T_u$ 也有完全相同的常数。它只在接点半径 $c b r$ 内使用图形和对齐的两弧，所需的同向或反向第二段长为 $O(b r)$。这里 $u\ge h$，两根截线间的环扇内两侧均长至少 $c h r$，另一端帽到该接点也至少有此距离。取 $c_1$ 小便保留整个局部框。其余证明只用 $R/r$ 的紧比、两半径平均以及固定切点和切向的双弧换元，均不改。也可在该证明中直接用 $h_u$ 与 $h_\psi$ 这两份相合图，舍去共同的双肩读数。

令 $L_i=j_i-2m_i$。固定 $h$，由 (11)、(2) 有
$$
                  \limsup_i[B_h(i)-L_i]\le\omega(a')+C a'/h .
$$
送 $a'\downarrow0$，右边趋零。另由 (10)、(2)，
$$
         \limsup_{h\downarrow0}\limsup_i[L_i-B_h(i)]
                                              \le\omega(a).
$$
此处 $a$ 在送 $h$ 时保持固定，随后再送 $a\downarrow0$。所以
$$
                 \lim_{h\downarrow0}\limsup_i
                          |j_i-2m_i-B_h(i)|=0 .
$$
[回路项的极限](../secant/collar.md#同场端点)给 $j_i\to j(P)$，再用 (9) 即得 (1)，且
$$
              m(P)=\frac12\left[j(P)-\lim_{h\downarrow0} B_h(P)\right].
$$
右边的极限存在且有限，因为对两只小的固定 $h$，取同一列 $i$ 比较，所得差一致趋零。本页只比较同一套标签和取样的平静端点，未将任意格距的角势或某个未平滑半径上的绝对盘熵识别为磁场量。

## 只假设内在初斜率局部可积

不加平静性或运动表。取任意 $Y_{s_i}\to P$，设
$$
      \alpha(t)=e'_{S_tP}(0+),\qquad X_P(t)=Z_{S_tP}(2),
$$
其中 $e$ 取[磁聚点上的原格直臂 (7)](contact.md#同一磁聚点的有限臂)，$Z$ 取[磁矩形率](../comparison/tilted.md#条带率由磁聚点决定)。若 $\alpha\in L^1_{\rm loc}(\mathbb R)$，则本页的 (3)、(6) 和 (9) 仍成立。还有对每个固定紧区间 $I$，
$$
 \boxed{\begin{aligned}
 \lim_{b\downarrow0}\limsup_i
    \left|\int_{I_i}Y^{>b}(x)\,dx-\int_I\alpha(t)\,dt\right|&=0,\\
 \lim_{b\downarrow0}\limsup_i
    \left|\int_{I_i}\mathcal G_b(x)\,dx-\int_I(\alpha-X_P)(t)\,dt\right|&=0 .
 \end{aligned}}                                                     \tag{12}
$$
任意固定 $v>0$ 时，$F_v(s_i+t)\to e_{S_tP}(v)/v$，$X(s_i+t)\to X_P(t)$，两者局部一致，直接用有界偏移下的场律换元及两项的连续极限。特别前一极限随 $v\downarrow0$ 单调趋于 $\alpha(t)$。

先以一个固定非负 $\psi\in C_c^1$ 测试，$\langle f\rangle_{s_i}=\int\psi(t)f(s_i+t)\,dt$。取 $b_j=\pi 2^{-j}$。由[不含整盘误差的反向比较 (3)](near.md#不含整盘增量误差的反向比较)，
$$
     \limsup_i\langle\mathcal G_{b_j}+X\rangle_{s_i}
                         \le\int\psi\alpha+C_\psi\sqrt{b_j}
$$
于每个充分大 $j$ 成立。这里可取 $v=b_j^8$。同时对充分大的固定 $j_0$，
$$
       \sum_{j=j_0}^n\langle\mathcal U_{2b_j}\rangle_{s_i}
                                  \lesssim_\psi 1+\log n             \tag{13}
$$
对一切 $i$ 成立。事实上在[单肩有号式 (1)](../modular/variation.md#单个开角)对原始函数分部积分，每项只付 $C_\psi b_j^{2/3}$，由[单位臂上界 (1)](contact.md#任一原格半径的短臂上界)。$V_*$ 一致有界，$\theta^{1/12}$ 项由[局部角幂 (7)](../secant/local.md#在一张固定表内吸收双臂误差)只付 $C_\psi b_j^{1/12-p}$，$p\le1/384$。远处项的权是 $2b_j/\theta$ 乘 $\theta\ge b_j/64$ 的指标，按 $j$ 求和至多为 $C\mathbf1_{\theta\ge b_n/64}$。故这部分由同一 (7) 至多付 $C_\psi(1+\log n)$。

对 $\lceil n/2\rceil\le j\le n$，用
$$
           Y^{>b_{\lceil n/2\rceil}/2}\le Y^{>b_j/2}
               \le \mathcal G_{b_j}+(1+b_j)X+4\mathcal U_{2b_j} .
$$
取这些 $j$ 的等权平均，先令 $i$ 再令 $n$ 趋无穷，(13) 给第一项极限的上界。由单调性涵盖全部 $b\downarrow0$。反向用 $Y^{>b}\ge F_v-L_{b,v}$，先固定 $v$，令 $i\to\infty,b\downarrow0$，再令 $v\downarrow0$，用同本页 (3) 的硬截角估计即可。这证明第一式的测试版本。

现在对任意单个 $b$，在 (13) 的证明中将远处项从固定小角 $\eta$ 切开。$\theta\ge\eta$ 时费用随 $b\downarrow0$ 消失，$\theta<\eta$ 时至多付 $128\langle Y^{>b/64}-Y^{>\eta}\rangle_{s_i}$。因此先送 $i$、再送 $b$、最后送 $\eta$，得到 $\lim_{b\downarrow0}\limsup_i\langle\mathcal U_{2b}\rangle_{s_i}=0$。于是径向下界给第二式的下界，反向比较先给 $b_j$ 上的上界，再用[径向角次序 (5)](../secant/slide.md#半径方向的次序)夹住其余角度。两式可改成区间积分，因为第一项非负，第二项加上 $(1+b)X+4\mathcal U_{2b}$ 后非负，且各极限对时间均无原子。用光滑上下逼近即可。此处允许先固定测试再取两层极限。

由 (12)，在 (3) 的证明中将正角读数和直臂极限共同的参照从 $X$ 改成 $\alpha$，所得零极限相同。(6) 只用 (3)，(9) 与平静性无关。故 (10)、(11) 也成立。特别 $B_h(P)$ 随 $h$ 减小而不减，允许上极限为正无穷。若 $B_0(P)=\lim_{h\downarrow0} B_h(P)$，则
$$
       \lim_{a\downarrow0}\liminf_i p_{i,a}
         =\lim_{a\downarrow0}\limsup_i p_{i,a}=B_0(P).
$$
事实上对固定 $h$，由 (11) 先送 $i$ 再送 $a'$ 得左端不小于 $B_h(P)$。对固定 $a$，由 (10) 先送 $i$ 再送 $h$ 得 $\limsup_i p_{i,a}\le B_0(P)$。这项极限不需要 (2)。要将它认成实际平静中心势值仍须前文的回路比较。
