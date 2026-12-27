# 无序 XY 的真实化学势在零区外至少二次起压

**研究定理，推导待复核。** 三维零场最近邻余弦 XY，假设临界标准柱曲率一致有界。沿用[化学势压强](../thermal/chemical.md#零区外的统一下界)的格点定义。$\beta_\chi/2\le b\le\beta_\chi$，$m=m_{\rm ax}(b)$，正时间键加 $-\mathrm i H$，记 $g_b(H)$ 为每格点对数配分增量，先送周期时间再送横宽。

## 全温段

对 $0\le H\le1$ 置 $d=(H-m)_+$。有与温度、源无关的常数
$$
 \boxed{\qquad
                c H d^2\le g_b(H)\le C H^2 d .
 \qquad}                                                           \tag{1}
$$
零区与右侧沿用所引定理。当 $0<d\le H$，取
$$
                 r=\lceil K/\sqrt{H d}\rceil .
$$
若 $m\ge H/2$，由[自由方柱 (1)](strip.md)得 $E(r)-m\le C/(m r^2)\le2Cd/K^2$。若 $m<H/2$，由同一公式 $E(r)-m\le C/r\le C\sqrt2 d/K$，$m=0$ 时用[临界的原横宽估计](../thermal/strip.md)。取 $K$ 固定充分大，两者均至多 $d/2$。故由[横向平铺](../../../ising-to-o-n/work/lee/potential.md#无限柱和横向平铺)，
$$
                 g_b(H)\ge\frac{H-E(r)}{(8r+1)^2}
                            \ge c H d^2 .
$$

若 $R m_{\rm ax}(b_R)\to\mu\in[0,\infty)$，对任一局部一致的[压强聚点](../thermal/chemical.md#先取格距极限)$G(u)=\lim R^3 g_{b_R}(u/R)$，有
$$
       c u(u-\mu)_+^2\le G(u)\le C u^2(u-\mu)_+\quad(u\ge0).
$$
取 $I(s)=\sup_{u\ge0}\{us-G(u)\}$，则所有 $s\ge0$ 有
$$
    \boxed{\qquad
        0\le I(s)-\mu s\le C'\min\{s^2/\mu,\ s^{3/2}\}.
    \qquad}                                                        \tag{2}
$$
$\mu=0$ 时只取第二项。确实写 $u=\mu+d$，增量至多 $d s-c(\mu+d)d^2$，分别优化。$s>0$ 时一维共轭的任一最大点均满足
$$
               0\le u-\mu\le C''\min\{s/\mu,\sqrt s\}.
$$
这由 $ds\ge G(u)$ 给出。两式都只用标准柱界。未证 $G'_+(\mu)=0$，也未证 (2) 中余项可去掉或有同阶下界。

## 端团的实际次项及流

现在另取[两端实验的实际升温 XY 条件](pairing.md#两端实验)，$0<\mu<\infty$，包括 $I_{\rm mag}=G^*$，令 $M_0(D)$ 为两端阵列的第一重极小费用。由[端团谱边界](pairing.md#固定费用的端部)和 (2)，
$$
            -C\le M_0(D)-\mu D\le C(1+\log D)
                                      \qquad (D\gg1).              \tag{3}
$$
确实取该页引用的[两面界 (1)](edge.md#结论)中 $s=1/D$，有 $\sqrt{F(s)}/s^2\le C_\mu/s$。常数可随端团的共同支撑、面增长界及物理质量而变，$D$ 先取得足够大使端团分开。

对每个固定 $1<p<2$，横向采用 $D^{1/p}$，轴向 $D$。于是[柱内一般聚点式 (3)](aperture.md#任意费用聚点)在全列成立，$G_D(x)=D^2[I(x/D^{2/p})-\mu x/D^{2/p}]\to0$ 于紧段一致。这里 $G_D$ 是余项缩放，与恒源压强 $G$ 分开。因而实际净流在速度 $L^3 D^{2/p-1}$ 有好大偏差，率为
$$
              \boxed{\qquad
        \frac{\mu}{2}\int\left|\frac{du}{d\rho}\right|^2d\rho ,
              \qquad}                                             \tag{4}
$$
约束 $\rho$ 为非负有限测度、$u\ll\rho$ 为有限横向向量测度、$\partial_t\rho+\operatorname{div}_y u=\delta_{(0,0)}-\delta_{(1,0)}$。拓扑为强缓增分布，先按[同一两端约定](pairing.md#两端实验)完成内极限，再送 $D$。这是[一般聚点变分收敛](aperture.md#任意费用聚点)和固定 $D$ 的好大偏差的直接推论。实窗倾斜也可按[幂次放大](dynamic.md#真实磁通)传递，紧性证明中的动能吸收与 $G_D$ 无关。未归一积分先乘 $\exp(\mu D L^3)$，归一概率不需此因子。两者率相同，因唯一极小流是 $u=0$、$\rho=\mathbf1_{(0,1)}(t)dt\,\delta_{y=0}$。

所以在本页输入下，暖 XY 在任何 $1<p<2$ 的横向坐标都收缩到轴线。若与正平台 GG 在该尺度的整份真实平均流相同，校准 $h=\mu$ 后 GG 的 $F$ 也须满足 $o(s^p)$，具体反推见下节。此前[非平凡圆盘](shape.md#唯一流)仍可用于检验 GG 的假设幂次，若出现那份圆盘，便与该升温 XY 列不匹配。

## 从轴线收缩反推小量

在[只测平均流](release.md#三个判据)的任一实验中，固定 $1<p<2$ 和任一非空开轴柱 $J\times\{|y|<b\}$。柱内所有紧支光滑旋转不变窗读到轴线均值，即
$$
   \lim_{D\to\infty}\limsup_{\rm in}
      \left|\mathbb E_{L,D}\langle\rho_D^{\rm obs},f\rangle
                              -\int_J f(t,0)\,dt\right|=0,
$$
当且仅当 $F(s)=o(s^p)$。反向由 (4) 的同一证明。正向由[仅用一对端的第一判据](release.md#三个判据)先给 $F(s)=O(s^p)$。故任意 $D\to\infty$ 可取 $D^2F(x/D^{2/p})\to G_0(x)$ 的子列，有 $G_0(x)\le C x^p$。按[柱内极小场的选取](aperture.md#真实平均值给一份极小场)和[一般聚点极限](aperture.md#任意费用聚点)，可取一份极限极小场在该柱内给定读数。其纵向密度为非负测度，时间投影为 $dt$ 在 $(0,1)$ 上的限制，故至少有质量 $|J|$ 落在轴心。

换用距离 $\lfloor c^{-p/2}D\rfloor$，任一固定 $c>0$，同一子列的曲线聚点变为 $c^{-p}G_0(c x)$，故其极小费用至少
$$
           |J|\,c^{1-p}\lim_{x\to\infty}G_0(x)/x .
$$
另一方面所有这些曲线都由同一 $C x^p$ 控制，用[幂次试场](shape.md#唯一流)给共同上界。令 $c\downarrow0$，即得 $G_0\equiv0$。所有聚点相同，特别 $D^2 F(D^{-2/p})\to0$，夹以相邻整数即得所求。

因而只在所有 $1<p<2$ 的这些尺度匹配，所要求的 GG 侧输入恰为 $F(s)=o(s^p)$ 对每个这些指数成立。它比 $F(s)=O(s^2)$ 弱，仍容许相应的慢变因子。上述判据和 (3) 不给出二次分支的完整系数。
