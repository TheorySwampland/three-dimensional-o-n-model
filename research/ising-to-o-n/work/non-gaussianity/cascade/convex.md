# 凸推进只需小斜率半空间上的二阶预测

**研究推导，待复核。** 取[磁开关试验](switch.md)的三维最近邻铁磁 $N=3,4$、偶周期磁化率端点 $\beta_*$，先取热力学极限。也可用该页的 XY 自由磁化率端点 $\beta_\chi$ 选择。采用[光滑凸面次序](advance.md)，将[两个半空间的并](corner.md)改为一张斜的半空间。斜率只须在任意小的固定范围上平均。还缺少这项预测估计。

## 所需预测

用[凸推进](advance.md#几何结论)中的 $H,\delta,z_m,f_m,\sigma$，写
$$
  \kappa=\delta/1000,\qquad \theta=\delta/16,\qquad
               0<\eta<\kappa/100,\qquad \rho=1+\eta .
$$
取 $b_l\lesssim b_R (R/l)^\rho$ 的二进纪录，$n=R^3,\ b=b_R,\ Y=n b^2$。按该页固定 $c_0$，再取 $c_1$ 足够小。在第 $m$ 级记 $z=z_m$，令
$$
       h_z=\lfloor c_0 R z^{1+\kappa}\rfloor,\qquad
       l_z=\lfloor c_1 R z^{1+\theta}\rfloor .
$$
$M_R$ 为首个 $l_z=0$ 的层级。记 $P,Q$ 为两个开关，$\nu$ 为原开关先验，$I$ 为原测量盒。对 $j\in I$ 置
$$
      \mathcal H_{j,z,s}=
         \sigma\!\left(P,Q,\ q_i:\quad
                     i_1-j_1-s(i_2-j_2)\le-h_z\right) .
$$
$\sigma(\cdot)$ 在此指生成的观测域。对 $0\le m<M_R$，取每个 $j$ 的确定性平均 $A_j$，允许依赖 $R,z,s$，要求各系数可测，且
$$
        A_j=\sum_i a_{ji}q_i,\qquad
         |a_{ji}|\le C l_z^{-3}\mathbf1_{\{|i-j|_\infty\le C_1 l_z\}},
                          \qquad C_1 c_1<c_0/10.
$$
令 $e_{jm}(s)=b^{-2}\|\mathbb E_\nu[q_j-A_j\mid\mathcal H_{j,z,s}]\|_2^2$。只需
$$
      \boxed{\quad
        \sup_R\ \sum_{m<M_R} z_m^{1-3\kappa}
           \frac1n\sum_{j\in I}\int_{-\sigma}^{\sigma}e_{jm}(s)\,ds
                                      <\infty .
             \quad}                                                 \tag{1}
$$
则 $\liminf D>0$，$D$ 为开关试验的磁四阶亏损。对 $m=M_R$ 直接用 $A_j=q_j$，误差为零。可以只在任意固定子列上验证 (1)，相应结论也就在该子列上。单档的归一化空间和斜率平均至多 $C z^{-9/10}$ 即够。

按[斜率平均 (2)](advance.md#几何结论)，选一份 $I_*$ 及分块，使 $|I_*|\ge c n$ 且 (1) 中改为只对 $j\in I_*$ 求和、用 $e_{jm}(s_{jm})$ 取代积分后的量仍有界。因为 $|I_*|$ 有正比例的均值和 $O(n)$ 的上界，先有正比例的概率保留点数，再对非负误差应用 Markov 即可。各 $j$ 的 $A_j$ 均取相应斜率。只在 $I_*$ 实际测量，磁窗、开关先验及各项初值均不变。

## 块的薄层估计

置
$$
   D_1=1+\delta,\quad \beta_1=1-2\kappa,\quad
       \gamma=1-3\kappa,\quad a=(D_1+\beta_1)/2,\quad
                            \mu=(1+\theta)\rho .
$$
$D_1,\beta_1$ 只为指数。每个第 $m$ 级块 $B$，规模取
$$
     N_0=n z^{D_1},\qquad M=n b z^a,\qquad m_0=b z^{-\mu},
                                  \qquad u=C_0\tau z^\gamma .
$$
$\tau>0$ 为充分小的固定时钟参数。块内点数为 $O(N_0)$。对于每个固定位置 $k$ 和半径 $tR$，$1/R\le t\lesssim 1$，该球中的块内点数至多
$$
                         C n t^2 \min(t,z^{1-\kappa}).
$$
只须固定后两个坐标，第一坐标总宽度按[柱长上界](advance.md#几何结论)。特别 $Rz^{1-\kappa}\gtrsim1$ 直到末级。故
$$
       \sum_{i\in B} b^2
             \left(\frac R{1+|i-k|_\infty}\right)^{2\rho}
             \lesssim_\eta Y z^{(1-\kappa)(3-2\rho)}
             \lesssim_\eta Y z^{\beta_1}.                            \tag{2}
$$
在 $t=z^{1-\kappa}$ 分段作二进和，大段用 $2-2\rho<0$，小段用 $3-2\rho>0$。这给先验协方差在该块内的行和。把每枚点按上述平均的绝对权展开后同样成立，因每个格点收到的总权有界，且柱长上界在半径 $O(l_z)$ 的加厚后仍成立。后一事实可以不要求各柱的时间相同。确实其时间处在同一八进区间，$x$ 上下边界均为斜率不超过 $\sigma$ 的光滑图。在任一受影响的柱上选一条邻近的非空原柱，整个加厚支撑在原柱的上下界各放宽 $O(l_z/R)$ 后的区间内。每点收到的总权由 $O(l_z^3)$ 枚可能中心和最大权直接得到。

因而与[整柱并 (5)](corner.md#一条整柱并上的积分)一样，对每个固定 $p\ge2$ 及任一同级块 $J$，
$$
   \left\|\sum_{k\in B}q_k\right\|_{p,\nu}\lesssim_p M,\qquad
   \|A_j\|_{p,\nu}+\|\overline A_j\|_{p,\nu}\lesssim_p m_0,\qquad
   \sum_{j,l\in J}\operatorname{Cov}_\nu(\overline A_j,\overline A_l)
                                                \lesssim M^2 .       \tag{3}
$$
上横线为绝对权。第一项用[分离多点](../twoplane/envelope.md#分离多点)及[最近邻图求和](../../large-charge/tensorhardy.md#求和与预测)，平方核的行和用 (2)，再乘 $C N_0$ 得 $O(M^2)$。第二项用小立方体内相同估计。$l_z=0$ 时 $m_0\gtrsim1$。以上转入开关先验只用自旋边缘的有界二阶密度及初始[空带估计 (1)](corner.md#结论)。

## 启用与子段

每个末级块全部格点同时启用一个单位时段，按嵌套次序读完。用 $C_{ki}$ 表后验振幅协方差，$c_{Tk}$ 表任一开关 $T$ 与 $q_k$ 的后验协方差。取
$$
   \lambda_k=\frac{\tau}{Y d_k},\qquad
   d_k=1+\frac{c_{Pk}+c_{Qk}}b+
       \frac1Y\sum_{i\in\widetilde I} C_{ki}
       +\frac1Y\sum_{B\ni k}z_B^{-\gamma}\sum_{i\in B}C_{ki}.
$$
$\widetilde I$ 为[固定加厚盒](response.md#设置)，保留到磁窗的空带，$z_B$ 为块的层级参数。各协方差非负且有非正漂移。由 (2) 及 $\beta_1>\gamma$ 有 $\mathbb E d_k\lesssim_\eta1$。每块 $B$ 有[顺序时钟](../discovery/tilt/clock.md#伴随估计)上界 $u$，且 $\lambda_k c_{Tk}\le\tau b/Y$。允许空时段。

对相隔 $h$ 级的子块，取 $r=e^{-Hh}$，其时钟和整块中心化范数分别换成 $C u r^\gamma$ 和 $C_p M r^a$。每级有 $r^{-D_1}$ 枚子块。末级的单位时段内若再按比例 $t$ 二分，令新的 $r$ 为原值乘 $t^{1/D_1}$，同样的上界成立。因为时钟和整块按时长的累加都可再乘 $t$，而 $a,\gamma<D_1$。对整块读数，在空段取零，读数的中心化均在子段末进行，允许可预测的有号系数，模至多一，由[有号和凸比较](../discovery/tilt/clock.md#一份有符号的顺序和)。

对逐时形成的有号累加在后读兄弟段上计算[平方积分 (2)](response.md#一段内的平方积分)，每级只多至多七种先后排列的固定倍数。开根后逐级求和仍成立，因为 $a>D_1/2$。同样适用于其后验中心化量及累积量的时间极大值。把所用两枚同级块标为测量块 $B$ 及它的后读兄弟 $J$，末级另允许 $B=J$。后面直到本次 $B$ 测完的所有较早点都在目标 $j\in J$ 的 (1) 所用观测域内，理由是[切线分离 (1)](advance.md#几何结论)。末级同块的替换误差恒为零。

## 再累加一次以后四阶量的上界

这里需要[改进的四阶漂移](drift.md)。仅用一次的费用 $u m_0^2 N_0^2/M^2$ 在本几何下可以是负幂，故把相应步骤列出。对 $j,l\in J$ 令 $Q_1=A_j,\ Q_2=A_l$，取 $T=P$ 或另一枚开关，写 $C_*=\operatorname{Cov}_\nu(\overline Q_1,\overline Q_2)$ 及
$$
                 d_*=\mu-(D_1-\beta_1)/2 .
$$
有
$$
 \begin{aligned}
  J_{jl}
    &:=\mathbb E\int_B\sum_k |\mathcal T(T,q_k;Q_1,Q_2)|\,ds\\
    &\lesssim_\eta M z^{-40\eta}\left(
       C_*+b^2+u m_0\sqrt{C_*}+u^2 m_0^2
                         +u m_0^2 z^{(\mu+d_*)/2}\right).
 \end{aligned}                                                       \tag{4}
$$
$\mathcal T$ 是[四阶交换量](exchange.md#交换量)。在 $B$ 上以它的符号逐时累加 $W$，对 $\mathcal T(T,W;Q_1,Q_2)$ 微分。各项按[冻结漂移 (3)](drift.md#一对浅点上的漂移)处理。

* 末值从无序对按 $C_*$ 支付。$2 C_{Q_1 Q_2} c_T c_W$ 及 $2 C_{TW}c_{Q_1}c_{Q_2}$ 用[下降积分和截断](drift.md#不含四阶量的五项)。三项均只需 $C_\eta M z^{-4\eta}(C_*+b^2)$，各高阶尾部可预先取 $z^{20}$ 的幂，因 $m_0/b=z^{-\mu}$。含 $c_W\mathcal T(Q_1,Q_2;T,q_k)$ 的项直接由 $\lambda_k|c_{W k}|\le u$ 上控为 $u J_{jl}$，最后吸收。这里累加覆盖整个测量块。
* $K_{TWk}K_{Q_1 Q_2 k}$ 中前一因子的平方积分根在二阶为 $O(\sqrt u M)$，后一个按[只按初值支付 (1)](weight.md#只按初值支付)上控为 $C_\eta\sqrt u\,m_0 z^{-2\eta}(\sqrt{C_*}+m_0 z^5)$。故只需 (4) 中的 $u m_0\sqrt{C_*}$ 和 $b^2$ 项。
* $K_{T Q_1 k}K_{W Q_2 k}$ 及交换项，第一因子的初值至多 $C b=C m_0 z^\mu$。第二因子如[左段已知后的估计 (3)](weight.md#一段中的浅点与有符号累加)，在每级先对已有左段和后读的兄弟段求和。左段绝对权与 $\overline Q_2$ 的协方差初值合计至多 $C Y z^{\beta_1}=C M m_0 z^{d_*}$，由 (2) 及超鞅性，各左段只重复有界次。该级的时钟和左段尺度还给 $r^{\gamma+a}$，高阶尾部则给 $r^{\gamma+2a-D_1}$。两者开根后沿级可和。因此第二因子的平方积分根在二阶至多 $C_\eta\sqrt u\,M m_0 z^{-2\eta+d_*/2}$，合起来为 (4) 最后一项。

余下三项带 $c_{Q_1 k},c_{Q_2 k},c_{Tk}$。仿照[第二个可预测累加量](weight.md#用当前协方差作第二个系数)，先固定一对先后兄弟段，取左段累加 $W_L$，在右段 $D'$ 以 $\lambda_k c_{Q_1 k}$ 再累加一份 $V$。该子段占前述比例 $r$。由[时钟伴随](../discovery/tilt/clock.md#伴随估计)，
$$
       \|V^\circ\|_2\lesssim u r^\gamma m_0,\qquad
       \|V^\circ\|_{2+\epsilon'}\lesssim_\eta u r^\gamma m_0 z^{-\eta}
                                                                    \tag{5}
$$
对某个 $\epsilon'>0$。第二式用 $\lambda_k |c_{Q_1 k}|\lesssim \tau/(n z^{3(1+\theta)})$，由最大平滑权及全加厚盒的时钟得到，包括点质量档。故任一固定高阶上界为 $C_p u r^\gamma m_0 z^{-5}$，因 $a\ge\gamma$，与二阶插值即可。系数取绝对值也成立。用 $T$ 替代 $Q_1$ 时，最大权改成 $\tau b/Y$，故任意固定阶都可直接用 $C_p u r^a$，因 $\tau b M/Y=\tau z^a\le C u$。

现在对 $\mathcal T(T,W_L;Q_2,V)$ 再作微分。冻结读数后的漂移绝对积分均值至多 $C_\eta u^2 r^{2\gamma+a} z^{-\eta} M m_0^2$，沿用[第二读数的漂移 (7)](weight.md#第二个读数进入漂移时)。确实再次逐级分段时，(5) 在更小子段上仍有 $\gamma$ 的幂，且 $\gamma>D_1/2$，所以各平方积分根沿级可和。此处只有 $V$ 用低阶。第二次微分的末值以 $Z_{\overline Q_2,\overline V}$ 交换，正权期望至多
$$
               \mathbb E\int_{D'}\sum_k\lambda_k
                           c_{\overline Q_1 k} c_{\overline Q_2 k}\,ds .
$$
同级求和至多 $C C_*$，截断 $W_L$ 时另有 $M r^a z^{-\eta}$。尾部用 (5) 首式和充分高阶的 $W_L,Q_2$，每对只须再付 $C_\eta M m_0^2 u r^{a+\gamma} z^{10}$。带 $c_{Q_2 k}$ 的项同样处理。带 $c_{Tk}$ 的项只须在末值用 $Z_{\overline Q_1,\overline Q_2}$ 及 $V^T$ 的上述高矩，此时段长幂是 $2a$。这几项均可沿级相加，因为 $a+\gamma,2a,2\gamma+a>D_1$。这就给出 (4)。

## 开关平方费用

在 (4) 中对 $j,l$ 求和，$C_*$ 项用 (3)，根号项用 Cauchy。其余各项与 $M^2$ 比较只需
$$
 \begin{aligned}
     N_0 b/M&=z^{(D_1-\beta_1)/2},\\
     u N_0 m_0/M&\lesssim \tau z^{\gamma-\mu+(D_1-\beta_1)/2},\\
     u N_0^2 m_0^2 z^{(\mu+d_*)/2}/M^2
            &\lesssim \tau z^{\gamma-\mu+3(D_1-\beta_1)/4}.
 \end{aligned}
$$
三幂均正，故 $\sum J_{jl}\lesssim_\eta M^3 z^{-40\eta}$。由[交换 Cauchy (4)](exchange.md#交换量)及 $\mathbb E\int_B\sum_k c_{Tk}\,ds\lesssim N_0 b$，
$$
       \mathbb E\int_B\sum_{j,k}|K_{T A_j k}|\,ds
                        \lesssim_\eta (N_0 b M^3)^{1/2} z^{-20\eta}.
$$
再按[一枚未来点的截断 (9)](response.md#截断一枚未来点)及 $\lambda_k c_{Tk}\le\tau b/Y$，每对兄弟块付
$$
     C_\eta(\tau m_0 b/Y) z^{-21\eta}(N_0 b M^3)^{1/2}
                   +C_\eta N_0\tau b^2 z^4 .
$$
尾部逐个目标只用 $O(\tau b^2 z^4)$，因为固定高阶可以在 $\eta$ 确定后再选。第 $m$ 级总共至多 $C z^{-D_1}$ 对块，除以 $Y$，得到单档上界
$$
      C_\eta\tau
        \left(z^{D_1/4+3\beta_1/4-\mu-21\eta}+z^4\right)
           \lesssim_\eta \tau z^{\delta/8}.
$$
最后用 $D_1/4+3\beta_1/4-\mu-21\eta
=\delta/4-3\kappa/2-\theta-(22+\theta)\eta>\delta/8$。

回到原点时，由[只需二阶的替换](corner.md#只需二阶的替换)及切线分离，单档误差除以 $Y$ 后至多
$$
              C\tau z^\gamma n^{-1}
                         \sum_{j\in I_*}e_{jm}(s_{jm}).
$$
每个目标在该级只用到有界多个较早兄弟块，每一对不同末级块在最小共同祖先处只计一次。于是由 (1) 及预先选定的几何，
$$
       \mathbb E_\nu\sum_{j\in I_*}\int_0^{e_j}\sum_k
                         \lambda_k|K_{Tq_j k}|^2\,ds
                                  \lesssim_\eta \tau Y .
$$
和[收回两枚开关](corner.md#收回两枚开关)相同，$c_{Tj}$ 漂移绝对积分的期望至多 $C\tau b$，两枚开关初值都至少 $c b$。先取固定小 $\tau$，按平均排除开关协方差变化过大和 $d_j$ 过大的目标，仍有正比例的测量保留两份响应。由于 $\mathbb E\int\sum_j\lambda_j c_{Pj}c_{Qj}\,ds\lesssim D$，得到 $\liminf D>0$。整条推导只需预先选择满足 (1) 的一列二荷纪录和一份正密度几何，不需给定斜面资料以后仍有反射正性。
