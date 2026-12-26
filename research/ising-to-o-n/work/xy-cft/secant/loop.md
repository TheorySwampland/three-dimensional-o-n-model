# 用同号弧的割线消去回路两端的接触

**原格恒等式及条件极限，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。采用[共同转角和格胞平均](../modular/mean.md)。回路及 $J-P$ 取自 Ising II 的[回路恒等式](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/LoopEntropy.lean)和[活动圆帽的压强](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/LoopSweep.lean)。本页在 XY 原格上把两端读数分别换成异号力和同号力，再用[固定支线的滑动](slide.md)合并为一只双肩势。尚须比较不同真实格距上的压强积分。

## 试验与结论

取 $R=\kappa r$，$\kappa$ 在 $(1/2,2)$ 内任意固定紧区间，$d=R+r$，$X=R+2r$。对半径 $d$ 的圆上一段圆弧，令 $T$ 为圆弧的开 $r$ 邻域，包括两端的半圆。用 $T_\psi$ 表弧长角为 $\psi$ 的图形，$F(\psi)=S(T_\psi)$。记 $\ell=\pi/8$。取两段弧长角 $4\ell$、相差 $\pi$ 的 $T$ 为 $U,V$，两者之间是环 $\{R<|z|<X\}$ 剩下的两个缺口 $B,C$。令 $D_R$ 为内盘，$Z_X$ 为外盘的外部。先在纯化中读 $Z_X$，即用纯性写成有限片的熵。设
$$
 \begin{aligned}
       J_0&=I(U:V)+I(D_R:Z_X)-I(B:C\mid UV),\\
       J&=J_0-2\sum_{j=4}^{11}(12-j)
                     [2F(j\ell)-F((j-1)\ell)-F((j+1)\ell)].
 \end{aligned}
$$
所有信息均作同样的放置平均。令 $h_D$ 为活动端半径 $r$ 的盘的根增量，$h_\psi(\theta)$ 为同一活动半圆上的 $T_\psi$ 读数，从内盘一侧切点向外盘一侧量 $\theta\in(0,\pi)$。设
$$
       P_a(R,r)=16\int_{3\ell}^{4\ell}\frac d r
            \left[r^2\int_a^{\pi-a}\sin\theta\,
                            (h_D-h_\psi(\theta))\,d\theta\right]d\psi .
$$
$J$ 也记作 $J(R,r)$。$P_a\ge0$ 且随 $a$ 不增。

取[平静窗 (1)](quiet.md#窗口)的 $s_i,\epsilon_i,v_i,m_i$。固定 $0<\delta\le\delta_0$，$a_i=\delta\epsilon_i$，$r=e^{s_i+t}$。让 $\kappa$ 按上述紧区间上任一有界密度取平均，以 $\mathbb E_\kappa$ 表示。对每个固定紧区间 $I$，
$$
 \boxed{\qquad
   \limsup_i\ \sup_{u,v\in I}
    \left|\mathbb E_\kappa\int_u^v\left[J(R,r)-P_{a_i}(R,r)-2m_i\right]dt\right|
                            \lesssim_I\delta .
 \qquad}                                                            \tag{1}
$$
常数可依赖 $\kappa$ 的紧区间及密度上界，$\delta_0$ 只依该区间。也允许有界的 $C^1$ 时间权。$m_i$ 是取对数半径平滑后的**同一**角势读数，未假设盘熵的负部一致有界。

## 环的精确分割

各端帽的极角余量至多 $\arcsin(r/d)<\pi/4$，故所有角长至多 $12\ell$ 的上述弧管都不绕回接触。每个 $T$ 是中间完整环扇和两端半盘之并。两个短管连同任一缺口恰成一只长 $12\ell$ 的弧管，两缺口都补入恰成整环。故用纯性展开 $J_0$ 得
$$
         S(D_R)+S(D_X)=2[F(12\ell)-F(4\ell)]+J_0
                         =16[F(4\ell)-F(3\ell)]+J .
$$
末式按相邻差相消。每个二阶差本身是条件信息。在角长 $(j-1)\ell$ 的管的两端各加一段 $\ell$，新增部分不交，同时加入正好得到角长 $(j+1)\ell$ 的管。故由[物理区域的有隙条件信息](../cofinal/cut.md)，当 $r$ 是固定物理半径乘逆格距时，$J$ 在每个磁场列上有只由该场和物理尺寸决定的极限。缺口在切点处虽有尖端，重拼的管仍是两条圆弧加半圆的形状。内盘和外部的项用[整片外部](../cofinal/arc.md)的结论。

让一个端点沿圆增加角度。活动端半圆的法向速度为 $d\sin\theta$，其余边速度为零。按[进入格点](../modular/fillet.md#转平两端)取积分，$F$ 在所用角段绝对连续且
$$
     F'(\psi)=d r\int_0^\pi\sin\theta\,h_\psi(\theta)\,d\theta
\quad\text{几乎处处}.
$$
圆帽上的并列只排除零测的转角和平移。令 $g=Y-X(\cdot)$ 表[直臂总量减条带缺额](../modular/sweep.md#直臂)，区别于外半径 $X$。由 $2r^2h_D=rs_*+g(\log r)$，把两个端段分别记为
$$
 \begin{aligned}
       D_a^-(\psi)&=r^2\int_0^a \sin\theta(h_D-h_\psi(\theta))\,d\theta,\\
       D_a^+(\psi)&=r^2\int_0^a \sin\theta(h_D-h_\psi(\pi-\theta))\,d\theta .
 \end{aligned}
$$
用 $\mathbb E_\psi$ 表示在 $[3\ell,4\ell]$ 的均值。由于 $16\ell=2\pi$ 及 $R+X=2d$，
$$
 \boxed{\quad
    D_*(R)+D_*(X)
       =J-P_a+2\pi\frac d r
             [g(\log r)-\mathbb E_\psi(D_a^-+D_a^+)] .
 \quad}                                                             \tag{2}
$$

## 两处接点的局部读数

取小的 $b$，$0<a\le c_0 b$。内侧接点的局部图形是[异号双肩](join.md#两种力)，半径 $r,R$，两角均为 $b$。外侧接点的局部图形是同号双肩，半径 $r,X$，两角均为 $b$。用 $p_b^-(\theta)$、$p_b^+(\theta)$ 表两只联合图形在半径 $r$ 的弧上的根增量，$\theta$ 从接点量起。对任意固定区间 $I$、任意 $s\in\mathbb R$，$r=e^{s+t}$ 时，
$$
   \mathbb E_\kappa\int_I r^2\int_0^a\sin\theta\,
       \big(|h_\psi(\theta)-p_b^-(\theta)|
                   +|h_\psi(\pi-\theta)-p_b^+(\theta)|\big)d\theta\,dt
                         \lesssim_I a/b .                           \tag{3}
$$
这里 $\psi\in[3\ell,4\ell]$ 任意。更一般地，取充分大常数 $K$ 后，对 $K b\le\psi\le4\ell$ 一致成立。两份半径平均在这一步都有用处。

### 两端的点和切向都固定

写 $N=e^s$，第二半径 $y$ 分别取 $R,X$，第二弧的转向 $\tau$ 分别取 $-1,+1$。在所用紧集有 $r,y\asymp N$ 和 $|r-\tau y|\gtrsim N$，所用测度由 $C\,dr\,dy/N^2$ 上盖。把活动半圆放在左边，从左向右走，外法向朝上。需要时作反射，方格和原格平均均有此对称性。用
$$
      t_\theta=(\cos\theta,-\sin\theta),\qquad
      n_\theta=(\sin\theta,\cos\theta).
$$
从共同接点向左取第一弧的角长 $u$，向右取第二弧的角长 $v$。令
$$
        L=b/2+\tau b/4,\qquad
        |u-b/2|\le c b,\qquad v=\tau(L-u).
$$
$c$ 是充分小的固定正数。令左端为原点，切向 $t_0$，右端切向为 $t_L$，右端坐标
$$
         w=r A_u+y B_u,\qquad A_u=n_0-n_u,\qquad
                               B_u=\tau(n_u-n_L).
$$
两种图形在这两段弧旁完全相同。两段合在一起作为横坐标 $0<x<w_1$ 上的图，所在直条 $-8w_1<z<8w_1$ 中都给定图的下侧。这里 $z$ 为纵坐标。确实 $w_1\asymp bN$，两段圆弧长各为固定比例的 $bN$，支线开始处的角度为 $b$，超过 $u,v$。另一圈离本接点至少为固定比例的 $N$。静止端帽位于距活动端径线至少 $\psi$ 的极角范围，半径至少为 $R$，故离接点至少为 $c_2N\psi$。取 $K$ 足够大，即使在短管上该端帽也在框外。相邻边在这只小框中为单值图形。两个圆弧都只取接点近侧的分支。

令 $u$ 在所述区间均匀变化。每个 $u$ 可对 $(r,y)$ 作 $w$ 的换元，
$$
     |\det(A_u,B_u)|
             =4\sin(u/2)\sin(v/2)\sin(L/2)\asymp b^3 .
$$
所有 $w$ 的并位于 $|w_1|\lesssim b N,\ |w_2|\lesssim b^2 N$ 的矩形内。固定 $w$ 后，沿整段 $u$ 解出 $r,y$。因
$$
      r'A_u+y'B_u=(r-\tau y)t_u,\qquad
      r'(1-\cos u)=\tau y'(1-\cos v),
$$
有 $|r'|,|y'|\asymp |r-\tau y|/b$。这里用
$|\det(t_u,B_u)|=2\sin^2(v/2)$，另一项同理。故只要弧段内有一点落在原半径范围，取 $c$ 足够小，整段均有 $r,y\asymp N,\ |r-\tau y|\gtrsim N$，两导数符号各自不变。这可直接对线性方程用 $|r'|+|y'|\le C(r+y)/b$ 的积分界。必要时先把半径比的紧区间略微放大，仍在规定开区间内。

第一弧在方向 $n_\gamma$ 上的法向速度为 $r'(1-\cos\gamma)$。第二弧则为 $\tau y'(1-\cos(\gamma-L))$，从右端固定和 $y$ 的符号得到。故两段同号扫过，端点处速度二次消失。在所读的第一弧上 $0\le\theta=u-\gamma\le a$，若 $c_0$ 足够小，速度绝对值至少为 $c' b N$。

### 整条双弧只付一次薄带费用

固定 $w$ 后两端位置和切向都不动。整段扫过区域 $V$ 与框外 $Z$，给定最低图形下侧 $D$ 后满足
$$
                         I(V:Z\mid D)\lesssim b .                  \tag{4}
$$
这里已经作共同转角和平移平均。记框宽 $H=w_1$，在距较近端点 $l$ 的位置，每条图形与该端切线的高度差至多 $C l^2/N$。这是因为两段相切，斜率为 $O(b)$，导数的 Lipschitz 常数为 $C/N$。按[薄带的两端网格](rim.md#在两侧逐级减小网格)分别取 $l_j=2^{-j}H/2$，每档只分固定大数的等份。两只端时刻的图形分别向上、向下加 $C_1 l_j^2/N$ 量级的网格偏移再线性插值，即可把 $V$ 扩大到两张折线间。具体在每个网格点用 $C_1 l^2/N$，足以盖住长度至多为 $l$ 的插值误差。相同轮廓两侧的新增部分分别从纯化和原条件移入测试，由链式公式给上界。两折线间高度差仍至多 $C l_j^2/N$。按[双侧截断 (2)](rim.md#截线只要一小段直线)对折线间的线性移动逐档估计，每档两只截线取在相邻更远和更近的小段中点，截线端的仿射余量为 $c l_j$。中央两档也可共同包在一对固定比例的截线内。因此每档只付 $C l_j/N$，相加即得 (4)。本步骤估计的是整个有序扫过区域，最后才丢掉不需读取的部分。

在活动根处两份增量的绝对差至多为框内当时下侧和上侧根增量之和，按反单调性和弱单调性。由[有序通过](../modular/tent.md#有序通过)，以实际扫过面积积分，恰用 (4) 上盖。即使两图在框外随参数分别变化也可如此。扫过面积元为法向速度绝对值乘 $r\,d\theta\,du$，并列穿越由[两段弧的变分](slide.md#刚性平移消去竖直分量)同样的零测论证排除。所读的 $r^2\sin\theta\,d\theta\,du$ 至多是面积元的 $C a/b$ 倍。再用 $w$ 的换元，矩形面积除以 Jacobian 及 $N^2$ 只给常数，对 $u$ 取平均另除以 $2cb$。总计 $C(a/b)b/b$，即得 (3)。

## 一只孤立肩的正弦积分

用 $A_{r,b}$ 表从半径 $r$ 的弧向接点接出一根水平射线的孤立肩。记
$$
              B_{a,b}(r)=r^2\int_0^a\sin\theta
                           [h_D-h(A_{r,b},\theta)]\,d\theta .
$$
这里从水平射线切点向弧内量角度。对 $0<2a\le b$，
$$
 \begin{aligned}
     r F^+_{b,b}(r,r)-\frac b{\tan(a/2)}W^+_{b,b}(r,r)
                  &\le B_{a,b}(r)\le B_{a,2a}(r),\\
     B_{a,2a}(r)-g(\log r)/2
                  &=\cos a\,\left[r F^+_{a,a}(r,r)-g(\log r)/2\right].
 \end{aligned}                                                       \tag{5}
$$
右上界由 $A_{r,b}\subset A_{r,2a}$。下界用两个半径同为 $r$ 的同号双肩，它包含整只 $D_r$。因此正弦积分至少为左弧上同号力的一部分。其余在 $\phi\ge a$，按[同号作功](slide.md#把同号力写成割线)以 $\tan(\phi/2)\ge\tan(a/2)$ 估计。末行就是[同一圆盘的两段 (2)](join.md#同一只圆盘上的两段)，把其中 $J_\infty/2+U_{4a}$ 的积分组合按定义写回 $B_{a,2a}$。这里保留了 $\cos a$ 乘整个差，未对盘熵导数单独加绝对值。

取 $a=a_i$，$b\in[\epsilon_i/8,\epsilon_i/4]$，$\delta$ 固定充分小。由[平静窗内的同号力 (11)](quiet.md#平静窗内的同号力)及同号作功趋零，按 (5) 在区间上积分再夹逼，有
$$
             \sup_{u,v\in I}\left|
               \int_u^v[B_{a,b}(r)-g(\log r)/2]\,dt\right|=o(1) .    \tag{6}
$$
这里及下文的 $o(1)$ 先固定 $\delta$，且不依赖 $\kappa$ 及给定区间内的 $b$。

## 合并两处接触

按 (3) 把两份 $h_\psi$ 换成局部双肩。给每一项先减去 $B_{a,b}$，由[两侧力平衡](join.md#两种力)得
$$
 \begin{aligned}
   r^2\!\int_0^a\sin\theta\,[h_D-p_b^-(\theta)]\,d\theta
                        &=B_{a,b}+r I_b(r,R)-T^-,\\
   r^2\!\int_0^a\sin\theta\,[h_D-p_b^+(\theta)]\,d\theta
                        &=B_{a,b}-r F^+_{b,b}(r,X)+T^+ ,
 \end{aligned}
$$
其中余项满足
$$
        0\le T^-\le\frac b{\tan(a/2)}W_b(r,R),\qquad
        0\le T^+\le\frac b{\tan(a/2)}W^+_{b,b}(r,X) .
$$
这是在两种力的未读部分都用正弦与 $1-\cos$ 的比值。将 $b$ 在指定区间均匀平均，按[平静窗 (4)](quiet.md#窗口)两项在时间窗上的积分趋零。代入 (6)、(2)，得到 (1) 的左边至多 $C\delta+o(1)$ 加上相同积分意义下的
$$
         D_*(R)+D_*(X)+2\pi d\, I_b(r,R)
                            -2\pi d\, F^+_{b,b}(r,X)-2m_i .
$$
由 $X-r=d$，按[同号割线 (10)](quiet.md#平静窗内的同号力)，最后的同号项连系数等于 $D_*(X)-D_*(r)+o(1)$。上式遂成为
$$
                 2U_b(\log r,\log R)-2m_i+o(1),
$$
由[全部实半径 (3)](quiet.md#窗口)一致趋零。只须预先扩大紧时间窗以容纳三个半径的对数偏移。这证明 (1)。

本页消去的是同一张双半径表与回路之间的差。结论允许先送格距再送 $\delta$，但其中的实际压强截止仍是 $\delta\epsilon_i$。仅有 $J$ 的物理极限不足以比较不同平静列的 $P_{\delta\epsilon_i}$。
