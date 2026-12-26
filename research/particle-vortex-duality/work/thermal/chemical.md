# 化学势压强的缩放零区精确读出原格质量

**条件推导，待复核。** 在[有限横宽定量比较](strip.md)的三维 XY 上，只假设临界标准柱曲率一致有界，$\beta_c/2\le b\le\beta_c=\beta_\chi$。记 $m=m_{\rm ax}(b)$，$g_b(\mu)$ 为顺时间键加 $-\mathrm i\mu$ 的[每点对数配分增量](../../../ising-to-o-n/work/lee/potential.md)。这是以每一单位整数净流为荷一的化学势。先在固定格距取周期时间无穷、自由横截面无穷，随后才取格距趋零。有限自由盒内常向量是精确梯度，不能用同一自由盒的配分比代替。

## 零区外的统一下界

设 $0<|\mu|\le1$，$d=|\mu|-m$。当 $d\le0$ 时 $g_b(\mu)=0$；当 $d>0$ 时
$$
             \boxed{\quad
                 c\,\frac{d^3}{\log^2(2+|\mu|/d)}
                       \le g_b(\mu)\le C |\mu|^2 d .
             \quad}                                                \tag{1}
$$
零区使用[轴向输运 (6)](../../../ising-to-o-n/work/lee/potential.md#零压区与一个温度判据)。由角增压对耦合的单调性，$g_b\le g_{\beta_c}$，后者在原点有三次上界。凸性给
$$
      g_b(\mu)\le \frac{|\mu|-m}{2|\mu|-m}g_b(2|\mu|)
                                      \le C d|\mu|^2 .
$$
下界取 $r=\lceil A d^{-1}\log(2+|\mu|/d)\rceil$。因 $\log(2+rm)\le C(1+\log A)\log(2+|\mu|/d)$，可固定足够大的 $A$ 使[自由横截面 (1)](strip.md)给 $E(r)\le m+d/2$。在[任意自由柱的增压下界 (1)](../../../ising-to-o-n/work/lee/potential.md#无限柱和横向平铺)取荷一，得
$$
             g_b(\mu)\ge\frac{|\mu|-E(r)}{(8r+1)^2}
                           \gtrsim \frac{d^3}{\log^2(2+|\mu|/d)} .
$$
特别地，只要 $m\le(1-\eta)|\mu|$，就有 $g_b(\mu)\asymp_\eta|\mu|^3$，常数与温度无关。这里未声称临界指数或阈值邻域的精确等价式。

## 先取格距极限

对任意 $b_R\in[\beta_c/2,\beta_c]$，令
$$
      \mu_R=R m_{\rm ax}(b_R),\qquad
                  \mathcal G_R(u)=R^3 g_{b_R}(u/R).
$$
则对每个固定 $u>0$，
$$
 \boxed{\begin{aligned}
      \mathcal G_R(u)\longrightarrow0
                    &\quad\Longleftrightarrow\quad
                             \liminf_R\mu_R\ge u ,\\
      \liminf_R\mathcal G_R(u)>0
                    &\quad\Longleftrightarrow\quad
                             \limsup_R\mu_R<u .
 \end{aligned}}                                                     \tag{2}
$$
将 (1) 中 $|\mu|,d$ 换成 $u,(u-\mu_R)_+$ 并按齐次性放大即可。凸偶函数 $\mathcal G_R$ 局部一致有界且预紧。若沿一列有极限 $\mathcal G$，则在同一列 $\mu_R$ 有扩展实数极限
$$
                   \lim_R\mu_R=\sup\{u\ge0:\mathcal G(u)=0\}.
                                                                    \tag{3}
$$
因任意质量聚点给相同的零区。反之，若已固定 $\mu_R\to\mu_*$，每个化学势压强聚点具有恰好 $[-\mu_*,\mu_*]$ 的零区。不同聚点在零区之外的函数相等仍需证明。

对[真实升温窗](hot.md) $b_R=\beta_c-t/T_R$ 和临界磁单位，已有 $\sup_R\mu_R<\infty$。因此要得 $m_{\rm ax}(b_R)\asymp_t 1/R$，充分且必要的是找到一个固定 $u>0$ 使 $\mathcal G_R(u)\to0$。也可固定一组趋于零的 $u_j>0$，要求
$$
                    \liminf_{j\to\infty}
                      u_j^{-3}\limsup_R\mathcal G_R(u_j)=0.          \tag{4}
$$
若 $\liminf\mu_R=0$，则每个固定 $u_j$ 的内上极限由 (1) 至少为 $c u_j^3$，故矛盾。若质量下界成立，则 (4) 显然成立。可用[单胞应答](island.md)作为另一质量判据。此处只取得等价性，尚未在所有正剂量证明 (4)。

## 磁流联合空间中的谱隙

若沿某列 $R m_{\rm ax}(b_R)$ 下极限至少为 $a>0$，且[磁流联合极限](background.md)存在，则时间平移生成元在每个整数荷 $q\ne0$ 和中性去真空部分分别满足
$$
              H|_q\ \ge |q|a,\qquad
              H|_{0,\,\Omega^\perp}\ \ge 2a .                     \tag{5}
$$
在原格上，正时间窗口的有限次相位微分和有限磁多项式是有限支撑的自旋多项式，旋转荷数由磁腿决定。即使有重叠窗口，同键导数给出的多项式仍保持这一点。用[整格谱下界 (2)](../mass/threshold.md#谱的下限)及[复荷跨组配对](../mass/limit.md#不借用粒子极点的谱底)给其自配对
$$
                  0\le (F_R,A_R^n F_R)
                   \le e^{-k m_{\rm ax}(b_R)n}(F_R,F_R),
$$
$k=|q|$，中性时减去真空取 $k=2$。这里 $A_R$ 是原格一步时间转移。反射支持留正距，故同侧内部的相位微分可连同接触项传极限。取 $n/R\to u$ 后由稠密性得 (5)。特别 (2) 的第一种压强检验直接给所有局部流态的 $2u$ 谱下界。读出极限磁场或指定流的**谱底等号**还要防止权重逃离最小能量。极限热力学化学势的零区描述 (3) 本身没有保证这种可见性。
