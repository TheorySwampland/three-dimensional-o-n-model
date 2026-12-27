# 由有限物理互信息按正幂逼近不变支集上的势

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。用[运动表的下界 (7)、(8)](pulse.md#幂次下界和全时间窗)及[不变支集上的全部实现 (4)](critical.md#从几乎处处到整个支撑)。固定
$$
    \gamma=\log_2(7/6),\qquad
    \rho=\gamma/16,\qquad
    \lambda=\frac{\rho}{2+\rho},\qquad
    \sigma=\frac{\lambda}{1+\lambda}.
$$
这里 $\sigma$ 只表示最终的逼近指数。$B$ 表全部伸缩不变概率的支撑之并的闭包。取[同一只回路的物理标签](../secant/collar.md#固定的物理试验)，$j(P)$ 是回路中 $J$ 的物理极限，$B_h(P)$ 是[短管对长管的整半圆差 (9)](pressure.md#整个半圆读出的两端条件信息)。二者只涉及正距的普通互信息及相隔正距的两处变化的条件信息，后一类可由[四个正距读数](../cofinal/cut.md#所用的普通读数)计算。则对每个 $P\in B$ 和充分小的 $h>0$，
$$
       \boxed{\quad
             0\le j(P)-B_h(P)-2m(P)\le C h^\sigma .
       \quad}                                                       \tag{1}
$$
$C$ 可依赖回路标签，不依赖 $P$。其中 $h$ 为中心弧长角的尺度，不是格距。对不动场也可直接使用。下文所有原格估计都在先固定实角或长度、再送格距的次序下给出，未要求实际收敛门槛对 $P$ 一致。

## 在同一不变支集上

取任意实现 $Y_{s_i}\to P\in B$。$P$ 的完整轨道仍在 $B$ 中，$m$ 沿轨道恒为 $m(P)$。记
$$
       g(t)=Y(t)-X(t),\quad
       \mathcal G_b(t)=G_b(e^t),\quad
       V_b(x,y)=M_b(e^x,e^y),
$$
用[单半径变分](../modular/fillet.md#公式)与[实角读数](transport.md#读数)。$\mathcal U_b$ 是[单肩误差](../modular/solo.md#误差)，区别于双肩实角势 $U_b$。$I$ 为任意固定紧区间，$I_i=s_i+I$。则
$$
 \boxed{\begin{aligned}
   \limsup_i\int_{I_i}|\mathcal G_b|&\lesssim_I b^\rho,\\
   \limsup_i\sup_{x,y\in I_i}
         [\,|V_b(x,y)-m(P)|+|U_b(x,y)-m(P)|\,]
                                                     &\lesssim_I b^\rho,\\
   \limsup_i\int_{I_i}\sup_{y\in I_i}
         [W_b(e^x,e^y)+W^+_{b,b}(e^x,e^y)]\,dx
                                                     &\lesssim_I b^\rho .
 \end{aligned}}                                                     \tag{2}
$$

选[支集上的逼近 (4)](critical.md#从几乎处处到整个支撑)中的双标签集中于 $(0,0)$，时间密度为一只固定光滑概率，$v_k=e^{-k},\ \epsilon_k=\eta v_k^{16}$。在该结论中可取 $e^{-\gamma k}$，因为 $\gamma<1/2$。由开角单调性及相邻档的固定比值，任意小的 $\epsilon$ 上，幂平均 $M(t,\epsilon)$ 在固定时间窗内的误差上极限为 $O_I(\epsilon^\rho)$。在[局部输运 (2)](../secant/local.md#结论)取 $v=\epsilon^{1/16}$。该割线的差从下由 $-C\epsilon^\rho$ 控制，指原格下极限，且 $\rho<1/32$。积分后只看非负的 $Z$ 项，放大时间窗以去掉固定平滑，就有
$$
            \limsup_i\int_{I_i} Z_\epsilon(x)\,dx
                                      \lesssim_I\epsilon^\rho ,
$$
其中 $Z_\epsilon$ 是单标签的[远处幂权读数](../modular/variation.md#幂平均)。只需每个所用时间都在放大窗下读足一份概率质量。

取 $\epsilon=b$。按[单肩有号上盖 (1)](../modular/variation.md#单个开角)，
$$
          \limsup_i \int_{I_i}\mathcal U_{2b}\lesssim_I b^\rho .
$$
确实对覆盖 $I_i$ 的固定光滑截断分部积分，原始函数由单位臂只付 $O_I(b^{2/3})$。局部角幂项由[局部卷积界 (7)](../secant/local.md#在一张固定表内吸收双臂误差)只付 $O_I(b^{1/12-p})$，$p\le1/384$，直线项只付 $O_I(b^{1/8})$。远处读数的角权为 $(2b/\theta)\mathbf1_{\theta\ge b/64}$，至多为 $Z_b$ 的角权乘固定常数。再在[半径下界 (3)](../modular/angle.md#半径方向)中，用 $F_{b^{1/16}}$ 减去[实际割线硬截角损失 (8)](../secant/local.md#真实割线少掉的小角)作为直臂部分的下界，得 (2) 首式的负部上盖。正部对每个固定 $b$ 的积分极限已经为零，由[径向次序 (5)](../secant/slide.md#半径方向的次序)和[局部绝对积分的极限 (1)](../secant/flow.md#量和次序)，因为 $h_P=0$。

对 $V_b$，由单半径变分和作功非负，向正方向移动任一坐标，只能下降 $O_I(b^\rho)$，这里和下文仍指积分或读数的上极限。取 $t$ 在 $I_i$ 的右侧足够远、距离仍有固定上界，使平滑后的所有对角标签均比原来两个坐标大。由
$$
      M(t,2b)\ge2^{-p}M(t,b)+(1-2^{-p})[V_b]_t
$$
及已证幂平均的误差界，$[V_b]_t\le m(P)+O_I(b^\rho)$。于是原来的 $V_b$ 也有同一上盖。下界由更小角的[内在势 (1)](../secant/potential.md#结论)及开角单调性直接得出，实角用 $V_b\le U_b\le2 V_{2b}-V_b$ 即可。第一只作功再由[等半径公式 (6)](near.md#不含整盘增量误差的反向比较)及[对角上盖非对角](near.md#一阶矩与作功)得出。第二只作功用[同号滑动 (8)](../secant/slide.md#从分角平均换成单一开角)。其中每个相邻角差的积分上极限至多 $C_I(2^{-j}b)^\rho$，送格距前用同页 (9) 的共同常数乘 $2^{-j}$ 作尾部支配。故 (2) 全部成立。

## 固定截角的误差

仍用[回路两处接点](../secant/loop.md#两处接点的局部读数)的 $P_a$，记 $p_{i,a}=\mathbb E_{\kappa,t} P_a(\kappa e^{s_i+t},e^{s_i+t})$。对于 $0<a<c b$，$c$ 取固定充分小，(2) 给出
$$
        \limsup_i |j(P)-p_{i,a}-2m(P)|
                    \lesssim a/b+b^\rho+b^{1+\rho}/a .               \tag{3}
$$
说明随 $a,b$ 改变的全部系数。

* 将两只端段的读数换成同号和异号的联合双肩。该处 (3) 的费用是 $O(a/b)$，两物理半径已经平均。
* 在[单一开角与割线 (5)、(6)](../secant/slide.md#半径方向的次序)中用已得的相邻角上盖。对任意固定标签紧集，$(X-r)F^+_{b,b}(r,X)$ 与 $[D_*(X)-D_*(r)]/(2\pi)$ 的差有 $O_I(b^\rho)$ 的上极限，$X=R+2r$。在对角，$r F^+_{b,b}(r,r)-g(\log r)/2$ 的绝对值积分也有同一上盖。此处仍用同页 (9) 先支配几何尾。开角换成 $a$ 时后者为 $O_I(a^\rho)$。
* 在[孤立肩的两边夹逼 (5)](../secant/loop.md#一只孤立肩的正弦积分)中，作功的系数为 $b/\tan(a/2)\lesssim b/a$。故孤立肩扣去 $g/2$ 后付 $O_I(b^\rho+b^{1+\rho}/a)$。在[合并两处接触](../secant/loop.md#合并两处接触)中，未读的两段力各再付一次 $O_I(b^{1+\rho}/a)$。剩下 $2U_b$ 按 (2) 换成 $2m(P)$ 即得 (3)。

取 $b=a^{1/(1+\rho/2)}$，得到
$$
            \limsup_i |j(P)-p_{i,a}-2m(P)|\lesssim a^\lambda .
                                                                    \tag{4}
$$

## 短管的误差

对任意固定正 $a$ 和 $0<w<1/2$，有
$$
          \limsup_i\int_{I_i}\int_a^{\pi/2}J_w(e^x,\theta)\,d\theta\,dx
                                     \lesssim_I w^\gamma .          \tag{5}
$$
此处常数不依赖 $a$。由[固定正角上的直臂短接触](pressure.md#固定正角上的直臂短接触)的证明，先令其中的辅助角 $\eta\downarrow0$，此时 $w$ 固定。右边只留下 $X-(2F_{2w}-F_w)$ 的积分上极限。对每个 $Q=S_tP$，有 $e'_Q(0+)=Z_Q(2)$，所以
$$
                Z_Q(2)-C w^\gamma\le e_Q(w)/w\le Z_Q(2).
$$
第一项用[短词递推 (7)](pulse.md#幂次下界和全时间窗)，第二项用凹性。合并相邻两臂的读数即得 (5)。

回到[短弧管的两只上盖 (7)、(8)](pressure.md#固定内切点整段改变活动圆的半径)。直后翼由 (5) 只付 $O(h^\gamma)$。内侧平直余量外的一片用固定内切点的径向导数。其法向速度为 $1-\cos\theta$，原来的权为 $\sin\theta$，故 $a\le\theta\le\pi-a$ 时只付 $\cot(a/2)\lesssim1/a$ 倍的薄片费用。于是[整半圆比较 (10)](pressure.md#两种截角次序)的定量式为
$$
                     \limsup_i(p_{i,a}-B_h(i))
                                 \lesssim h^\gamma+h/a .             \tag{6}
$$
由 (4)、(6)，$j(P)-B_h(P)-2m(P)\lesssim a^\lambda+h^\gamma+h/a$。下界为零，由同页 (11) 先固定 $h$ 再送其角度到零。最后取 $a=h^{1/(1+\lambda)}$，即得 (1)。

## 两场与一组有限间隔

可以用 (1) 在两场间作有号比较。令 $J_h(P)=j(P)-B_h(P)$，则对 $P,Q\in B$，
$$
   \left|2[m(P)-m(Q)]-[J_h(P)-J_h(Q)]\right|\le C h^\sigma .
                                                                    \tag{7}
$$
特别对任意给定精度 $\tau\in(0,1)$，选 $h=c\tau^{1/\sigma}$，$c$ 只须足够小。若一批场的 $m$ 值两两相隔至少 $\tau$，则同一个 $J_h$ 在整批场上两两相隔至少 $\tau$。因此若[势值覆盖一段的紧族](critical.md#一种较弱的静态排除条件)存在，其中每一个非空相对开片在一切充分小的 $h$ 上，都必须容纳至少 $c_V h^{-\sigma}$ 个场，其 $J_h$ 两两相隔 $c_0 h^\sigma$。这里 $c_0$ 可取足够大的固定常数，$c_V>0$ 可依赖该片。这个结论给出一只公共的分辨率，未由此单独排除这样的场族。
