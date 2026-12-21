# 固定完整倍率下从局部放大恢复终点壳

**研究推导，待复核。** 三维临界自由 XY，假设 W 且无纯接触子列。$s\to\infty$ 为二进半径，要求某个固定 $\eta>0$、$C<\infty$ 下
$$
                X_l/X_s\le C(l/s)^{1+\eta}\qquad(1\le l\le s).
                                                                      \tag{1}
$$
沿一、二荷共同极限列，用[磁链](../branch/identity.md)的 $G,K,\alpha$。记 $N=s^3$。本页用一座边长 $O(s)$ 的格胞 $D$，要求充分大**固定**倍数盒完整，外部 $0\le J\le\beta_\chi$ 任意，外端 $w$ 在该大盒之外。记 $h_b=G^J_{wb}$，$H=\sum_{b\in D}h_b>0$，$d\nu=H^{-1}\sum_{b\in D}d\mu^J_{wb}$。位置 $B=b/s$ 或标记位置先以同一中心为原点。$\mathcal T$ 为从 $w$ 开始、用 $m_s=s^3 b_s$ 作单位的实际时间测度。$f$ 为支在 $D/s$ 内的固定非负光滑紧支终点测试，有固定边界余量。以下所有上界也可对这种图的任意混合使用。

## 需要的大倍率情形

先说明在 (1) 下，完整倍率趋于无穷时，[弱端全部有序时间矩](../interior/renewal.md)仍成立。由[荷比 (7)](../spectrum/transfer.md#普通二点与荷二的区间比较)取某个 $3/2<\rho<2$，使
$$
         g_l/g_s+b_l/b_s\lesssim (s/l)^\rho\qquad(l\le s) .           \tag{2}
$$
故[磁链](../branch/identity.md)适用。列出原推导中用尺度指数之处。

* [响应和二访上界](../interior/entrance.md#可再放大的小尺度)已经给出对任意此类 $\rho$ 的版本。尤其[一访](../interior/response.md)中短距求和及相对矩可直接用[任意阶相对矩 (2)](../interiorbox/power.md)，不需固定 $7/4$。在[二次式](../interior/polynomial.md)中两枚近磁腿的时间高矩也用同式或[分格递推](../branch/erasure.md#时间矩的界)，按任意 $\rho<2$ 可用。其余的分离上界、固定普通源的相对插入及近链交换不改变。
* [根闭迹截断](../interior/root.md)只用 $\rho<3$。故[对称余项](../interior/symmetric.md)、[三枚二荷](../interior/third.md)中加入真空二荷对和估计分离标签的方法不变。前者的余项只在分离处使用，不需[删圈](../interior/loop.md)的非分离估计。若也用该估计，其末节的近对角上界改为 $O((l/s)^{2(3-\rho)-2})$，仍趋零。[终点壳](../interior/shell.md)、[三壳](../interior/signal.md)及[等号](../interior/equality.md)只需 $2\alpha^2 G^2\le K\le4\alpha^2G^2$、相对高矩与全格的有序二标记，后者由[有序矩](../process/order.md)和[$\rho<2$ 的停后体积](../ratio/volume.md)给出。
* 在[按短偶极分层](../interior/adaptive.md)中，$l=\lfloor s d^{1/40}\rfloor$ 使 $g_l/g_s\lesssim d^{-2/40}$，代入其 (7) 仍至多 $C d^{1/4}$。最大胞时间用 $m_l/m_s\lesssim (l/s)^{3-\rho}$ 及充分大固定阶，仍为 $O(l/s)$。该页只要求固定完整倍率。于是[最后一标记](../interior/renewal.md#把最后一枚缩到真实终点)证明照用。

## 任意有限个固定倍率的壳

取非负光滑概率窗 $\varphi$ 支在 $1<|z|_2<2$，$\varphi_t(z)=t^{-3}\varphi(z/t)$，$I_t=\int\varphi_t G$。写
$$
                Z_t=\frac{\mathcal T(\varphi_t(\cdot-B))}
                                    {\alpha I_t}.
$$
存在二进 $d\downarrow0$ 的一列，在任何上述固定完整倍率的图上有
$$
   \boxed{\quad
      \limsup_{d\downarrow0}\limsup_{s\to\infty}
       \int f(B)\left|\frac1m\sum_{j=1}^m Z_{d2^{-j}}-1\right|^2d\nu
                        \lesssim_f 1/m\qquad(m\ge1) .
   \quad}                                                           \tag{3}
$$
所有 $s$ 上极限都指原来的共同极限列。每个固定阶还有
$\sup_{t\in(0,t_0)}\limsup_s\int f(B)Z_t^p\,d\nu<\infty$
（二进 $t$），同[三壳的相对矩](../interior/signal.md#三个比例下的上界)，把终点分到 $ts$ 级小胞，使用近端相对矩和有限重叠，取极限时 $\sqrt{K(t)}\lesssim G(t)\asymp I_t$。

选择 $\rho<\rho'<2$。在每个趋小的二进上限以下最大化 $d^{\rho'}\sqrt{K(d)}$，取出所需 $d$。由 (2) 小倍率尾可一致去掉，故对每个所选 $d$ 及充分大 $s$，尺度 $ds$ 上 (2) 可用指数 $\rho'$ 及独立于 $d$ 的常数。这里对 $g$ 亦可用 $q_{ds}\lesssim q_l$ 于 $l\le ds$。这正是[局部放大 (3)](../interior/entrance.md#可再放大的小尺度)。用 $ds$ 作长度，二点、链系数为
$$
        G^{[d]}(z)=G(dz)/G(d),\qquad
        \alpha^{[d]}=\alpha G(d)/\sqrt{K(d)} .
$$
先在原列取极限再令 $d\to0$ 时，进一步抽取这两项的极限即可。实际时间要乘 $m_{ds}/m_s\to d^3\sqrt{K(d)}$，因而 $Z_{d u}$ 恰换为小尺度上同一公式定义的 $Z_u$。为用前节的大倍率结论，只需 (2)，且由 (2) 和 $X_l\asymp l^3g_l$ 可回到 (1) 中的某个正 $\eta$。

说明局部应用后怎样对真实终点求和，避免把 $h_b$ 当成局部常数。先取 $u,v$ 为固定的 $2^{-j}$，令 $t=du,\ r=dv$，按 $\nu$ 读 $f(B)$、$f(B)Z_t$ 及 $f(B)Z_t Z_r$。则依次在 $s\to\infty,d\to0$ 的极限中，后两项积分均等于第一项积分乘下列相应系数，误差趋零，
$$
 \begin{aligned}
       &1 ,\\
       &J(t,r)=
       \frac{\displaystyle\iint \varphi_t(y)\varphi_r(z)
                    G(y-z)\,[G(y)+G(z)]\,dy\,dz}
                    {I_t I_r} .
 \end{aligned}                                                       \tag{4}
$$
这里的系数仍可随 $d$ 变化。

具体地，对终点乘上平滑单位分解 $\zeta(B/d-k)$，$k\in\mathbb Z^3$，$\zeta\ge0$ 紧支，各整平移之和为一。先把 $f$ 换为 $f(dk)$，误差由统一高矩支付。每项用以 $dks$ 为心、长度 $ds$ 的局部放大；完整倍率至少为 $c/d$。局部定标中以 $h$ 的当地均值归一，[大倍率一访、二访](../interior/renewal.md)给出终点变量 $b'$ 与标记位移 $y',z'$ 的积分。唯一的局部响应因子分别在 $b'+y'$、或在两种次序的第一处 $b'+y',b'+z'$。因此在原格点上，作代换后可把测试 $\zeta$ 换成
$$
               \int\zeta(\,\cdot-y')\,d\mathcal K_d(y')
$$
再对 $h$ 求和。$\mathcal K_d$ 是一访或两访中**第一枚**相对终点位移的权，已除以对应的壳因子。其总质量分别为 (4) 的两项。这只是在局部公式中将第一枚标记位置改作积分变量。核有固定紧支，质量有界，局部测试的误差对所有胞一致。否则取先 $s$ 足够大、再 $d$ 递减的违反列，局部图满足前节假设。按局部平均值和相对矩取聚点即可应用该节。卷积测试的收敛使用分离核收敛和 $G^{[d]}(u)\lesssim |u|^{-\rho'}$ 于小距离，两个标记重合处仍可积。乘回当地质量，总误差由扩胞的有界重叠控制。卷积测试的全部整平移之和为常数 $\mathcal K_d(1)$，把 $f(dk)$ 换回 $f(B)$ 即得 (4)。

当 $r\le t/4$，有 $J(t,r)=1+O(r/t)$。事实上在两壳上 $G(y-z)=G(y)(1+O(r/t))$，由 Yukawa 混合及 $G(t/2)\lesssim G(t)$ 可对质量积分求导得到，另有 $I_t/I_r\lesssim r/t$。若 $r,t$ 同阶，(2) 或局部行和给 $J(t,r)\lesssim1$。将 (4) 在所列的 $m$ 个壳上求和，得 (3)。

## 较早的终点壳

固定 $\epsilon>0$，对距终点至少 $\epsilon$ 的另一枚定标时间标记 $x$，其前方（从 $w$ 出发较早）的一枚 $Z_t$ 贡献满足
$$
    \lim_{t\downarrow0}\limsup_s
       \int f(B)\int_{y<x,\ |x-B|\ge\epsilon}
                   \frac{\varphi_t(y-B)}{\alpha I_t}
                         \,d\mathcal T_{<}(y,x)\,d\nu=0 .            \tag{5}
$$
此处 $x$ 在 $D/s$ 内，$y<x$ 指时间次序。用[二荷交换](../interior/polynomial.md#外端的包络)，在格点单位，$|y-b|\le2ts,\ |x-b|\ge\epsilon s$，有
$$
 \begin{aligned}
    C_J(2y-2x+b-w) F_{yx}
       &\le K^J_{yx} C_J(y-x+b-w)+U_y^J(x,w) U_x^J(y,b),\\
    C_J(y-x+b-w)&\lesssim_\epsilon g_s(h_b+h_y).
 \end{aligned}
$$
全格放大给 $K^J_{yx}\lesssim_\epsilon b_s^2,\ U_x^J(y,b)\lesssim_\epsilon b_s g_s$，而 $F_{yx}\gtrsim g_s$。按有序切口，上式中首个荷矩除以四上控两处有序时间。对 $x$ 求和时，用 $\sum_{x,y\in D}U_y^J(x,w)\lesssim H m_s$。$\varphi_t$ 对 $b$ 或 $y$ 的格点和至多 $C N$，先固定 $t$。故 (5) 左式在送 $t$ 以前至多为 $C_\epsilon/I_t$，证毕。这里的 $h_b$ 为未归一响应。再乘任何固定次总时间也可由统一高矩和 Hölder 得到同样的零极限。
