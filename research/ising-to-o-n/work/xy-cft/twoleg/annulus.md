# 原格上固定剂量正场对环的分隔

**原格推导，待复核。** 三维最近邻铁磁 XY，取 $\beta_\chi$，全格零场取自由穷竭。记
$$
      g_r=G_\infty(0,r e_1)=a_r^2,\qquad
      b_r^2=C_\infty(2\cdot0-2r e_1),\qquad
      \Gamma_r=r^3 b_r,\qquad H_r=(r^3a_r)^{-1}.
$$
用[有限自由环](../winding/replace.md)的几何，
$$
       \mathcal L_R=Q_{8R}\setminus Q_{\lfloor R/8\rfloor},
       \qquad I_R=Q_R\cap\mathcal L_R,\qquad B_R=\partial Q_{8R}.
$$
$u,v$ 分别是支于 $I_R,B_R$ 的任意非负纵场，$K_h(u,v)$ 为当前非负纵场 $h$ 下横向核在这两个端权上的和。记 $F_R(w)$ 为加场 $w$ 后，$I_R,B_R$ 的零角联合 Haar 密度除以各自密度乘积所得比值的对数。

## 结论

取 $w=H_r\mathbf1_{Q_{6R}\setminus Q_{2R}}$。有固定 $r_0,D_0,C,c>0$，对全部 $r\ge r_0,\ R\ge D_0 r$，
$$
 \boxed{\qquad
       K_{u+v+w}(u,v)\le C e^{-cR/r},
            \qquad 0\le F_R(w)\le C e^{-cR/r}.
        \qquad}                                                    \tag{1}
$$
特别有[固定剂量正场检验 U](../winding/replace.md)，从而[任意多个同号腿的硬端替换 (2)](../winding/replace.md#结论)可用。推导不要求磁场的全格距极限。与[逐窗加场](../screening/layer.md)相比，下面允许局部带入任意小倍数的放大盒命中误差，用同一份随机加场后的真实路吸收。无需先证明从任意两枚弱端出发的低阶相对时间矩。

## 只用哪些原格输入

* [全部尺度的单根命中](complete.md)及[近纪录后缀的超三半增长](../aperture/record.md#结论)，或[修正纪录 (1)](../aperture/drift.md#结论)，给普通磁化率 $X_t/X_s\lesssim (t/s)^{3/2+\sigma}$ 于 $t\le s$，且盒单位磁场无高斯弱聚点。特别，由[普通增长历史](../pole/history.md)，有 $g_r\asymp X_r/r^3$，任意固定倍率下 $g,b$ 各自可比，并有
  $$
       d_s/d_t\lesssim(t/s)^\alpha,\quad d_l=b_l/g_l,\quad
       g_s/g_t\lesssim t/s,\quad b_t/b_s\lesssim (s/t)^\rho
               \quad(t\le s)                                     \tag{2}
  $$
  对某个 $\alpha>0$ 和 $3/2<\rho<3$ 成立。
* [同图同号两腿 (1)–(2)](../screening/joint.md)给零场普通桥命中常数 $\Lambda_L$ 一致有界。确实其乘积比较现在用[单根条件](complete.md#结论)而无历史费用，薄壳递推的每层只付几何因子，末步用[任一合格尺度的双弱端时间](../column/pair.md#消去已释放的辅助偶极)。也可直接用[超三半增长下的命中与时间 (2)](../aperture/product.md#结论)。以下只在无场、内区完整的有限图使用。
* [真二荷磁化率的区间增长](../aperture/interval.md)与[仅检验二荷的柱曲率界 (9)](../column/history.md#只检验真二荷磁化率)给标准柱曲率一致上界 H。因此[正边界一臂 (5)](../../os/vector/twist.md#同样的柱体给出完整体积的一臂估计)不超过 $C a_r$，两端相隔固定比例间隙的相对角曲率有常数上界。后一项用[分片及两端比较](../../lee/series.md#串联与分片)和柱体比较即可。

## 零场中保留放大盒命中

写 $J=Q_r(z),\ Q=Q_{10r}(z)$，$f$ 为 $Q$ 上的均匀概率。当前有限删弱图在 $Q_{Ar}(z)$ 完整，$A$ 是足够大的固定整数。$x,y$ 在此外，允许重合。$G,C$ 表本图零场点积及荷矩，$\nu=\nu_{xy}$ 为零场普通桥，质量 $G(x,y)$。末振幅为 $p$，$\mathcal P(D)=\{\gamma\cap D\ne\varnothing\}$，
$$
       Z=T_Q/\Gamma_r,\qquad \mathcal H=\int Z\,d\nu,\qquad
             \Delta=G(f,f)-G^p(f,f).
$$
要证任意固定 $\tau>0$ 有
$$
  \boxed{\qquad
    \nu(\mathcal P(J))\le
        \frac{C_\tau}{g_r}\int_{\mathcal P(Q)}\Delta\,d\nu
                           +\tau\,\nu(\mathcal P(Q)).
       \qquad}                                                     \tag{3}
$$
右侧的第一项**也限于命中 $Q$**，稍后还场时要用这一点。

由所列 $\Lambda_L$ 界及[单纪录的稀疏集 (2)](../aperture/thin.md#单个近纪录的稀疏集)，
$$
 \begin{split}
   \nu(\mathcal P(J))\lesssim\mathcal H,\qquad
           C(x+y-2f)/g_r+\int Z^2\,d\nu\lesssim\mathcal H,\\
   \int (T_E/\Gamma_r)^m\,d\nu
       \lesssim_m (|E|/|Q|)^{\zeta m}\mathcal H\qquad (E\subset Q) .
 \end{split}                                                       \tag{4}
$$
这里 $m$ 是充分大的固定奇数，$0<\zeta<(3-\rho)/3$。后两项用[双弱端时间](../column/pair.md#消去已释放的辅助偶极)合并 $C(x+y-2f)$，盒宽与 $r$ 的固定比例不影响常数。特别 $\mathcal H\lesssim\nu(\mathcal P(Q))$，由二次矩和 Cauchy。因此
$$
          \int T_E\,d\nu/\Gamma_r
                 \lesssim (|E|/|Q|)^\zeta\,\nu(\mathcal P(Q)) .     \tag{5}
$$

把 $Q$ 每轴二分，对每份取一座相距固定倍 $r$、边长固定倍 $r$ 的盒 $V\subset Q$。以边长 $l=\lfloor\lambda r\rfloor$ 的小格 $U$ 有界重叠覆盖各份，$\lambda$ 取小的固定正数。$V,U$ 也表示均匀概率。记
$$
      Y=G(y,f),\quad h_i=C(2i-x-y),\quad M(i,j)=C(i+j-x-y),
\quad S_i=C(2i-y-V),\quad B_i=C(i+U-y-V)
$$
其中 $i\in U$，后两项按该格选择。可设 $Y>0$，否则由普通 Wick 有 $\mathcal H=0$。由[完整内区的普通行](../column/pair.md#普通行下界)，在 $Q$ 内有 $G(i,y)\gtrsim Y$。另有
$$
      \sum_{U}\sum_{i\in U} S_i\lesssim\Gamma_r Y,\quad
      d_l\sum_{i\in U} B_i\lesssim\sum_{i\in U} S_i,\quad
      d_l\sum_{i\in U} M(i,U)\lesssim\sum_{i\in U} h_i .            \tag{6}
$$
第一项对每个 $V$ 先放大 $i$ 的和至 $Q$，再把 $V$ 端权放大为 $C f$，由[单弱端相对矩 (1)](../../non-gaussianity/interiorbox/envelope.md)及一访公式。后两项均是 $U$ 上的双弱端时间比较，所用端点分别为 $y,V$ 及 $x,y$，均在 $U$ 外。$\lambda$ 足够小时 $V$ 也在所有相应完整邻域外。

给定 $K\ge1$，将某一所属 $U$ 中 $S_i+d_l B_i>K b_r Y$ 的点取并为 $E$。由 (6) 有 $|E|\lesssim |Q|/K$。对 $i\in U\setminus E$，按[有限图差向换腿](../wire/anchor.md#弱端只出现一次)，
$$
 \begin{aligned}
      \int T_i G^p(U,V)\,d\nu
       &\lesssim [S_i M(i,U)+h_i B_i]/G(i,y)\\
       &\lesssim K b_r [M(i,U)+h_i/d_l] .
 \end{aligned}
$$
初图 $G(U,V)\ge2c_0g_r$，$c_0>0$ 与 $\lambda$ 无关。若某座 $U$ 有 $G^p(U,V)<c_0g_r$，则 $\Delta\ge c\lambda^3 g_r$，由所有逐点损失非负。对其余桥按上式求和，利用 (5)–(6) 与 (2)，得
$$
    \int_{\{\Delta<c\lambda^3g_r\}} Z\,d\nu
         \lesssim K\lambda^\alpha \mathcal H
                              +K^{-\zeta}\nu(\mathcal P(Q)).
$$
另一部分只需放在 $\mathcal P(Q)$ 上。由 Cauchy 及 (4)，其积分至多
$$
       C\sqrt{\mathcal H\,
             \nu\big(\mathcal P(Q)\cap\{\Delta\ge c\lambda^3g_r\}\big)} .
$$
先取 $K$ 足够大，再取 $\lambda$ 充分小。以 Young 不等式吸收 $\mathcal H$ 并放大后一事件的指标至 $\Delta/(c\lambda^3g_r)$，用 (4) 第一项即得 (3)。

## 同一份场路上的一枚剂量

将 $x,y$ 的非负端权分别记为 $u,v$，均在 $Q_{Ar}(z)$ 外。普通桥改用横向单分量单位，(3) 两侧同除以二并按端权求和。当前纵场为 $h$，可包括 $u,v$。假设 $Q_{8Ar}(z)$ 内图完整，且其中 $h_i\le H_r$。记 $\mu_h=\mu_{uv,h}$，总质量 $K_h(u,v)$。由[正交保护 (3)–(4)](../wire/field.md#完整格块的保护)，存在 $\delta>0$，使得先抽全部纵场腿之间的路、留出 $Q_{Ar}(z)$ 未动的那部分至少支付 $\delta\,\mu_h$，对任意非负路径读数均成立。确实将 $Q_{5Ar}(z)$ 内的场作为近场，各点磁化由全正外壁和随后加入的局部场上盖为 $C a_r+C H_r r^3 g_r\lesssim a_r$，近场的期望标签数因而有界。其余场与被保护盒分离，角曲率由 H 控制。保护常数不依赖稍后缩小磁化门槛的选择。

写 $\mathcal E$ 表示该保护事件，$\mathcal J$ 表示同时读取指定横路和全部场腿间路径的未归一测度。$D,T$ 分别是后者和指定横路消耗的平方振幅表，$G[b]$ 为以剩余平方振幅 $b$ 读的零场点积。初始平方振幅为 $q$。将 (3) 用于每份有保护的余图，再去掉右侧的保护指标，得
$$
 \begin{split}
   \delta\mu_h(\mathcal P(J))
     \le {}&\frac{C_\tau}{g_r}\mathcal J\!\left[
       \mathbf1_{\mathcal P(Q)}
          (G[q-D]\!(f,f)-G[q-D-T]\!(f,f))\right]\\
            &+\tau\,\mu_h(\mathcal P(Q)).
 \end{split}                                                       \tag{7}
$$
给定横路，$p^2=q-T$。先抽这条路再抽场路时，[抽路次序交换](../wire/dose.md#按一条路和全部场路的两种次序)给
$$
  \mathcal J\big[G[q-D-T]\!(f,f)\mid\gamma\big]=2K_h^p(f,f).
$$
另一方面 $G[q-D]\le G[q]\le G_h$，$G_h$ 为原图有场点积。记 $\Delta_h=G_h(f,f)-G_h^p(f,f)$。如果 $m_h(f)\le\epsilon a_r$，同号项至多 $m_h^p(f)^2\le\epsilon^2 g_r$，故 (7) 的期望至多
$$
             \int\Delta_h\,d\mu_h+\epsilon^2 g_r\mu_h(\mathcal P(Q)).
$$
特别，误差只按命中放大盒的质量收费。

取 $w'=(t/a_r) f$，$0<t\le1$。由[新增同向场](../wire/dose.md#新增的同向场)的有限图推导，
$$
            \int\Delta_h\,d\mu_h
               \lesssim \frac{g_r}{t^2}
                        [K_h(u,v)-K_{h+w'}(u,v)] .
$$
这里只用 $G(f,f)\lesssim g_r$、$m_h(f)\le\epsilon a_r$ 及增场配分比的二次异号项。给定任意 $\theta>0$，先定 $\tau$ 使 $\tau/\delta<\theta/2$，再取 $\epsilon$ 小使 $C_\tau\epsilon^2/\delta\le\theta/2$。于是
$$
 \boxed{\quad
     \mu_h(\mathcal P(J))\le
       C_\theta t^{-2}[K_h(u,v)-K_{h+w'}(u,v)]
                         +\theta\,\mu_h(\mathcal P(Q)).
     \quad}                                                        \tag{8}
$$


## 随机加场使误差落在同一张图上

恢复文首 $u,v$ 的支撑。置 $N=R/r$，取中心集
$$
       \mathcal Z=\{z\in r\mathbb Z^3:3R\le |z|_\infty\le5R\},
       \qquad
       c_z=2^{-\operatorname{dist}_\infty(z,\mathcal B)/r},
       \quad\mathcal B=\{y:7R/2\le |y|_\infty\le9R/2\}.
$$
在 $\mathcal B$ 中距离外缘至少 $2r$ 的径向区间，每隔 $4r$ 取首达位置并就近选一座 $J_z=Q_r(z)$。每条贯穿路至少经过 $cN$ 座互异的 $J_z$，其中心权为一。对 $Q_z=Q_{10r}(z)$，存在固定常数 $M$，使这些盒的点重叠数至多 $M$，且对每条贯穿路，
$$
 \sum_{z\in\mathcal Z} c_z\mathbf1_{\mathcal P(Q_z)}
   \le M\sum_{z\in\mathcal Z}c_z\mathbf1_{\mathcal P(J_z)}
                                 +C N^3 2^{-N/3}.                  \tag{9}
$$
确实距 $\mathcal Z$ 外部至少 $12r$ 的中心，其 $Q_z$ 由周围 $11r$ 内的网格小盒覆盖，邻居权比至多 $2^{11}$，反向重数有界。其余中心总权至多末项。这里只比较两种尺寸的命中次数，同一条路可能访问很多不同盒。

在 (8) 取 $\theta=1/(8M)$，固定其 $\epsilon$。如[逐窗加场的一枚剂量](../screening/layer.md#一枚窗的剂量)，取固定 $D\ge16A$ 和 $0<\rho_0\le1$。若在 $Q_{Dr}(z)$ 内图完整且 $h\le\rho_0 H_r$，则对于 $Q_z$ 内各点，
$$
          m_i(h)\lesssim a_{\lfloor Dr/2\rfloor}+\rho_0 H_r X_{Dr}.
$$
这是补满局部盒、外壁全正及[纵向响应上界](../../lee/response.md)的结果。由 (2)，首项至多 $C D^{-1/2}a_r$，次项至多 $C_D\rho_0 a_r$。故先取 $D$ 充分大，再取 $\rho_0$ 充分小即保证 $m_h(f_z)\le\epsilon a_r$，$f_z$ 为 $Q_z$ 上均匀概率。选固定 $0<t\le1$ 使 $M t/(|Q_z|a_r)\le \rho_0 H_r$。最后将 $D_0$ 取大，使所有这些 $Q_{Dr}(z)$ 都在加场带内。

对 $0\le p\le1/2$，在 $\mathcal Z$ 中各中心独立以概率 $p$ 入选，集合记为 $S$，写
$$
     w_z'=(t/a_r)f_z,\quad h_S=u+v+\sum_{z\in S} w_z',\qquad
             \Phi(p)=\mathbb E_p K_{h_S}(u,v).
$$
每张图在全部测试处都满足 (8) 的前提。有限个独立选择给
$$
        -\Phi'(p)
             =\sum_{z\in\mathcal Z}\mathbb E_p
             [K_{h_{S\setminus\{z\}}}(u,v)-K_{h_{S\cup\{z\}}}(u,v)] .
                                                                    \tag{10}
$$
每项非负。对每座 $J_z$ 在 $h_{S\setminus\{z\}}$ 中用 (8)。真实横路权随加场逐路不增，见[逐路增压比](../screening/layer.md#在一层内逐窗加场)，故左侧可减为 $\mu_{h_S}(\mathcal P(J_z))$。另一方面，由独立选择及 $1-p\ge1/2$，
$$
      \mathbb E_p\mu_{h_{S\setminus\{z\}}}(\mathcal P(Q_z))
             \le2\,\mathbb E_p\mu_{h_S}(\mathcal P(Q_z)).
$$
这一步让所有误差在同一份随机底图上计数。

把 (8) 取期望，乘 $c_z$ 再求和。记 $Z(p)=\sum_z c_z\mathbb E_p\mu_{h_S}(\mathcal P(J_z))$。由 $c_z\le1$、(9)–(10) 及径向首达，
$$
 \begin{aligned}
      cN\Phi(p)&\le Z(p)\\
       &\le C_\theta t^{-2}[-\Phi'(p)]
                   +2\theta M Z(p)+C\theta N^3 2^{-N/3}\Phi(p).
 \end{aligned}
$$
因此 $D_0$ 充分大时 $-\Phi'(p)\ge c' N\Phi(p)$。由 H 和两端分隔，$\Phi(0)\le C$，积分给 $\Phi(1/2)\le C e^{-c'N/2}$。对每份 $S$，$h_S\le u+v+w$，逐路增场比较即得 (1) 首式。

## 正场检验

用[正背景混合压强 (2)](../risk/background.md)，再把两端等强有限场分别送至硬钉，得到 (1) 的第二式。给定任意目标误差，先固定足够大的 $N_0$，令 $r=\lfloor R/N_0\rfloor$，再送 $R$ 至无穷。因 $a_R\le a_r$，
$$
               H_r/H_R=(R/r)^3(a_R/a_r)\le (2N_0)^3
$$
对全部充分大 $R$ 成立。因而确有
$$
     \boxed{\quad
       \inf_{T<\infty}\limsup_{R\to\infty}
        \inf_{\substack{0\le w\le T H_R\\
                   \operatorname{supp} w\subset Q_{6R}\setminus Q_{2R}}}
                       F_R(w)=0 .
         \quad}
$$
这里 $T$ 只随目标误差改变，全程没有用到 $a_R$ 或 $b_R$ 的正规变化。
