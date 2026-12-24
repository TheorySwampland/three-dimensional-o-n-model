# 以大圈的出行代替两端分开的跨盒桥

**研究推导，待复核。** 三维最近邻、固定有限 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$。沿用[二荷纪录](../twoplane/regular.md)的记号 $F,g,K,b,q,X$，固定 $3/2<\rho<3$，
$$
    B(s)=\max_{1\le l\le s}(l/s)^\rho b_l,\qquad
    m(s)=s^3 B(s),\qquad m_s=s^3 b_s .
$$
本页的外尺度 $R$ 是任意充分大的二进宽纪录，即 $B(R)\le C_0 b_R$。估计均可先在充分大的偶周期图上使用，固定 $R$ 及全部有限几何和次数后让周期趋于无穷。不要求 W。

## 两种跨盒实验

在[普通桥的实际时间](../traceaxis/active.md#普通链的绝对时间)上，有下列两种选择。

* 开桥如[原筛选](../twoplane/cut.md)，从 $w=-D_0 R e_1$ 至 $w'=D_0 R e_1$，切口域 $\mathcal D_R$ 是该页的直角盒。置 $a_R=g_R$，高度取 $x_1$。
* 根闭桥从 $w=0$ 至 $w'=0$，仍是普通桥 $\mu_{00}$，不乘额外圈因子。置 $a_R=b_R$，高度取 $h(x)=|x|_\infty$，切口域 $\mathcal D_R=\{R\le h(x)<2R\}$。

两种情形均可按[一枚时间切口 (2)](../twoplane/cut.md#跨盒桥)在切口以前筛选。每个势只支在严格高于切口的位置，允许在每一层保留软底权。也允许只对到达切口之前某一停时以前的部分加势。于是
$$
    \boxed{\quad
       P_0\lesssim a_R m_R,\qquad P_{\rm fin}\gtrsim a_R R.
    \quad}                                                        \tag{1}
$$
空档不用改测度。特别是两种实验的总代价上界同为 $\log_2 m_R-\log_2 R+O(1)$。闭桥的高度在棱处无须可微。对任一 $b$，选使 $h(b)=e\cdot b$ 的带号坐标轴 $e$，则 $h(y)-h(b)\ge e\cdot(y-b)$。因而可沿一个朝外坐标轴使用前方锥，也可先按给出最大值的面分组。

还有一个共享的高矩界。取盒 $D$ 边长 $s\le C R$，各点离 $w,w'$ 均在 $[cR,C R]$ 内，不要求 $s$ 为纪录。对任意实数 $p\ge1$ 有
$$
      \boxed{\qquad
            \int T_D^p\,d\mu_{ww'}
                 \lesssim_p
                \min\left\{a_R,\ \frac{g_R^2}{g_s}\right\}m(s)^p .
          \qquad}                                                 \tag{2}
$$
这里 $T_D$ 指整条桥在 $D$ 的实际时间。当 $s\asymp R$ 时，闭桥的 $a_R$ 一项给出 $b_R m_R^p$。当 $s\ll R$ 时，开桥的第二项在第一次时间切口的单位下只多一个荷比，见下文 (5)。即使 $\rho\ge3/2$，也不需要用二荷二点的近距可积性。

## 分离标记和任意高次

在本节把 $C(\cdot)$ 用作[平面标签表](../../large-charge/labelexchange.md)的质量，常数另计。若 $x_1,\ldots,x_j\in D$ 相互至少相距 $l$，$1\le l\le s$，给各点一枚正或负二荷，且 $\sum_i\sigma_i=1$，则
$$
      C\Big(2\sum_i\sigma_i x_i-w-w'\Big)
           \lesssim_j \min\left\{a_R,\frac{g_R^2}{g_s}\right\}B(l)^j .
                                                                    \tag{3}
$$
第一项在闭桥把 $-2w$ 计成一枚离开内区的二荷，开桥计成两枚互离的普通端，用[分离多点 (1)](../twoplane/envelope.md#分离多点)即可。若 $l$ 超过远腿到内区的最短距离，把 $l$ 再缩小固定倍数。

说明第二项。$s\ge c'R$ 时由外纪录的固定倍率比较，$g_s\asymp g_R$，第一项已足够。$s<c'R$ 时按[同号远腿的逐腿证明](../arrival/remote.md#任意固定数目的同号远腿)给每根远腿赋权 $W=g_R/\sqrt{g_s}$。这里只用分离位置，没有内窗腿。列出无需内端可积纪录的细节。对内区任意位置 $y$ 及辅助位置，$F(w,y)\lesssim g_R$。在 $x$ 处取辅助距离 $t\le s$，若 $|x-y|_\infty\ge t$，则有
$$
      H_{wy}(x)\lesssim g_R B(t),\qquad
      H_{ww'}(x)\lesssim g_R b_R\lesssim W^2 B(s).
$$
前式用[一远一近 (3)](../twoplane/regular.md#结论)，取 $c'$ 充分小。后式先用[外纪录处的上界](../twoplane/envelope.md)，再用 $q_R\lesssim B(s)/g_s$。两根同点的远腿也满足这一上界。于是前式可付 $W$、普通端的权和 $B(t)$，普通端的权至少是 $\sqrt{g_s}$ 的固定倍数；后式可付 $W^2$ 和 $B(t)$。在[逐腿递推](../../large-charge/tensorhardy.md#从标签交换到逐腿权)中所有远腿同号，互不配对，交换只另加内区的辅助偶极。上述三式正是所需的普通配对及一枚二荷与两普通端的额外情形。内区权用[首次满足倍增的选择 (3)–(4)](../twoplane/envelope.md#分离多点)给每枚二荷 $O(B(l))$，常数可依赖固定阶数。在 $l$ 有界时也可拆开所有内区标签，普通配对直接给出 $O(g_R^2)$。这证明 (3)。

用 $M$ 表 (3) 右边取小值的因子。由一次切口有更具体的
$$
      \int T_D\,d\mu_{ww'}
       =\tfrac12\sum_{x\in D} H_{ww'}(x)
       \lesssim s^3 a_R b_R\lesssim M m(s).                        \tag{4}
$$
在闭桥 $H_{ww}(x)=K(x-w)$。在末个不等式，$b_R\lesssim B(s)$ 由外纪录及固定倍率比较即得，$g_R b_R\lesssim g_R^2 B(s)/g_s$ 用同一单向荷比。

取充分大的奇数 $j$，满足 $j(3-\rho)>3$。将 $D$ 逐层沿各轴等分 $L$ 份，格点数允许相差一。记第 $i$ 层盒边为 $d\asymp s/L^i$，
$$
               U_i=\sum_{E\ {\rm 在第}\ i\ {\rm 层}}
                          \int T_E^j\,d\mu_{ww'} .
$$
沿用[分格自洽](../twoplane/weak.md#分格自洽)。给定路径，从 $E$ 内的时间独立均匀取 $j$ 枚标记。若有至少一半的概率使某对距离小于 $d/L$，则有半径 $d/L$ 的球承载至少 $c_j$ 比例的时间，因而有一个子胞承载至少 $c'_j$ 的比例，常数与 $L$ 无关。否则用两倍的分离标记积分作上界。按行进次序切开，交替放正负二荷，首尾为正，放开接合限制，用 (3)。因此
$$
          U_i\le C_j U_{i+1}+
                   C_{j,L} M (s/d)^3 d^{3j} B(d)^j .
$$
到 $d=O_L(1)$ 时用 $T_E^j\lesssim_{j,L} T_E$ 及 (4) 界 $U_i\lesssim_{j,L} M m(s)$。因为 $B(d)\le(s/d)^\rho B(s)$，且 $m(s)\gtrsim s^{3-\rho}$，选 $L^{j(3-\rho)-3}>2 C_j$ 后求和即得 $U_0\lesssim_j M m(s)^j$。与 (4) 插值得 (2)。

## 根闭桥的首越

开桥的 (1) 由[原证明](../twoplane/cut.md#总代价)给出。闭桥的 $P_0$ 用 (4) 覆盖有限个盒即可。取 $E$ 为以 $3R e_1$ 为心、边长 $\epsilon R$ 的盒。由[轴点邻域的反射差](../../large-charge/endpointspread.md)及外纪录固定倍率的二荷比较，$\epsilon>0$ 可取到使 $K(x)\gtrsim b_R^2$ 于 $x\in E$。因而
$$
       \int T_E\,d\mu_{00}\gtrsim b_R m_R,\qquad
       \int T_E^2\,d\mu_{00}\lesssim b_R m_R^2 .
$$
用 (2) 的第一项即得次式。Cauchy 给 $\mu_{00}\{T_E>0\}\gtrsim b_R$。故每个整数 $R\le h<2R$，从根起的第一次到达该高度存在的质量至少为 $c b_R$。在周期盒中只须在首越以前使用以根为心的坐标，周期取得充分大。

现在只保留到此首越的记录，不再要求后段进入 $E$。首越点此前未访问，当前平方半径仍为一。按[首越的停留时间下界](../twoplane/cut.md#总代价)，条件于到达记录和入步、给定真实终点为根时，此次停留的条件均值至少为固定正常数。各个首越的停留时间互不重叠，严格高于切口的测试都不起作用。求和得 $P_{\rm fin}\gtrsim R b_R$，证明 (1)。

## 对已经选过的切口

给定可依赖整条桥的任意权 $0\le J(\gamma,t)\le1$，可另外包含独立随机变量。记
$$
         d\pi_J= \mathbf1_{\{I_t\in D\}} J(\gamma,t)\,dt\,d\mu_{ww'},
        \qquad H=\frac{\|\pi_J\|}{s^3 a_R b_R}>0 .
$$
则每个 $p>0,\ \epsilon>0$ 都有
$$
   \boxed{\quad
     \frac1{\|\pi_J\|}\int\left(\frac{T_D}{m(s)}\right)^p d\pi_J
       \le C_{p,\epsilon}
           \left[\frac1H
                \min\left\{\frac{B(s)}{b_R},
                       \frac{g_R^2 B(s)}{g_s a_R b_R}\right\}
           \right]^\epsilon .
         \quad}                                                     \tag{5}
$$
用大于 $p/\epsilon$ 和 $p$ 的固定阶 $j$，删掉 $J$，按 (2) 估 $T_D^{j+1}$，再对归一化的 $\pi_J$ 取幂平均。方括号有一致正下界，因 (4) 及 $H$ 的定义。左边的 $T_D$ 也可换成切口以前或以后的时间，或使用固定倍数放大后的盒，只须放大后仍离两端有相同量级的间隙。按不重叠的等大切口胞求和后，若每个胞使用自己的固定倍数放大盒，(5) 仍成立，$H$ 用各胞的算术平均。证明同样在归一化以前求和，容许个别胞零质量。

特别在开桥、$s$ 也为宽纪录时，方括号至多 $C q_s/(H q_R)$；闭桥一律至多 $C(R/s)^\rho/H$。任意小的幂是一次使用的上界。若在每一段都以相对原始质量的 $H$ 支付，则费用仍会重复，不能把 (5) 当作[逐段保留率](../twoplane/budget.md#只要求在二荷纪录末端有总余量)。
