# 磁振幅匹配时真三荷与二荷的相对传递

**研究推导，待复核。** 取三维最近邻零场球面，固定有限整数 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 及 W，先送热力学极限。沿用[三荷可见性](visible.md)的 $z,g_d,b_d,k_d$，并记
$$
     c_d=\frac{b_d}{\sqrt2\,g_d},\qquad
     \tau_d=\frac{\sqrt{k_d}}{\sqrt6\,g_d^{3/2}},\qquad
     V(x,u)=\langle z_x\bar z_u\rangle .
$$
此页的 $c_d$ 直接用轴值定义，与按厚壳定义的一访比在可积二荷牛顿纪录上渐近相等。

## 假设与结论

取二进半径 $r\le s$，使 $r\to\infty$，两端都是共同常数的可积二荷牛顿纪录，$s g_s/(r g_r)\to1$。在 **内端** 另要求

* 每个固定向内二进倍率的 $r$ 仍为共同常数的可积二荷牛顿纪录。
* 对 $1\le d\le r$ 有 $k_d\le C k_r(r/d)^{3+\delta}$，$0<\delta<1/2$。对每个 $d$ 级的点对 $x,y$，$d\asymp1+|x-y|_\infty$，关于距 $x$ 为 $10d$ 的六个坐标面，有
  $$
       \|z_x^3\bar z_y^3\|_{\rm refl}
                    \le C k_r(r/d)^{3+\delta}.
  $$
  如[共同比例半径](decade.md#回到两访)可用其稍大的指数并入 $\delta$。给定这些近镜上界，[两访的短距界](vanishing.md#短距只在二阶出现)的增益可直接用 $1/2$。

则整个二进区间 $[r,s]$ 上都有相同类型的共同纪录，故[三荷取等](fusion.md#消去常数项)及其[任意分量推广](transverse.md)可用。进一步，
$$
  \boxed{\qquad
           \frac{\tau_s}{\tau_r}\le(1+o(1))\frac{c_s}{c_r},
               \qquad \frac{c_s}{c_r}\le1+o(1).
       \qquad}                                                      \tag{1}
$$
第一式为相对估计，允许两侧都趋于零。对任意固定非负光滑磁母窗 $p$，支在严格正卦限的紧子集，令 $p_r(i)=p(i/r)/(r^3\sqrt{g_r})$。若 $s/r\to\infty$，则在距原点 $s/2$ 的任一坐标镜面 $\Sigma$ 上，
$$
 \boxed{\qquad
    \left\|\frac{z_0^3}{\sqrt{k_r}}\,\bar z_{p_r}\right\|_\Sigma
                            \lesssim_p \frac{g_s}{g_r}.
      \qquad}                                                       \tag{2}
$$
这两条估计也可将 $s$ 换成满足相同距离条件的任一中间二进半径。这里没有假定 $r g_r$、$c_r$ 或 $\tau_r$ 有正下界。

## 向外延续三荷纪录

由[二荷纪录的延续](../radiallaw/bound.md#两个端点已足以保证中间尺度的条件)，全部中间二进 $l$ 的二荷纪录、牛顿磁极限以及 $l g_l/(r g_r)\to1$ 已经成立，且都满足这里第一条额外要求。

把三荷轴值内向界的常数在开始时放宽至至少二。在任一 $l\in[r,s]$ 若截至该处轴值纪录都成立，则六面近镜界也成立，常数与 $l$ 无关。确实 $d\le r$ 时先用内端的近镜界，再用 $k_r\le C k_l(l/r)^{3+\delta}$。对 $r<d\le l$，在与 $d$ 可比的二进距离上用[同面三荷的分离上界](../reconnect/three.md#等距量级的多点)，四个分离位置给出反射范数 $O(k_{\lfloor c d\rfloor\vee1})$，由轴值纪录完成。固定倍率的格距取整可并入常数。

因此 $l$ 具备[正投影](visible.md)、[逐端次数](pole.md)和[任意分量上的取等](transverse.md#结论)所需的假设。特别地在 $[1,2]$ 有
$$
       k_{\lfloor u l\rfloor}/k_l\longrightarrow u^{-3}
                                      \quad\text{一致}.
$$
若存在第一次失败的二进 $2l\le s$，则该收敛沿所取的前一档 $l$ 成立。于是 $2^{3+\delta}k_{2l}>k_l$，故 $l$ 以内的轴值纪录继续成立，$[l,2l]$ 内非二进点也因同一收敛及所留常数余量满足要求，矛盾。这一步只延续轴值的常数，六面常数每次都从初始 $r$ 及当前轴值另算。

## 一根远磁腿

取非负非零固定光滑母窗 $p$ 如 (2)。记
$$
      h_l=p_l/V(0,p_l),\qquad
      B_m(f_1,\ldots,f_m)=\frac1{m!}
          \left\langle z_0^m\prod_{j=1}^m\bar z_{f_j}\right\rangle ,
             \qquad m=1,2,3 .
$$
重复参数用上标表示。由真二荷、三荷的磁投影，
$$
        B_1(h_l)=1,\qquad B_2(h_l^2)\sim c_l,\qquad
                               B_3(h_l^3)\sim\tau_l .               \tag{3}
$$
若 $s/r\to\infty$，有
$$
    \frac{B_m(h_r^{m-1},U_s)}{B_m(h_r^m)}\longrightarrow1
                       \qquad (m=1,2,3),                           \tag{4}
$$
其中 $U_s\ge0$ 支在任意固定正比例的 $s$ 级环带，$V(0,U_s)=1$。若 $s/r$ 有界，(1) 已由固定倍率极限给出，下文只论 $s/r\to\infty$。

为证 (4)，记 $u_1=\sqrt{g_r},u_2=b_r,u_3=\sqrt{k_r}$，取
$$
             A_m=(z_0^m/u_m)\bar z_{p_r}^{m-1}.
$$
在距原点为 $Kr$ 的六面上其反射范数一致有界，$K$ 充分大固定。确实任取一面，另取一根横向坐标，$p_r$ 与其镜像在该坐标都与两处高荷隔开正比例距离。故一次反射 Cauchy 只需普通磁窗的固定阶矩和同平面四个分离高荷的上界。由固定倍率的普通腿公式，对 $|x|$ 充分大固定，
$$
   \langle A_m\bar z_{[rx]}\rangle/\sqrt{g_r}
          \longrightarrow \sqrt{m!}\,(G*p)(0)^{m-1}G(x),
                    \qquad G(x)=|x|^{-1}.
$$
在此式中普通点可先取与 $p$ 在同一张坐标面外的小开集，按普通窗分片取限。也可对任意充分远的普通点，用一张坐标面把它和原点、$p$ 一起隔开，其余普通窗的误差由上述横向分隔控制。

按[单外腿的通量传递](../radiallaw/contract.md#一根腿放到更远壳)，同一极限对 $\sqrt{g_r}\langle A_m\bar z_{[sx]}\rangle/g_s$ 在离开原点的紧区一致成立。该处证明只需六面近镜范数、近端单极及磁通量差趋零，均由上述估计和两端的磁振幅匹配给出。积分并用 $V(0,p_r)\sim\sqrt{g_r}(G*p)(0)$，得 (4)。

## 交错后的乘积比较

先给与阶数无关的有限图不等式。取两枚非负磁窗 $h,U$，并让 $B_m$ 仍为同一正标签 $z_0$ 的 $m$ 次同点表。假设用到的两端值非零，定义
$$
      L_m=\frac{B_m(U^m)}{B_m(h^m)},\qquad
      D_m=\frac{m B_m(h^{m-1},U)}{B_m(h^m)},\qquad L_0=1,\quad D_0=0 .
$$
则
$$
           0\le L_m\le (D_m-D_{m-1}) L_{m-1}.                      \tag{5}
$$
确实 $B_m((U+t h)^m)/B_m(h^m)$ 是首一多项式，记根的相反数为 $\nu_1\ge\cdots\ge\nu_m\ge0$。低一阶的相应多项式记为 $\mu_1,\ldots,\mu_{m-1}$。由[加一枚正标签的交错](../arrival/slab.md#额外一对与根交错)，$\nu_j\ge\mu_j\ge\nu_{j+1}$。该证明对任意阶相同，只需把原先固定的正腿数取为 $m-1$，新增的正腿仍取在原点，配平后两系数之比为两表之比乘正常数。取极限允许共根。因此 $\sum\nu_i=D_m,\ \sum\mu_i=D_{m-1}$，$a=D_m-D_{m-1}\ge0$。向量 $(\nu_i)$ 主序支配 $(\mu_1,\ldots,\mu_{m-1},a)$。事实上前 $j$ 大项的和既支配 $\sum_{i\le j}\mu_i$，又因末 $m-j$ 项的和不大于 $\sum_{i=j}^{m-1}\mu_i$ 而支配 $a+\sum_{i<j}\mu_i$。用对数的凹性即得 (5)，零根时由连续性处理。

对 $h=h_r,U=h_s$，(4) 给出 $D_m=m+o(1)$，$m\le3$。(5) 先后用于 $m=2,3$，再用 (3) 就是 (1)。此外由同一实根式的二次初等对称函数，
$$
        B_3(h_r,U_s,U_s)\le(1+o(1))\,B_3(h_r^3)                     \tag{6}
$$
对 (4) 的所有 $U_s$ 一致成立。这里只需三根的算术平均为 $1+o(1)$。

## 一枚三荷和一枚近磁腿的远镜范数

写 $\eta=g_s/g_r$，$o=0$，$y=\Theta o$，$p'= \Theta p_r$，并记
$$
 \begin{aligned}
       F&=\|z_o^2\bar z_{p_r}/b_r\|_\Sigma^2,\qquad
       A=z_o^3\bar z_{p_r}/\sqrt{k_r},\qquad
       H=\langle A\bar z_y^2/b_s\rangle .
 \end{aligned}
$$
先有 $F\lesssim\eta$。按[四标号三角](../../large-charge/labelexchange.md#三角不等式)，以 $z_o\bar z_y$ 为背景，另加 $z_o,\bar z_y,\bar z_{p_r},z_{p'}$，有
$$
 \sqrt{g_s b_r^2 F}
   \le b_s\sqrt{\langle z_o\bar z_y\bar z_{p_r}z_{p'}\rangle}
                     +\langle z_o^2\bar z_y\bar z_{p_r}\rangle .
$$
普通四点由配对至多 $C g_r$，末项由[一短一长的双荷上界 (3)](../twoplane/regular.md#结论)至多 $C b_r g_s/\sqrt{g_r}$，第一项也有同阶上界，因 $b_s/b_r\lesssim\eta$。这给出所需的 $F$ 估计。

把背景改成 $z_o^2\bar z_y^2$，另四枚不变，得到
$$
          \big|\|A\|_\Sigma-H\big|
                   \le\sqrt{k_s/k_r}\,(b_r/b_s)\sqrt F
                   \lesssim\eta ,                                  \tag{7}
$$
最后一步用 (1) 保留了 $c_s/c_r$。取以 $y$ 为中心、半径 $s/10$ 的非负光滑径向概率窗 $u$，用[固定平滑的反射替换](../radiallaw/point.md#在外尺度换成径向球平均)得
$$
     H=\frac{1}{\sqrt2\,g_s}
             \langle A\bar z_u^2\rangle+o(\|A\|_\Sigma).
$$
这里 $u$ 是格点概率，$V(o,u)\sim g_s$。以 $U_s=u/V(o,u)$ 用 (6)，便有
$$
      \langle A\bar z_u^2\rangle
        \lesssim \frac{\sqrt{g_r}\,g_s^2\tau_r}{\sqrt{k_r}}
        \lesssim g_s\eta .
$$
代回 (7) 并吸收小量得 (2)。因而以后在 (2) 所用的普通腿配对上，可在远侧反射范数中以磁平方代替真二荷，误差在 $\eta$ 单位下趋零。此页尚未识别 (6) 左边在该单位下的准确系数。
