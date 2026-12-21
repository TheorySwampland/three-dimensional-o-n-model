# 用一条弱外链的交错控制两条弱外链的同点项

**研究推导，待复核。** 用[两枚弱端](pair.md)及[小集估计](sparse.md)的三维临界自由 XY 假设和 $r,D,n,A,H,B$。要求 $D$ 的充分大固定倍数内全部边未动，$w_1,w_2$ 在 $D$ 外。用 $J$ 中的实际方差定标
$$
  \sigma^2=\left\langle\left|\sum_{a\in D} z_a\right|^2\right\rangle_J
               \asymp n^2 g_r,\qquad
    M=\sigma^{-1}\sum_{a\in D}z_a,\qquad
    d=1-\tfrac12\langle |M|^4\rangle_J .
$$
$0\le d\le1$。回忆
$$
  H=\int (T_D/m_r)\,d\mu,\qquad B=\mu\{T_D>0\},\qquad
  A\asymp\langle M^2\bar z_{w_1}\bar z_{w_2}\rangle_J .
$$
$\mu$ 是普通 $w_1,w_2$ 桥，$T_D$ 是实际时间。$A,H,B$ 同时允许很小。这里将 $H$ 留在[相对矩 (1)](pair.md#结论)右边所费的量换成磁端响应与真实命中的组合。

## 结论

对任意 $0<\eta<(3-\rho)/3$ 及所有充分大的奇数 $p$，每个 $K\ge1$ 都有
$$
 \boxed{\qquad
     H\ \lesssim_{p,\eta}\
          K^{p/(p-1)} A+(K^{-1}+d^{1/4})^\eta B .
 \qquad}                                                           \tag{1}
$$
因而对任意 $\epsilon>0$，若 $d$ 充分小则
$H\le C_\epsilon A+\epsilon B$，无论两枚弱端相距多远或是否重合。更具体地，可取任意 $0<\theta< (3-\rho)/(6-\rho)$ 和充分接近 $(3-\rho)/3$ 的 $\eta$，有
$$
     H\lesssim_{\theta,\eta}
            A+A^\theta B^{1-\theta}+d^{\eta/4} B .                 \tag{2}
$$
取 $A<B$ 时在 (1) 中平衡 $K$，否则取一。若 $A=0$ 则令 $K$ 趋于无穷。式 (1) 的线性形式允许按任意共同外部历史积分，$d$ 可用该批图上一致上界。

## 一个点上的系数

以下省略下标 $J$。固定 $x\in D$，令
$$
 \begin{aligned}
       h&=\langle M\bar z_{w_1}\rangle,&
       l_x&=\tfrac12\langle z_x^2\bar M^2\rangle,\\
       p_x&=\langle z_x^2\bar z_{w_1}\bar M\rangle,&
       u_x&=\tfrac12\langle z_x^2\bar z_{w_1} M\bar M^2\rangle,\\
       a_x&=\langle z_x^2\bar z_{w_1}\bar z_{w_2}\rangle,&
       v_x&=\langle z_x^2\bar z_{w_1}\bar z_{w_2}M\bar M\rangle .
 \end{aligned}
$$
这些量都非负。对任意有限图和非负磁窗均有
$$
                    \boxed{\quad a_x(u_x-p_x)
                                  \le p_x(v_x-a_x).\quad}           \tag{3}
$$
事实上给上述两张带 $z_x^2$ 的表各加 $s M+t\bar M$ 指数源，弱端分别用第一枚及同时用两枚。由[带荷根交错](../../large-charge/uniformtilt.md#保留两侧的交错)，后者除以前者在 $\Re s,\Re t>0$ 时实部非负，因只加一枚负导数。这一步允许独立的 $s,t$，由所引多元稳定多项式直接特化。两者的比在 $st$ 小时为
$$
       \frac{a_x+s t\,v_x+O((st)^2)}
                      {t\left(p_x+s t\,u_x+O((st)^2)\right)} .
$$
先取连通图、$p_x>0$，令 $t$ 从右侧趋于 $\mathrm i$，再令 $s>0$ 趋零。实部的一次项非负正是 $p_x v_x-a_x u_x\ge0$。一般图用连通逼近，所得无分母不等式仍成立。

用实际时间切口，可得
$$
               v_x-a_x\le\frac{2}{\sigma^2}\int\Theta_x\,d\Pi .
                                                                    \tag{4}
$$
将正二荷的两枚腿相接。若它在两弱端之间，另一路连接 $M,\bar M$，先读有标记的一链，余下磁窗至多一。若它在一个弱端和 $\bar M$ 之间，另一个弱端连接 $M$，则在切口反向后是 $\Pi$ 的两条链中一条带一访。两种弱端选择正好由两链时间之和支付。系数二来自切口标签。此处和下节均用[带符号切口 (2)](../branch/cumulant.md#带符号的格点恒等式)，窗口中的普通端可与切口重合，外腿标签仍分开。

## 把一次扩充的损失在全部标记点上求和

有
$$
 \begin{aligned}
       \sum_{x\in D}p_x&\lesssim h m_r,\\
       L_x=p_x+h l_x-u_x&\ge0,\qquad
                     \sum_{x\in D}L_x\lesssim d^{1/4}h m_r.         \tag{5}
 \end{aligned}
$$
第一式是从 $w_1$ 向 $M$ 的普通桥实际时间一次矩乘二，用[单弱端矩 (2)](../interiorbox/power.md)。为证第二式，取一条弱链 $w_1$ 至 $M$，另加一条普通 $M,\bar M$ 近链，在同一份图上保持该配对，写为 $\Lambda$。其总质量是 $\frac12\langle M^2\bar M\bar z_{w_1}\rangle$，故由[同号一致扩充 (1)](../../large-charge/uniformtilt.md#有限图估计)有
$$
                      (1-\sqrt d)h\le\Lambda(1)\le h.
$$
给定弱链，剩余近链质量至多一。给定近链，剩余弱链质量至多 $h$。这些是[删链后的边缘上界](../branch/erasure.md#份额和剩余真空)，两端各自保留剩余半径。

在 $\Lambda$ 的弱链和近链上分别记实际时间为 $T^{\rm w}_x,T^{\rm m}_x$。有
$$
             u_x=\int(2T^{\rm w}_x+T^{\rm m}_x)\,d\Lambda .
$$
在 $u_x$ 的插入中若 $x$ 位于弱链，另一个负端来自两枚 $\bar M$ 中的一枚，共两种选择，抵消定义中的 $1/2$。若在近链，两枚 $\bar M$ 都用在这条链上，只剩切口因子二与 $1/2$ 抵消。故在两个边缘分别恢复全部质量后得到 $p_x+h l_x$，差即 $L_x\ge0$。两个边缘丢失的质量各至多 $\sqrt d\,h$。在 $x$ 上求和后用 Cauchy，恢复的两份边缘的 $D$ 内时间二次矩均至多 $C h m_r^2$，即得 (5)。弱链用上述单弱端矩，近链用[允许标记与两端在同一盒中的高矩](../branch/cumulant.md#去掉符号结论的几何限制)。后者对改图亦成立，分格中的奇数分离切口以 Ginibre 放大到全格，归一方差仍与全格可比。

## 近链在固定点的标记量

这里需要的是
$$
                         \min_{x\in D} l_x\gtrsim b_r.              \tag{6}
$$
说明在角落的点也可这样用[单个标记的内盒下界 (3)](../interiorbox/mark.md#固定标记点的局部两腿)。在 $D$ 内取两座边长为小固定倍数 $r$ 的盒，彼此及与 $x$ 各相隔至少 $c r$，两盒距 $D^c$ 亦至少 $cr$。这些盒可依赖 $x$。在全格另令标记遍历 $x$ 周围半径 $c r/8$ 的盒，允许暂时越出 $D$。由[合格壳三点下界 (1)](../../embedding/association/harmonic-bridge.md#结论)，三组求和至少 $c' n^3 g_r b_r$，半径可用不超过 $r$ 的最大二进数。把三组都放在大固定倍数的自由盒中，保留没有出大盒的普通桥，仍有一半的总量。具体地，出大盒质量由[六面比较](../mirror/window.md#穿过窗口与绕开窗口)及轴值降幅压到任意小的 $n^2 g_r$ 倍数，时间误差用上一节的近链二次矩和 Cauchy。保留步列删去外边后权不降。选标记和至少为 $c'' n^2 g_r b_r$ 的一点，将整座自由盒平移使该点落在 $x$。两端小盒仍在 $D$ 内。用 Ginibre 恢复至 $J$ 再除以 $2\sigma^2$ 即得 (6)。有限多个小尺度可用 $D$ 内端点都取 $x$ 的项。

## 只在小集上用实际命中

若 $h=0$，则 $w_1$ 与 $D$ 不通，结论直接成立。否则把满足以下任意一项的点列入 $E$，
$$
          p_x>K b_r h,\qquad L_x> h l_x/2 .
$$
由 (5)、(6) 得 $|E|/n\lesssim K^{-1}+d^{1/4}$。在其余点 $u_x-p_x\gtrsim b_r h$，(3)、(4) 给 $a_x\lesssim K\sigma^{-2}\int\Theta_x\,d\Pi$。用[双弱端矩 (1)](pair.md#结论)和零次矩插值，
$$
  \frac1{2m_r}\sum_{x\in D\setminus E} a_x
                  \lesssim_p K A^{1-1/p}(A+H)^{1/p}.
$$
在 $E$ 上用[小集一次矩 (2)](sparse.md#小集在双弱端时间矩中的费用)，得
$$
      H\lesssim_{p,\eta}(A+H)^{1/p}
          \left(K A^{1-1/p}+
                 (K^{-1}+d^{1/4})^\eta B^{1-1/p}\right).
$$
$H\le A$ 时 (1) 已成立，否则约去 $H^{1/p}$，升至 $p/(p-1)$ 次幂即证。

若所用图在 $D$ 的扩大盒中保持自由临界耦合，且扩大倍率与 $r$ 均趋于无穷，则 $d\to0$ 一致成立。近链在全格的两链总质量在 W 下饱和；只留下两链都不出扩大盒的步列，损失由近链各自的边缘及六面上界控制。改图权对这些步列只增，且二点、四点各有全格上界。立方窗可由光滑窗包络，W 给出包络的 Wick 总亏损趋零，逐点非负亏损即可转回立方窗。这一推论仍允许小于全部先验量级的外端响应。
