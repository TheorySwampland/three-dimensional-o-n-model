# 任意分量的真实改键与多点权

研究推导，待复核。三维最近邻零场单位球面，任意固定有限整数 $N\ge2$，$\beta_*$ 的偶周期极限。采用[三类短表](chart.md)的记号。固定
$$
        3/2<\rho<k<3,\qquad \sigma=2k,\qquad
           X_t=\sum_{|i|_\infty\le t} G_0(0,i)
$$
其中 $G_0$ 是初态的复二点。边长 $t$ 的格盒 $E$ 内，记 $F$ 为两端都在 $E$ 的任意边集。仅在 $F$ 内独立作实耦合改动。各表的端点在 $E$，准许距离、普通端权 $D$、双荷权 $B$ 和乘积 $W$ 均用初态。则存在 $c>0$ 与端数无关，使得
$$
 \boxed{\begin{aligned}
       \|J-\beta_*\|_\infty\le \frac{c}{t^3 D(t)}
      \quad\Longrightarrow\quad
       C_J(P)&\le C_n W(P),\\
       \sum_{e\in F}|\partial_{J_e} C_J(P)|
                  &\le C_n\sqrt{t^3 X_t}\ W(P)
 \end{aligned}}                                                    \tag{1}
$$
对每个至多 $n$ 端的表 $P$ 成立。$C_n$ 也可依赖模型及上述参数。第一行还保持盒中各轴向纪录对的下界 $G_J(x,y)\ge g_d/2$，$d=|x-y|_\infty$、$D(d)^2=g_d$。在[合格二荷半径](../../../ising-to-o-n/work/non-gaussianity/onset/pin.md#结论) $t$ 上，$\sqrt{t^3 X_t}\asymp t^3D(t)$。本页没有用任意分量的两块关联符号。

先在充分大偶周期图上作证，最后固定 $E$ 送体积。距离取最大范数并下截一，记 $D_l=D(l)$、$B_l=B(l)$。每条 $e=ij$ 用 $w=\delta_i+\delta_j$，写 $|w-z|$ 时取两个距离之小。将 $w$ 换成其中任一端，以下权至多差固定倍数。置
$$
       L=t^3D_t,\qquad U(l)=D_t(t/l)^k,\qquad
       D_l\le U(l),\qquad \sum_{e\in F} U(|w-z|)\le C L.             \tag{2}
$$
这里 $k<3$。所有键先保持在正紧集内，因 $L$ 有统一正下界可缩小 $c$ 保证这一点。

## 普通表

沿初态到目标表的线段。只要 $G(x,y)\lesssim D_d^2$ 对全部点对成立，[逐键双窗式 (6)](../doubling/twin.md#一条真实边)给
$$
   |\partial_{J_e} G(x,y)|
       \lesssim D_d D_{|x-w|}D_{|y-w|}
       \lesssim D_d^2 (U(|x-w|)+U(|y-w|)).
$$
第一步中两条普通核乘积可由同一界支付，因为两个距离至少一个不小于 $d/2$。第二步也用此事。由 (2) 积分，初始上界留固定余量，轴向纪录对初始至少 $3g_d/4$，故对小 $c$ 同时保持全部上界及所需下界。这里和以下初值均由[短表的初态估计](chart.md#初态的统一常数)给出。

## 让一枚标签与伙伴合点

下文反复用[任意背景的真键式 (2)](polar.md#键与点对)。对总荷 $-1$ 的固定背景 $\mathcal D$ 置
$$
  A(u)=C(\mathcal D+u),\qquad
       R(u,v)=C(\mathcal D+u+v-w).
$$
$w$ 作为一枚标签表示在两端求和。允许共轭，即同时交换所有符号。取 $u,v$ 均为点，得
$$
       \left|\partial_{J_e}\sqrt{\frac{A(u)}{A(v)}}\right|
               \lesssim \frac{\sqrt{A(w) R(u,v)}}{A(v)} .          \tag{3}
$$
分母在路径上只需上下界。对任一固定长度的平衡表 $P$，
$$
              C(P+i-i)\asymp C(P).
$$
上界由给定空平面外的坐标后角矩非负，且 $|z_i|^2\le1$。下界只保留两枚新腿在此点直接接合，原图有 $l$ 个接合时权比为 $2/(N+2l)$。由[指定配对单边重数 (1)](../../../ising-to-o-n/work/non-gaussianity/reconnect/edgecount.md#结论)可只取 $l$ 有界的部分，保留固定比例的质量。

## 一个双荷

令 $M$ 为整条线段上 $H_x(u,v)=C(2x-u-v)$ 除以
$B_{|x-u|\wedge |x-v|}D_{|x-u|}D_{|x-v|}$ 的最大值，至少取一。先估 $H_x(a,v)$，其中 $a$ 在 $x$ 的坐标轴上，$r=|x-a|$ 满足 $G(x,a)\asymp D_r^2$，且 $d=|x-v|\ge 8r$。用共轭式 (3) 移动 $v$ 到 $x$，所以
$$
       A(v)=H_x(a,v),\qquad A(x)\asymp D_r^2,\qquad
       W_1=B_r D_r D_d .
$$
写 $p=|x-w|,\ q=|v-w|,\ l=|a-w|$，有
$$
 \begin{aligned}
       A(w)&\lesssim M B_{r\wedge p}D_r D_p,\\
       R(v,x)&\le C(x-a-v+w)
                         \lesssim D_d^2 D_l^2+D_r^2 D_q^2 .
 \end{aligned}
$$
第二行去掉一对 $x$ 处中性腿后用[四标签三角 (1)](../../../ising-to-o-n/work/large-charge/labelexchange.md#三角不等式)。于是
$$
 \sqrt{\frac{A(w)R(v,x)}{A(x)W_1}}
     \lesssim \sqrt{M}\sqrt{\frac{B_{r\wedge p}D_p}{B_r D_d}}\,
                  (D_dD_l/D_r +D_q)
     \lesssim \sqrt M\, (U(p)+U(q)+U(l)).                          \tag{4}
$$
确实 $p<r/2$ 时 $l\asymp r,\ q\asymp d$，去掉 $\sqrt M$ 后至多
$C D_r(r/p)^{(\rho+k)/2}\lesssim U(p)$。$p\ge r/2$ 时第一项至多 $C D_l$。第二项在 $p\ge d/2$ 时至多 $C D_q$。若 $r/2\le p<d/2$，则 $q\asymp d$，这一项至多 $C\sqrt{D_pD_d}\lesssim D_p$。

用 (2)–(4) 积分，利用 $A(x)\asymp D_r^2$ 始终成立及初态上界，得
$$
                     H_x(a,v)\lesssim W_1(1+c\sqrt M)^2 .
$$
对任意 $H_x(u,v)$，按[短表最后一段](chart.md#初态的统一常数)，在 $d_0=|x-u|\wedge |x-v|$ 以内选轴向伙伴 $a$，使 $r\le d_0/8$ 且 $D_{d_0}/D_r\lesssim(r/d_0)^k$。使用该处的四标签式，把左侧的 $g_r$ 换成当前 $G(x,a)\ge g_r/2$，得到
$$
       H_x(u,v)
           \lesssim (1+c\sqrt M)^2 B_r D_{|x-u|} D_{|x-v|}
                                      D_{d_0}/D_r .
$$
最后 $B_r D_{d_0}/D_r\lesssim B_{d_0}$，因为 $k>\rho$。有界 $d_0$ 用普通配对。故 $M\le C(1+c\sqrt M)^2$，先在有限图吸收即得所需的一致界。

## 两个带伙伴的双荷

在[从短表到长表](chart.md#由短表到长表)的递推中，第三类表只用于
$$
         P=2x-a-2y+b,\quad
         r=|x-a|,\quad s=|y-b|,\quad d=|x-y|\ge 8(r\vee s),
               \qquad W_2=B_r B_s D_r D_s ,
$$
其中 $a,b$ 是两枚轴向伙伴。$G(x,a)\asymp D_r^2$、$G(y,b)\asymp D_s^2$，且 $D_d^2/(D_r D_s)$ 可以预先取充分小。确实选伙伴时可把该处的 $\kappa$ 取小。下文只需一个固定小常数。

在 (3) 取 $\mathcal D=x-a-2y+b$，移动 $x$ 到 $y$。则
$$
       A(x)=C(P),\qquad A(y)\asymp C(x-a-y+b)\asymp D_r^2D_s^2 .
$$
第二个比较由四标签三角，另一种配对的平方根为 $O(D_d^2)$。置 $p=|x-w|,\ q=|y-w|,\ l=|a-w|,\ h=|b-w|$，记
$$
       V_x=(r/(p\wedge r))^\rho D_p+D_h^2D_d/D_s^2,\qquad
       V_y=(s/(q\wedge s))^\rho D_q+D_l^2D_d/D_r^2 .
$$
由[同一双荷共同抽取 (5)](../../../ising-to-o-n/work/large-charge/labelexchange.md#同一双荷的两根必须一起抽)及上节，
$$
 \begin{aligned}
       A(w)&\lesssim G(x,a)H_y(b,w)+G(w,a)H_y(b,x)+G(b,a)H_y(x,w)\\
            &\lesssim D_r^2 B_s D_s V_y,\\
       R(x,y)&\le C(2x-a-y+b-w)\lesssim D_s^2 B_r D_r V_x .
 \end{aligned}
$$
第一行的最后一项由 $B_{d\wedge q}\le B_{s\wedge q}$、$D_d^3\le D_r^2 D_s$ 支付。最后一行去掉 $y$ 处一对中性腿再对称应用同式。因此
$$
     \sqrt{\frac{A(w)R(x,y)}{A(y)W_2}}
           \lesssim \sqrt{V_x V_y}
           \lesssim U(p)+U(q)+U(l)+U(h).                           \tag{5}
$$
若 $p,l\ge r/2$ 且 $q,h\ge s/2$，两个平方项分别至多 $C D_h,C D_l$。若 $p<r/2$，则 $V_y\lesssim D_d$，$V_x\lesssim (r/p)^\rho D_p+D_d$，如 (4) 使用 $(\rho+k)/2<k$。若 $l<r/2$，则 $V_x\lesssim D_r$、$V_y\lesssim D_d(1+D_l^2/D_r^2)$，平方根至多 $C D_l$。余下两种情形对称。

由 (2)、(3)、(5) 与初值 $A(x)\lesssim W_2$，积分即得 $A(x)\lesssim W_2$。至此，短表递推需要的每一项都有界，直接用其辅助偶极和逐腿递推，得到 (1) 的第一行，包含任意位置的第三类表。所有收小 $c$ 的操作都在这次长表递推以前。

## 从实窗口到全表导数

对 $L$ 有
$$
           L^2\lesssim t^3 X_t,\qquad
           \sum_{l=1}^t l^2D_l^2\lesssim X_t .
$$
事实上按二进区间分组，$l^3D_l^2$ 由 $m\le l$ 的各二进层 $m^3 g_m$ 乘 $C(m/l)^{2k-3}$ 之和控制，首层用常数。$2k>3$ 可求和。说明 $\sum_{m\le t} m^3g_m\lesssim X_t$，和取二进数。对 $m$ 层的轴向转移，将能量按 $1/(2d)<E\le1/d$ 分层，$1\lesssim d\le m$，余下的 $E\le1/(2m)$ 并入末层。按[整体谱锥](../erosion/cone.md#回到任意转移向量)配合相隔两盒的平均，每层质量至多 $C d^{-3}\sum_{\eta d\le |x|_\infty\le d}G_0(0,x)$。确实取边长 $\lfloor c_0 d\rfloor$ 的两盒沿时间错开三倍盒长，$\eta,c_0$ 依次取足够小的固定正数，横向相位由谱锥控制，有限小 $d$ 用常数。乘回 $e^{-c m/d}$ 后按 $m$ 求和，$\sum_{m\ge d}(m/d)^3e^{-c m/d}\lesssim1$，各壳重叠有界即得。高能部分直接指数可和。首式也可直接取 $D_t$ 的最大项。

把 (1) 第一行的 $c$ 再缩半。任取 $|\epsilon_e|\le1$，令 $J_e(\lambda)=J_e\exp(\lambda\epsilon_e/J_e)$ 于 $F$。当 $|\lambda|\le \delta=c'/\sqrt{t^3 X_t}$ 时，仍在已证窗口内。记 $Z$ 为配分，则
$$
                  |\partial_\lambda^2\log Z|\lesssim t^3 X_t .
$$
具体地，边能量 $S_e=s_i\cdot s_j$ 满足
$|\operatorname{Cov}(S_e,S_{e'})|\lesssim D_{1\vee\operatorname{dist}(e,e')}^2$。这是[双窗式 (2)](../doubling/twin.md#结论)取两条边的端点和窗，使用 $|s_w|^2=2+2S_e$ 及当前普通表上界。由上式的径向和再加 $O(t^3)$ 的键强二阶项即够。

未归一角矩 $Z C_J(P)$ 是非负系数的副本展开，所以沿该路径为正指数和，对数凸。置 $a=\partial_\lambda\log Z(0)$，则
$$
        H(\lambda)=e^{-a\lambda}Z(\lambda) C_{J(\lambda)}(P)/Z(0)
$$
非负凸，两端值至多 $C_n W(P)$。用割线估计 $|H'(0)|\le C_n W(P)/\delta$，而 $H'(0)=\partial_\lambda C_{J(\lambda)}(P)|_0$。各键独立选符号即得 (1)。固定几何后，极限只需有限支撑重权和有限阶局部插入。

这里的温度尺度在合格 $t$ 仍为 $1/(t^3\sqrt{g_t})$。要扩大到 $1/\sqrt{(t^3 b_t) X_t}$，尚需在全分量的共同热响应上再取得 $\sqrt{b_t}$ 的降幅。仅用终点之差消去普通腿乘积还不够。
