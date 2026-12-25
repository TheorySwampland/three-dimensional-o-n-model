# 一条键在两档磁窗间的传递

**格点估计与条件定理，研究推导待复核。** 固定三维最近邻零场自由 XY 的 $\beta_\chi$，不预设伸缩律或点态幂次。下面用一根格点键及它两侧等距的两个伴点，给出两套可独立变化的磁窗之间的定量公式。误差和非退化档来自原格。公式左侧的一项单侧符号仍待证明。该符号足以同时推出全列唯一性与共形性。

## 原格公式

采用点积二点及[两尺度单位](../../infrared/scale.md)，写
$$
 z_x=e^{\mathrm i\theta_x},\qquad
 G(x)=E[z_x\bar z_0],\quad g(k)=G(ke),\quad
 X_k=\sum_{|x|_\infty\le k} G(x),\qquad A_k=X_k/k^3 ,
$$
$e$ 为第一空间轴。用[任一固定探针的方差单位](../normalization.md)，记 $b(1/s)^2\asymp A_s$。给实非负 $f,h\in C_c^\infty(\{x_1>0\})$，定义
$$
     Z_s(f)=\frac{s^{-3}}{b(1/s)}\sum_x f(x/s)z_x,\qquad
     H_s(f,h)=\exp\left(Z_s(f)+\overline{Z_s(h)}\right).
$$
允许两窗重叠。$H_s$ 可取复值，本文各个期望为实数。用 $H_\ell^-,H_L^+$ 表示以两组可不同的窗在 $\ell,L$ 上各测一次。取整数 $1\le\ell\ll k\ll L$，只须两个比 $\ell/k,k/L$ 小于由固定窗位置决定的常数。置
$$
  D_k=z_{(2k+1)e}-z_{2ke},\qquad
  \lambda_k=\frac{k}{A_k}\big(g(k)-g(k+1)\big).
$$
对任意 $0<\gamma<1$，
$$
 \boxed{\begin{aligned}
 B_{\ell,k,L}
 &:=\frac{k}{A_k}E\left[D_k\left(
       \bar z_{ke} H_\ell^- +\bar z_{(3k+1)e} H_L^+\right)\right]\\
 &=\lambda_k\big(E H_L^+- E H_\ell^-\big)
                 +O_\gamma\big((\ell/k)^\gamma+(k/L)^\gamma\big).
 \end{aligned}}                                                     \tag{1}
$$
常数可在两套窗的支撑紧含于指定半空间且上确界有界时统一取。另有
$$
                     0\le\lambda_k\le C,\qquad
                       \limsup_k\lambda_k>0 .                       \tag{2}
$$
两伴点到键中点的距离相等，故各自的主系数在**每个**格距就精确反号。式 (1) 在只读某个固定次数项时也成立。

## 两根强制穿出及单步差

对 $p=k,s=\ell$ 或 $p=3k+1,s=L$，在 $|n-2k|\le k/8$ 定义
$$
       C_s(n)=E[z_{ne}\bar z_{pe}(H_s-E H_s)].
$$
可先对 $H_s$ 作共同转角平均。它只留下平衡的偶数项。由[两组配对](../../os/cluster.md)，$n,p$ 两根都必须配入磁窗。对 $s=\ell$，每根至多付 $C A_k/\sqrt{A_\ell}$，对 $s=L$，每根至多付 $C\sqrt{A_L}$。因为内团支在离原点 $O(\ell)$ 处，外团支在 $x_1\ge c L$ 处。其它窗间配对至多付常数，可对绝对窗先用二点积分及 Cauchy。全部级数可求和，次数 $d$ 的普通配对数及坐标展开至多花 $C^{d+1}\sqrt{(d+2)!}$，还有 $1/d!$。于是
$$
      |C_s(n)|\le C A_k\rho_s,\qquad
           \rho_\ell=\ell/k,\quad \rho_L=k/L ,                     \tag{3}
$$
这里用了 $A_R/A_r\le C r/R$。

还可对任意固定 $m\ge1$ 取单位步差，
$$
                     |\Delta^m C_s(n)|\le C_m A_k k^{-m} .           \tag{4}
$$
在 $n$ 和 $p$ 中间沿第一轴作反射，留出两边各 $c k$ 的间隙。由[正转移和空带差分](../../ward/flux/chart.md#整组平移的解析延拓)，只须估计两端各向间隙内推进 $c' k$ 后的反射范数，余下空带用 $\sup_{0\le t\le1}(1-t)^m t^{c' k}\le C_m k^{-m}$。单根反射范数至多 $C\sqrt{A_k}$。对 $\bar z_{pe}(H_s-E H_s)$ 的反射平方，两个伴点若互配，付 $C A_k$。若各自配向某侧的磁窗，内团情形两根合付 $C A_k^2/A_\ell$，外团合付 $C A_L$，均至多 $C' A_k$。同侧和镜侧磁窗互配仍由二点 Cauchy 给常数。因而另一端的反射范数也至多 $C\sqrt{A_k}$。这证明 (4)。两项中的距离下界在反射后仍保留，只要先把 $c'$ 固定得充分小。

结合 (3)、(4)，对 $m\ge2$ 有
$$
           |\Delta C_s(2k)|\le C_m (A_k/k)\rho_s^{1-1/m}.
$$
确实取整数步长 $u\asymp k\rho_s^{1/m}/(16m)$。若此量小于一直接用 (3)。否则在偏移 $0,u,\ldots,(m-1)u$ 用次数 $m-1$ 的 Newton 差分多项式，系数取原点各阶单位差。每个节点余项至多 $C_m u^m\sup|\Delta^m C_s|$，插值后单位一阶差至多 $C_m/u$ 乘节点最大值。代入两界即得。用均值部分的精确等式
$$
 E[D_k\bar z_{ke}]=g(k+1)-g(k)=-E[D_k\bar z_{(3k+1)e}]
$$
就得到 (1)。

## 不会一直没有传递

(2) 的上界是单独两点的 (4)，非负性由轴上单调。若对所有充分大 $k$ 均有 $\lambda_k\le\epsilon$，因 $g(j)\to0$，
$$
      g(k)\le\epsilon\sum_{j\ge k} A_j/j\le C\epsilon A_k.
$$
由[逐坐标压缩](../../infrared/scale.md#自由态与两个方向的反射)，
$$
     X_k-X_{k-1}\le C k^2 g(k)\le C'\epsilon X_k/k .
$$
故 $X_k\le C_\epsilon k^{2C'\epsilon}$。取 $\epsilon$ 足够小即与 $X_k\ge c k$ 矛盾。

## 同时得到全列与反演的条件

在 (1) 取
$$
 \delta_k=\log_2\frac{b(2/k)}{b(1/k)},\qquad
 I_d f(x)=|x|^{2d-6}f(x/|x|^2),\qquad
 H_\ell^-=H_\ell(f,h),\quad H_L^+=H_L(I_{\delta_k} f,I_{\delta_k} h).
$$
$d$ 在实数中任取时 $I_d^2=1$，且 $I_d$ 保持开半空间。$\delta_k$ 有界，由 $b^2\asymp A$ 及 $X$ 倍增得到。所需的单侧条件是对每个上述窗对
$$
 \boxed{\quad
       \liminf_{\ell\to\infty,\ k/\ell\to\infty,\ L/k\to\infty}
                                  B_{\ell,k,L}\ge0 .
 \quad}                                                             \tag{5}
$$
可将符号全部反转。它只测原格同一份样本上一个键差与两个伴点的相关，无须给定候选维数。只用 $H_L^+=H_L(f,h)$ 的版本则给全列唯一性。

用 (2) 固定一列 $k$ 使 $\lambda_k\to\lambda>0$ 且 $\delta_k\to d$。任取两份方差归一聚点 $\mu,\nu$，可以令 $\ell$ 沿第一份、$L$ 沿第二份，而 $k$ 在固定序列上，使三个尺度符合 (5)。依次选 $\ell$、足够大的 $k$、再足够大的 $L$ 即可。任意格距的聚点均可用整数倒数取得，由[测量单位换元](../normalization.md#标度和指数)对趋一的倍率应用紧性即可。窗对的指数期望由 Wick 界传给极限。故
$$
         E_\nu H(I_d f,I_d h)\ge E_\mu H(f,h).
$$
交换两个聚点并把窗对换成 $I_d f,I_d h$，沿同一个中间序列重复，得到等号。固定 $\nu$，所有 $\mu$ 在任意此类双源的指数期望相同。取 Taylor 系数及非负窗的极化，得开半空间中任意多个平衡荷磁矩一致。其它荷数由转动消失。平移可把任意有限窗表送进这个半空间。由指数矩得所有聚点相同。此论证使用真测试而非仅分离点，因此此时不需预排接触质量。

[归一化唯一性](../normalization.md)给出非高斯全极限、真实维数 $1/2<\Delta\le3/4$ 及正单位分类，且 $\delta_k\to\Delta$。取 $\mu=\nu$ 已得开半空间中全部磁矩的反演。分离核解析性将其延到全空间的互异非零点，故得[共形全极限](../transfer.md)。反向若已有该全极限，则 (1)、(2) 及反演使 (5) 成立且整个读数趋零。

这个归约的主要限制在 (1) 中也看得出。两端未中心化磁窗的**各自均值之差**正是待识别的量。若先把两端各自减去均值，(1) 已无条件给出小量，却也消去所需的尺度信息。
