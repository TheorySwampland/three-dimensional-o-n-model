# 固定开角的局部输运不需压强包络

**原格定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。取[方环开缝](../guard/ring.md)及[逐档几何费用 (11)](../selection/bootstrap.md#闭口与局部求和)。本页先用等半径、固定角的表控制直臂，再回到任意一对紧比半径。结果允许[平面选择](../selection/endpoint.md)的整批表预先固定角度。整个论证不要求扣周长圆盘熵有一致下界。

## 结论

沿用[两半径的局部输运](../selection/transport.md#读数)的试验 $\chi,\varphi$ 及 $M,A,W,Z,G_v$，取该处的 $p,c$ 充分小，另要求 $p\le 1/384$。$b,\epsilon$ 均在充分小的固定正数以下。写
$$
                  \mathcal L(b)=1+\log(1+|\log b|).
$$
原始的双肩均值势 $M_b(R,r)$、实角读数 $U_b(\log R,\log r)$ 和幂平均 $H_b(\log R,\log r)$ 满足
$$
 \boxed{\quad
 \sup_{\max(R/r,r/R)\le\Lambda}
     (|M_b(R,r)|+|U_b(\log R,\log r)|+|H_b(\log R,\log r)|)
                     \lesssim_\Lambda \mathcal L(b).
 \quad}                                                             \tag{1}
$$
对固定 $\Lambda$，这些量还给出不限时间的输运。对所有 $t\in\mathbb R$ 和 $\epsilon^{1/16}\le v\le1$，
$$
 \boxed{\quad
 \partial_t M(t,\epsilon)-c A(t,\epsilon)
    \ \ge\ \frac{\pi}2 G_v(t)+\frac{\pi}2W(t,\epsilon)
                  +p Z(t,\epsilon)-C\epsilon^{1/32}.
 \quad}                                                             \tag{2}
$$
这里 $M=[H_\epsilon]_t$ 不含双臂修正。$C$ 可依赖固定试验，角阈值与 $t,v$ 无关。

## 先只看对角

令 $j\ge1,\ n=2^j,\ b_j=\pi/n$。用[同批短边 (3)](sector.md#变分时只付两只截线角)及[固定角的方形基准](work.md#固定角的方形基准)。按[圆盘指数矩 (3)](exponential.md#同一批角矩的两种读法)的记号，截在第 $J$ 级有
$$
 \begin{split}
   |C_J(t)|&\lesssim 1+\sum_{i\ge-i_0}2^{-i}S_{q+i,J},\\
   S_{q,J}&=\sum_{j=0}^J f_j(q-j),\qquad q=\lfloor t/\log 2\rfloor .
 \end{split}                                                        \tag{3}
$$
此处 $C_J=f_{2^J}(t)+2^{J+1}A_{b_J}(t-J\log2)$ 中的 $f_{2^J}$ 是多边形熵，$S$ 中的 $f_j$ 是角矩分段。第一式只把相邻多边形的比较做到所需边数。$C_1$ 由[每档结论 (11)](../selection/bootstrap.md#闭口与局部求和)有界，所有半圆盘、截线角和固定比例的费用也都可以取常数。负 $q$ 可用同一证明或单点上界。

有
$$
                   S_{q,J}\lesssim 1+\log(1+J) .                     \tag{4}
$$
确实按[区间移位](exponential.md#从一侧的区间移到另一侧)，将权 $w_{m,k}=f_k(m)-f_{k+1}(m)$ 的右区间长度截到 $1+\min(k,J)$。按 $l=\min(k,J)$ 所在的二进档 $N\le l<2N$ 求和。须 $q-2N\le m\le q$。对充分大 $N$，每个权都在 $s\in[m-\lfloor N/4\rfloor,m]$ 所对应的左区间和 $T_s$ 中出现。于是这一档至多为
$$
                    \frac C N\sum_{s=q-3N}^q T_s\lesssim1,
$$
由[同一阶梯 (4)](exponential.md#同一批角矩的两种读法)。小的 $l$ 只有固定多个 $m$，用 $f_0(m)\lesssim1$。这就给 (4)。

由[等半径公式 (2)](work.md#作功的一致公式)，
$$
             |M_{b_J}(R,R)-C_J(\log R)|\lesssim1
$$
对充分大 $J$ 共同成立。两边用的角矩上端 $R\tan(b_J/2)$ 与 $R/2^J$ 之比有界且远离零，两者之间只付一次 $l^2B_0(l)\lesssim1$。对任意小角 $b$ 再用相邻两级及开角单调。按 $p z^{p-1}dz$ 在 $b z$ 上平均仍只付 $C_p\mathcal L(b)$，因为 $\mathcal L(bz)\le\mathcal L(b)+\mathcal L(z)$。这证明了 (1) 中 $R=r$ 对 $M_b,H_b$ 的断言。

## 在一张固定表内吸收双臂误差

固定 $0<\alpha\le1/8$，用 $\bar f=K_\alpha*f$，$K_\alpha(u)=(\alpha/2)e^{-\alpha|u|}$。记
$$
  \mathcal J_p(t)=\int_0^{\pi/2}\min(\theta^p,1)J_\infty(e^t,\theta)\,d\theta,
        \qquad E(t)=E_{e^t}(e^t) .
$$
此处的角幂读数是[径向多边形 (2)](../action/polygon.md#角读数)中的 $Z_p$，与 (2) 的带权余量 $Z$ 分开。由[全尺度周期压强](../cofinal/bound.md)及几何费用 (11)，该多边形结论所用的 $V,H_j,X$ 均有共同常数上盖。$Y$ 的线性前缀界及负时间的单点界给各处所需卷积有限。于是
$$
           \bar E(t)\lesssim_\alpha 1+\overline{\mathcal J_p}(t),
       \qquad
           \overline{F_v}(t)\lesssim_\alpha
                       v^{-1/4}(1+\overline{\mathcal J_p}(t)).        \tag{5}
$$

把[两半径输运 (2)](../modular/angle.md#真实格点读数)只用于 $x=y=t$，开角 $\epsilon$ 固定。该处末段的 $p\epsilon^{2/3}E$ 项只来自开角移动，速度零时无需此项。其余负项除条带率外只有 $p\epsilon X$ 和 $p\epsilon^{1/8}V_*$，均一致有界。由[双臂原始函数 (2)](../modular/variation.md#幂平均)，可写为
$$
 \begin{aligned}
    \frac d{dt}[H_\epsilon(t,t)+B_\epsilon(t)]
               &\ge \pi Y_\epsilon^{\rm ret}(t)-C,\\
       0\le B_\epsilon(t)&\le C p\epsilon^{2/3}E(t),
     \qquad Y_\epsilon^{\rm ret}\ge\tfrac12\mathcal J_p .
 \end{aligned}                                                       \tag{6}
$$
$B_\epsilon=2K L_\epsilon^*$ 是该处修正项，与[局部输运的包络](../selection/transport.md#读数)不同。保留的权至少为 $\tfrac12\min((\theta/\epsilon)^p,1)$。

以 $K_\alpha$ 平均第一式，左边分部积分，使用 $|K_\alpha'|\le\alpha K_\alpha$ 和已证对角上盖，得到
$$
       \overline{Y_\epsilon^{\rm ret}}(t)
              \le C_{p,\alpha}\mathcal L(\epsilon)
                          +C_\alpha p\epsilon^{2/3}\bar E(t).
$$
可先乘紧支截断再放大支撑，核乘绝对值可积由 (5) 和对角上盖保证。固定一只充分小的 $\epsilon$，代入 (5) 并吸收 $\overline{\mathcal J_p}$，随后再允许角度改变。得到
$$
 \boxed{\qquad
       \sup_t(\bar E+\overline{\mathcal J_p})(t)<\infty,\qquad
       \sup_t\overline{Y_\epsilon^{\rm ret}}(t)
                              \lesssim_{p,\alpha}\mathcal L(\epsilon).
       \qquad}                                                       \tag{7}
$$
没有对未截角的 $Y$ 作一致有界假设。

## 两个任意紧比半径

记 $\mathcal U_\lambda$ 为[单肩误差 (3)](../modular/solo.md#平均选择角段的下端)的 $U_\lambda$。该式的远处读数至多 $128\int_{\lambda/128}^{\pi/2}J_\infty\,d\theta$，用 (7) 在 $\epsilon=\lambda/128$ 估计。含 $\theta^{1/12}$ 的项用 $\mathcal J_p$。由此
$$
             \sup_t\overline{\mathcal U_\lambda}(t)
                                  \lesssim\mathcal L(\lambda).
$$
由[静角的半径方向 (3)](../modular/angle.md#半径方向)，
$G_b(R)\ge-C(1+\mathcal U_{2b}(\log R))$。因此用[单个半径的变分 (1)](../modular/fillet.md#公式)，在半径对数增加不超过 $\log\Lambda$ 时，$M_b$ 之降幅至多为 $C_\Lambda\mathcal L(b)$，因为作功非负，核在固定紧段有正下界。从较小半径对角走到 $(R,r)$ 再走到较大半径对角，两端便夹出 (1) 对 $M_b$ 的界。$H_b$ 取幂平均即可。$U_b$ 用
$$
              M_b(R,r)\le U_b(\log R,\log r)
                               \le 2M_{2b}(R,r)-M_b(R,r),
$$
由开角单调即得。必要时把角上限减半。这完成 (1)。

## 真实割线少掉的小角

沿用[割线 (1)](../modular/secant.md#割线)的 $L_{\epsilon,v}$，只须角权 $0\le m_\epsilon\le1$ 和 $1-m_\epsilon(\theta)\le\epsilon/\theta$。有
$$
      \sup_t\overline{L_{\epsilon,v}}(t)
         \lesssim_\alpha\epsilon^{1/32}
                 \qquad(\epsilon^{1/16}\le v\le1).                  \tag{8}
$$
为此取 $n=\lceil\epsilon^{-1/4}\rceil$，$\phi=\pi/(2n)$，$\eta=\epsilon^{3/4}$。$\epsilon$ 充分小时，$n\ge10^7$，$n v\ge10^3$，$\eta\le\phi/2$。先去掉 $\theta>\eta$，由 (5)、(7) 只付 $C(\epsilon/\eta)v^{-1/4}$。相对臂长 $0<w<10^3/n$ 的整段积分是 $E_{e^t}(10^3 e^t/n)$，除以 $v$ 和卷积后至多 $C n^{-3/4}/v$。

在其余臂长上，按[小角的积分 (4)](../modular/secant.md#小角的积分)，有
$$
      R_\eta(w,\cdot)\le 2G_{n,w}+2\eta W_{n,w},
      \qquad
      \overline{G_{n,w}}\lesssim_\alpha\frac{n^{1/4}\log(nw)}{nw},
      \qquad
      \overline{W_{n,w}}\lesssim_\alpha n^2 .
$$
最后一项由[公共顶弧 (2)](../modular/shelf.md#公共顶弧)在任意长 $\log2$ 的时间窗成立，将各窗按核求和。$V$ 有界，且 (7) 给 $\bar E$ 一致上盖，所以 $E$ 的位移不再产生额外幂。

中间一项用[径向与横向比较 (4)–(7)](../action/polygon.md#横向延长的代价)给出的较强径向下界。具体地，在 $q_+$ 的径向积分中，令 $z$ 从 $0$ 到 $L=\log(q_+/e^t)=\log(nw/12)$，实际相对长度为 $u=2\tan\phi(e^{L-z}-1)\ge c(L-z)/n$。整角的 $R(u,\cdot)$ 随 $u$ 不增，由 (5)、(7) 和割线给出
$$
              \sup_t\overline{R(u,\cdot)}(t)
                       \lesssim 1+u^{-1/4}\qquad(u>0).
$$
故下界中的负部只付
$C n^{1/4}\int_0^L(1+(L-z)^{-1/4})\,dz$，其中 $n^p\mathcal J_p$ 同样已计。另一端 $q_-$ 的径向上界只付 $C\log(nw)(1+\mathcal L(4\phi))$，由上一节的单肩估计。横向比较再除以 $nw$ 即得。这里沿用[任意臂长](../modular/secant.md#小角的积分)的尺度条件，因为只在 $nw\ge10^3$ 上使用，两个端点都大于 $e^t$。

合起来，左边至多
$$
 C\left(\frac{\epsilon}{\eta}v^{-1/4}+
        \frac{1+\log^2(nv)}{n^{3/4}v}+\eta n^2\right),
$$
这证明 (8)。顺便对单个 $w\ll1$ 取 $n=\lceil w^{-2}\rceil$、$\eta=n^{-3}$，其余角用 (7)，得整角 $\sup_t\overline{R(w,\cdot)}(t)\lesssim\mathcal L(w)$。再按 $0<w<v$ 平均，
$$
                       \sup_t\bar F_v(t)\lesssim\mathcal L(v).       \tag{9}
$$

## 固定一列开角

回到[同一张表的斜率 (4)](../selection/transport.md#同一张表的斜率)。沿用该处对全部标签取平均、对时间平滑的证明。修正项的导数和开角移动均只付 $C p\epsilon^{2/3}$ 乘以 $E$ 在固定窗的积分，由 (7) 一致有界。其余代价由 $V_*,X$ 支付，删角用 (8)。这就证明 (2)。

因此在[全格距选择](../selection/endpoint.md#三项条件与选择)中可取
$$
       \epsilon_i(t)=a_i=\eta v_i^{16},
       \qquad
       \sup_{t\in\mathbb R,\ 0<b\le\epsilon_*}M(t,b)<\infty .
$$
上界由开角单调和 (1) 的固定角版本得到。在仍假设该文 (1) 的割线下极限时，[固定角端点 (5)–(9)](../selection/endpoint.md#只比较固定开角)中的 (6) 可以全部删去。证明取 $\epsilon_i=a_i$，仍按给定速度从 $a_i$ 缩到 $a_{i+1}$，沿途用 (2) 代替该处的包络估计。仍须该节对 $d_i$ 可和性的假设，或另有对端点的直接比较。若只用该文第一节的平静取等，则无须可和性，且同表的两列中心从一开始就使用同一角。这里没有由 (9) 推出任意晚的割线下极限，也没有识别同场端点的物理势值。
