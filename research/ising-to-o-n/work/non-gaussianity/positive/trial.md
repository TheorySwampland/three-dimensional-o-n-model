# 单侧旧前缀后的真实时间试验

**研究推导，待复核。** 在[留侧前缀与真点一访](front.md#真实路径与稀少选择)的三维最近邻铁磁单位球面上，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，先送热力学极限。以 $q$ 表只扣除所选真实前缀的平方半径，$V_q$ 和球面矩均含实际半径。沿用该文的可积二荷纪录及幂次间隙，$L/r\ge R^{\epsilon_0}$，$r\to\infty$ 且 $r$ 至多为外部参数 $R$ 的固定幂。这里只在所用 $r$ 上要求
$$
                        m_r=r^3 b_r=r^{2+o(1)} .                   \tag{1}
$$
不要求普通磁红外振幅有正下界，不要求 (1) 以外的半径也有同样指数。为用一访下界，另取 W 和内端分离牛顿核。

## 结论

令 $D=Q_r$，$g=g_r,\ b=b_r$，$f=\mathbf1_D/(r^3\sqrt g)$。对该文允许的至多多项式个探针和候选到达点，在总质量至少 $R^{-C_1}$ 的任意 $[0,1]$ 筛选的归一概率下，除去概率 $O_M(R^{-M})$ 的例外，$M$ 任意固定，对所有所选前缀的同一张余图，**每个**非负端窗 $p$ 均有
$$
  \boxed{\begin{aligned}
       &\int T_D\,d\mu^q_{p,f}\ \gtrsim\ m_r V_q(p,f),\\
       &\int T_D^2\,d\mu^q_{p,f}\ \lesssim\ m_r^2 V_q(p,f),\\
       &\mu^q_{p,f}\{T_D\ge c_0 m_r\}\ \ge\ c_0 V_q(p,f)
                    \qquad\text{对某个固定 }c_0>0 .
  \end{aligned}}                                                    \tag{2}
$$
这里 $p$ 可为看完历史以后选的活动点。$\mu^q_{p,f}$ 是此时新开的普通桥，$T_D$ 是它在 $D$ 的实际总停留时间。第一式是[真点一访 (8)](front.md#对任一活动端的同一张余图)，第三式由前两式及 Cauchy 得到。下证第二式。

## 余图上所需的两个附加估计

暂省略下标 $q$。对 $i,j\in D$，记 $d_{ij}=\min(r,1\vee|i-j|_\infty)$，$\lambda_{ij}=(d_{ij}/r)^\rho$，$1<\rho<3/2$ 同[纪录条件](front.md#区域和单位)。定义
$$
         H_i(j,f)=\langle z_i^2\bar z_j\bar z_f\rangle_q,\qquad
         K_{ij}^+=\langle z_i^2\bar z_j^2(1+|z_f|^2)\rangle_q .
$$
以下会证明，在上述概率范围内，
$$
   \boxed{\quad
           H_i(j,f)\lesssim b\sqrt g\,\lambda_{ij}^{-1},\qquad
           \sup_{j\in D}\sum_{i\in D}K_{ij}^+\lesssim r^3 b^2 .
          \quad}                                                    \tag{3}
$$
第二式让一枚真二荷留在原处，只在另一点求和。无需 $K_{ij}^+$ 的逐点上界。已有 $V(i,f)\asymp\sqrt g,\ H_i(f,f)\asymp b$，故 $V(f,f)\lesssim1$。

## 保留分母的六腿比较

记 $h_j=V(j,p),\ a=V(p,f)$。在余图外添一个独立单位球面点 $e$，把
$B=|z_{f+\delta_e}|^2$ 当作共同中性背景。对于原图的平面标签表 $Q$，有
$$
          \langle Q B\rangle_q=\langle Q(|z_f|^2+2/N)\rangle_q.
$$
所有项均非负。由[四标签三角式 (1)](../../large-charge/labelexchange.md#三角不等式)，
$$
 \begin{aligned}
      U_{ij}&=\langle z_i\bar z_j B\rangle_q
                                    \gtrsim V(i,j)+g ,\\
      \sqrt{\langle z_i\bar z_j |z_f|^2\rangle_q}
          &\ge\sqrt{V(i,f)V(j,f)}-\sqrt{V(i,j)V(f,f)} .
 \end{aligned}                                                       \tag{4}
$$
第一式在 $V(i,j)$ 小于足够小的常数倍 $g$ 时用第二式，否则用独立点给出的项。这避免对余图的所有短距离二点预先要求下界。上述交换均允许把每枚同号点标签换成非负窗，见[窗也可作一枚标签](../offdiagonal/window.md#把窗当作单腿)。

取 $B$ 为背景，在[六点三角式 (2)](../../large-charge/labelexchange.md#三角不等式)里用 $i,j,p,f$，有
$$
 \begin{aligned}
     U_{ij}\,\langle z_i^2\bar z_j^2 z_p\bar z_f\rangle_q
        \lesssim{}& K_{ij}^+\langle z_i\bar z_j z_p\bar z_f B\rangle_q\\
                 &+\langle z_i^2\bar z_j\bar z_f B\rangle_q
                               \langle z_j^2\bar z_i\bar z_p B\rangle_q .
 \end{aligned}                                                       \tag{5}
$$
左侧用 $B$ 中独立点的贡献，右侧用其恒等式。普通逐对抽取给出
$$
       \langle z_i\bar z_j z_p\bar z_f B\rangle_q
                 \lesssim (V(i,j)+g)\,a+\sqrt g\,h_j .
$$
用[同一双荷一起抽取 (5)](../../large-charge/labelexchange.md#同一双荷的两根必须一起抽)处理后两因子，得
$$
 \begin{aligned}
   \langle z_i^2\bar z_j\bar z_f B\rangle_q
       &\lesssim H_i(j,f)+\sqrt g\,H_i(f,f)
                         \lesssim b\sqrt g/\lambda_{ij},\\
   \langle z_j^2\bar z_i\bar z_p B\rangle_q
       &\lesssim H_j(i,p)+a H_j(i,f)+\sqrt g\, H_j(p,f).
 \end{aligned}
$$
由[活动端三角式 (3)](../traceaxis/active.md#换端时的两项)在 $j$ 处用中间窗 $f$，
$$
          H_j(i,p)\lesssim
              \big(V(i,j)H_j(p,f)+h_j H_j(i,f)\big)/\sqrt g .
$$
代回 (4)–(5)，得到
$$
     \langle z_i^2\bar z_j^2 z_p\bar z_f\rangle_q
         \lesssim
         \left(K_{ij}^++\frac{b^2}{\lambda_{ij}^2}\right)
                      (a+h_j/\sqrt g)
                          +\frac b{\lambda_{ij}} H_j(p,f).
                                                                    \tag{6}
$$
上述各式也包括 $i=j$。按[真实时间切口](../tensor/cut.md#原格点恒等式)将桥按先 $j$ 后 $i$ 的两次时间分成三段，得到 $(p,j),(j,i),(i,f)$ 的指定配对。它包含在 (6) 左边的正平面表中，同处停留也按两时刻的先后切开。对 $i,j$ 求和并乘二，因 $2\rho<3$，
$$
    \sum_i\lambda_{ij}^{-2}\lesssim r^3,\qquad
    \sum_j h_j/\sqrt g=r^3 a,\qquad
    \sum_j H_j(p,f)=2\int T_D\,d\mu^q_{p,f}.
$$
由 (3) 得
$$
     \int T_D^2\,d\mu^q_{p,f}
          \lesssim m_r^2 a + m_r\int T_D\,d\mu^q_{p,f}.
$$
末项用 Cauchy 吸收，得到 (2) 的第二式。

## 将附加读数留在一侧

以下所有预测和矩估计先在**原图**上作。记 $I_i=\delta_i/\sqrt g$、$c=b/g$。取
$$
 \begin{aligned}
      F_{ij}&=\frac{\lambda_{ij}}{b\sqrt g}
                              \Re(z_i^2\bar z_j\bar z_f),\\
      G_j&=\frac1{r^3 b^2}\sum_{i\in D}
                              \Re(z_i^2\bar z_j^2)(1+|z_f|^2).
 \end{aligned}
$$
两种读数的原图均值均有常数上界。第一种用[一枚磁窗 (3)](../offdiagonal/window.md#把窗当作单腿)，$B(d_{ij})\lesssim b/\lambda_{ij}$。第二种用[同页 (1)](../offdiagonal/window.md#结论)，$i\ne j$ 的每项至多 $C b^2/\lambda_{ij}^2$，$i=j$ 只付常数，$r^3 b^2\gtrsim1$。

按[三向平移](front.md#三向平移与单块高矩)完全相同的步骤作 $D'$ 的稀疏平均，此处 $D'$ 表 $F_{ij}$ 或 $G_j$。首先，$D'$ 的物理二阶范数至多 $R$ 的固定次幂，由 (1)、$b\lesssim g$ 及普通单窗高矩即可。故在跨间隙的消矩式中允许多付这个固定次幂，提高消矩阶数后仍是 $R$ 的任意负幂。

再核对[稀疏块的 (2)](sparse.md#每一块只取一次的高矩)所需表示。对 $F_{ij}$ 在
$$
           c^{-1}\Re(z_{I_i}^2\bar z_{f+t\lambda_{ij} I_j}^{\,2})
$$
取 $t$ 一次项再除以二。对 $G_j$ 的无 $|z_f|^2$ 部分用
$$
      c^{-2} \Re(z_{\lambda_{ij} I_i}^{\,2}\bar z_{I_j}^{\,2})
$$
乘 $r^{-3}\lambda_{ij}^{-2}$ 后求和。带 $|z_f|^2$ 时同权，改为
$$
      c^{-2}\Re(z_{\lambda_{ij} I_i+t f}^{\,3}
                               \bar z_{I_j+u f}^{\,3})
$$
取 $tu$ 项再除以九。每次用有限个有界非负参数插值。各份权的绝对值和有常数上界，所有同一对的正负窗响应有常数上界，因为 $\lambda_{ij} V(I_i,I_j)\lesssim1$。各块间的任意两枚窗仍是 (1) 所用的小相关量级。两种不同次数的多项式可分开处理。$c^{-2}=R^{o(1)}$，因 $g\lesssim r^{-1}$ 及 (1)。

最后核对同一平移块的高矩。这里把极化过的 $F_{ij}$ **合回原式**，因 (2) 的同块项是原来读数的高矩。对 $G_j$，在偶次矩的平面展开中，每个平移变量 $v$ 带权至多 $C_h r^{-3}$。在每份 $(i,v)$ 的求和中将 $i+v,j+v$ 改为独立遍历 $Q_{2r}$ 的位置，二者的联合权由 $C_h r^{-6}$ 逐项上控。平移后的 $f$ 也用共同磁窗罩住。因此前述[两种体积窗的高矩](front.md#三向平移与单块高矩)和 Hölder 仍给常数上界。

对 $F_{ij}$ 同样罩住 $f$ 后用 Hölder。只需估计
$$
         \frac{\lambda_{ij}}{r^3 b\sqrt g}
                   \sum_{v\in Q_{\lfloor r/4\rfloor}}
                                      z_{i+v}^2\bar z_{j+v} .
$$
展开任意固定的 $2p$ 次绝对矩，用普通逐对上界。每份独立均匀平移变量有三根腿。在同一份内相接只能接一对，付 $C/d_{ij}$。每一条跨份边的三阶范数至多 $C r^{-1}\log^{1/3}(2r)$，由三维普通红外点值界，因为任意位移下两独立平移的差的点权至多 $C r^{-3}$。每枚变量至多出现在三个因子中，可逐个积分，对涉及它的至多三个函数用三阶 Hölder，得到这些三阶范数的乘积。若有 $l$ 条份内边，则 $l\le2p$，矩的上界为
$$
       C_p\left(\frac{\lambda_{ij}}{b\sqrt g}\right)^{2p}
             d_{ij}^{-l}
             \left(\frac{\log^{1/3}(2r)}r\right)^{3p-l}
                                           \le R^{o(1)} .
$$
末步用 $\rho>1$、$g\gtrsim b=r^{-1+o(1)}$。这一步只按普通二点计三根腿，避免了四根腿在同一平移变量上时的不可积幂。

因此在各项经验矩估计中至多多付固定阶的 $R^{o(1)}$，块数至少是 $R$ 的固定正幂。取充分高的固定阶矩，沿用[远半空间预测与真实前缀](front.md#真实路径与稀少选择)即得 (3)。所需各点对的选择数也只是 $R$ 的固定次幂。由此完成证明。
