# 三标签中另两端固定时的相消

研究推导，待复核。沿用[略过线性](wide.md)和[局部比较](compare.md)的条件。目标是把[大窗口 (4)](compare.md#保留共同的常数)中的结论补到小窗口。小窗口只需对 $h$ 图和同一 $N,L,b$ 的零附加耦合图取差。此次不需要减去一个长距主项，代价是要处理未展宽的标签。

## 在远离另两端的点应用方程

设 $\gamma=(a,b')$，两端任意固定，$p$ 到这两端的距离都至少 $D$，取
$$
       10\le D\le N^{1/5},\qquad D\le u\le L .
$$
令 $\alpha=(p,j)$，只对 $j$ 用任意尺度 $u$ 光滑窗。则
$$
 \boxed{\qquad
   |\operatorname{Av}_j(H_{\alpha+\gamma}(p)
                    -(D_0^*-1)F_\gamma(p,j))|
                              \lesssim_* \frac1{uD^{1/3}} .
             \qquad}                                                \tag{1}
$$
$\alpha,\gamma$ 均是求累积量的标签，与原图的实际耦合无关。

先在 $p$ 附近半径 $D/2$ 内的每个 $i$ 估计
$$
                  |D_\gamma(i)|\lesssim_* D^{-2}.                   \tag{2}
$$
对[一次插入](torus.md#插入边的方程)用半径 $r_0\asymp\sqrt N$ 的修正测试。两端接触按[逐行界 (9)](torus.md#在真实二点上取对角测试)至多为 $C D^{-2}$，其余费用为 $O(N^{-1/2})$。由方程、$g$ 的平均界及单腿界，在同一区内有
$$
 \begin{aligned}
   |F_\gamma(i,l)|&\le C,\qquad
          |W_i F_\gamma(i,l)|\lesssim_* D^{-2},\\
   |\operatorname{Av}_j F_\gamma(i,j)|&\le C/u,\qquad
          |W_i\operatorname{Av}_j F_\gamma(i,j)|
                                    \lesssim_* D^{-2}/u .
 \end{aligned}
$$
确实 $i$ 不碰 $\gamma$，$N^{-1}$ 误差中在第二行只须指定 $j$。故在 $Q_{D/4}(p)$ 中，两行的一阶差分至多分别为 $O_*(1/D)$ 和 $O_*(1/(D u))$。第一行还可从 $i=l$ 处的零值积分。

现在在 $p$ 对 $\alpha+\gamma$ 取半径 $r'=\lfloor D^{1/3}\rfloor$ 的原测试，$D$ 有界时直接用指定标签界。左端分部和误差、换核，按 $u$ 放大后共计 $O_*(1/r'+r'/N+\epsilon r')$。$D_\gamma(i)F_\alpha(i,l)$ 用 (2) 及指定 $j$，花 $O_*(r'/D^2)$。在 $D_\alpha(i)F_\gamma(i,l)$ 中，$D_\alpha$ 按 $j$ 平均至多 $C/u$，包括 $i=p$ 及 $i=j$ 的接触项。另一因子按上述内点界及对角零至多为 $O_*(r'/D)$，故花 $O_*((r')^2/D)$。$\gamma$ 无接触，$i=j$ 的接触花 $O(r'/u^2)$。$i=p$ 的接触剩下
$$
                   \sum_l T^p_{pl}\operatorname{Av}_j F_\gamma(j,l).
$$
换 $l$ 为 $p$ 的代价按一阶差分及原行一阶矩，至多 $O_*(1/D)$，行和与 $D_0^*$ 差 $O((r')^{-2})$。还原为 $H$ 时减回一次 $F_\gamma(p,j)$ 及有点权的接触。各项均满足 (1)。

## 固定近圈外的代价

记 $M=\lfloor N^{1/1000}\rfloor$，$r=\lfloor N^{3/5}\rfloor$。用[局部比较 (5)](compare.md#保留共同的常数)的 $Z_e(i,j)$ 和截断 $\psi$，$e=(0,x)$。以下每张图分别成立，对任意中心、任意尺度 $1\le d\le L$ 的光滑权 $\rho$ 有
$$
 \left|\sum_{x,i,j}\rho(x)(1-\psi(i,j))T^0_{ij}Z_e(i,j)\right|
                                  \lesssim_* N^{-\theta_1}/d,
      \qquad \theta_1=4\cdot10^{-6}.                                \tag{3}
$$
$T^0$ 是中心零的原测试。仍以 $v\gtrsim M$ 为相对零点的外半径，$u$ 为 $i,j$ 间距。按[大窗的计算](compare.md#保留共同的常数)，$i=0$ 的附加接触至多花 $O(M^{-2}/d)$，更换 $\bar K$ 的费用至多 $O_*(N^{-99/100}/d)$。在
$$
                    d\ge N^{8\cdot10^{-5}}
$$
时同一计算给出每层的界 $O_*((u/(v d))\min(u,d)^{-1/16})$。若 $u<N^{7/10000}$，单用 $u/v$；否则 $8\cdot10^{-5}/16>\theta_1$。

对其余 $d$，可以先固定 $x$。只指定 $j$，每层有 $O_*(u/v)$ 的界，对 $u<N^{7/10000}$ 足够。对 $u\ge N^{7/10000}$，取 $D=\lfloor N^{1/2000}\rfloor$。若 $i$ 到 $0,x$ 都至少为 $D$，用 (1)，每层额外得 $D^{-1/3}$。固定 $i$ 时，$j$ 仍有尺度 $u$ 的光滑性。其余 $i$ 在两处 $D$ 盒中，原来的 $O_*(u/v)$ 可以再乘 $C(D/v)^3$，因为固定 $i$ 后按 $j$ 的求和界在所有 $i$ 上相同。两项即使放大 $d$ 倍仍为 $O_*(N^{-\theta_1})$。相加得 (3)。

## 近圈内两张图用同一窗口

$1\le d\le N^{2/5}$，$x$ 用同一尺度 $d$ 的光滑窗，$i,j\in Q_{2M}$，$V=(i,j)$。有
$$
   |\operatorname{Av}_x\Delta F_e(i,j)|
       +|\operatorname{Av}_x\Delta H_{e+V}(i)|
                               \lesssim_* N^{-1/100}/d .             \tag{4}
$$
这里 $\Delta$ 就是两图之差，不乘任何比值。逐项说明[局部比较](compare.md#局部比较)的改动。仍用其中的 $K_1,P,R$，仍对含 $e$ 的项放大 $d$ 倍。

* 在该文 (2) 的对角测试中，固定端接触读 $\sum_x\rho(x)\Delta g(x-l)$，乘 $d$ 后至多 $C d\epsilon$。活动端接触的误差乘 $d$ 后至多 $C R\epsilon/d^2$，是因为两图在该端有同一个点权，所余是 $\Delta g$。两者都小于 $O_*(N^{-3/20})$。其它部分不变，换核仍在两张图分别处理。
* 在该文 (3) 的内点估计中，接触项照上面取差，$i=x$ 时不付测试质量 $R$，其它项不变。所以对一次插边仍有 $O_*(N^{-3/100})$ 的界。
* 对 $e+V$ 的方程，接触固定端所需的 $\operatorname{Av}_x\Delta F_V(x,l)$ 仍按 $F_{(l,x)}(i,j)$ 换位。这次两份窗口平移相同，仍在上一项的计算内。接触活动端时，$x$ 被锁定，余下 $\Delta F_V(0,l)$ 已知至多 $O_*(N^{-3/100})$。故此端代价至多 $O_*(K_1 N^{-3/100}/d^2)$。其它接触按较小盒中的 (3) 逐项计算，还原 $H$ 也一样。得 (4)。

因此对任意 $d\le N^{2/5}$，(3)、(4) 给
$$
   \left|\sum_{x,i,j}\rho(x)T^0_{ij}\Delta Z_e(i,j)\right|
                                    \lesssim_* N^{-\theta_1}/d .     \tag{5}
$$
因为近圈测试质量至多 $CM$，还要用 $|\Delta\bar K|\lesssim_*N^{-99/100}$。[修正测试的卷积](torus.md#在真实二点上取对角测试)与原测试之差作用在每张图的 $Z_e$ 上，也只付 $O_*(\epsilon r/d)$，见[大窗的计算](compare.md#保留共同的常数)。这里未估计 $i=x$ 的另一个带 $1/N$ 的接触，它在 $Z$ 的定义之外，下页在外层方程中单独处理。
