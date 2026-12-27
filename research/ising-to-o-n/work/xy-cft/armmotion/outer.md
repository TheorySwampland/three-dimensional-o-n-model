# 任一共形不动场处的内洞到整张外部

**原格至极限推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，全格律为 $p$。取任意格长 $r\to\infty$，只要求在单位 $r$ 上磁场趋于一份[伸缩不动场](../oddgain/fixed.md)。本页把[内洞的平方预测 (1)–(3)](../stress/outside.md)用于该列，无需 W。先只切内盒。

## 结论

$Q_l=[-l,l]^3\cap\mathbb Z^3$。记
$$
      p_l(Z)=E_p[Z\mid s_{\partial Q_l}],\qquad
      m_l(Z)=E^{\rm free}_{Q_{4l}}|p_l(Z)|
$$
用于支在 $Q_l$ 内的读数。设 $Z_r$ 支在 $Q_r$，允许每个格距有界而没有共同上界，满足 $\limsup m_{2r}(Z_r)\le1$。存在只看不动场和原格上盖的 $D,C<\infty$，对 $Q_{\lfloor Dr\rfloor}$ 外任意原格读数 $H_r$，$\sup_r\|H_r\|_\infty<\infty$，有
$$
 \boxed{\quad
         \limsup_r |E_p[Z_r H_r]|
                    \le C\limsup_r\big(E_p|H_r|^2\big)^{1/2}.
       \quad}                                                       \tag{1}
$$
两端可作各自私有处理。若 $q$ 是在 $Q_r$ 内删去任意一批边后的自由律，则对外部任意事件
$$
           \limsup_r q(E_r)\le C'\sqrt{\limsup_r p(E_r)} .          \tag{2}
$$
特别地 $q(E_r)\to0$ 若 $p(E_r)\to0$。反向 $p(E_r)\le C'q(E_r)$ 由[单向删边](../../ising-ii/annulus/twist.md#任意记录与删边集合)。把 $Z_r$ 取为归一删边因子时，$m_{2r}$ 按[互离删边的配分比](../smoothing/pair.md#反向比较的方向)至多为常数，故 (1) 给 (2)。

## 固定的双切环

为说明[匹配单环](../stress/gate.md#所用的一个双切环)的输入，可把加噪实表换成给定有限只光滑磁窗后按有界连续概率独立产生的有限字母表。取 $A=256$，$s$ 为大格长，在 $Q_{4As}\setminus Q_{\lfloor s/2\rfloor}$ 上用自由律 $\mathbb Q_s$，$U=Q_{2s}\setminus Q_s$、$V=Q_{2As}\setminus Q_{As}$ 分别取全体角。存在一列有限表 $Y_{s,k}$，每个 $k$ 固定后只用固定数目的字母和磁窗，都支在 $Q_{As}\setminus Q_{2s}$，使
$$
   \lim_{k\to\infty}\limsup_s E_{\mathbb Q_s}
      \left\|\mathcal L(U,V\mid Y_{s,k})-
         \mathcal L(U\mid Y_{s,k})\otimes
         \mathcal L(V\mid Y_{s,k})\right\|_{\rm TV}=0.             \tag{3}
$$

取奇数 $R$ 最接近 $s/k$，在中间 $8s$ 到 $16s$ 的厚层按宽 $R$ 格胞排布完整立方环，内外边缘各留 $10R$ 余量。每胞用[局部投影和有限化](../relative/matched.md#先做一个有余量的局部试验)中的理想磁字母 $T$，不作重块。它只读本胞。该文 (2) 的每个局部检验都在完整 $Q_{8R}$ 自由参考中成立，出发是[原格有底表的分段分隔](../twoleg/ramp.md)和[平滑表的正交差](../multiplication/average.md)。只取所需的固定小 $\eta_0$。在 $\mathbb Q_s$ 下，间距大于二十格胞的任意一批检验标记仍有该文 (10)。确实各自的 $Q_{8R}$ 都完整，按[先切多组自由参考](../transmission/finite.md#一份真场上的多盒)计费，单向比较在已删弱图中仍用原格曲率上盖。于是[真实后验的逐树分隔](../relative/matched.md#真实报告环的分隔)逐项成立。外端改为当前图的余部不影响真实条件核，用中间的完整环和格点 Markov 性即可。给定字母后 $U,V$ 的平均条件全变差至多 $C(1+k)^2e^{-ck}$，得到 (3)。先固定 $k$ 再送 $s$，无需在穿孔图上预设磁场收敛。

## 单列上的外球界

使用[固定插入的径向向量 (2)](../stress/cap.md)。列出该证明所用全格距前提在本列上的替代。

* [不动场的定标和真应力](../oddgain/fixed.md#真应力)给 $\tfrac12<\Delta<\tfrac34$、$B>0$，单重的维三真应力即面对角磁模板的标准定标。[分离的应力 Ward 恒等式](../stress/remove.md)只在该极限场上使用。以有限个分离磁模板代外圈的应力，再在距离有余量时逐次取径向极限，仍可作所有分离的多应力配对。
* [格点模板的壳界 (2)](../stress/visitor.md#所用应力的壳界)先固定物理宽度 $\delta$ 和距离上界。物理半径的正紧集上，标准磁窗的分离核沿给定列收敛，在每个固定倍率用同一场的共形变换。所需标准柱曲率和格点自由预测的[单镜传递 (11)](../screen/crossbox.md#任意幂的传递)已在原格成立。各固定小正比例的全正磁化上盖用[两阶接线](../aperture/kernel.md#两阶接线)，比值在固定比例先取极限。随后对角地送 $\delta\downarrow0$ 及距离上界趋于无穷。
* 含一枚 $Z_r$ 的分离极限先在一张有余量的平面上使用 Cauchy。该平面上 $Z_r$ 的范数由 $m_{2r}$ 和两盒删边控制。磁词侧在同一份场中收敛。于是[不包住插入的各球通量](../stress/visitor.md#不包住-z-的球)在盒外的解析推移及特殊共形通量的无穷远消失使用相同常数。这里的大球先固定物理半径再取极限，最后才令该半径趋于无穷。故[依次积分](../stress/cap.md#依次积分)给远处磁窗多项式 $F$ 的极限界 $|[Z F]|\le C\|F\|_{L^2(P)}$，$P$ 为本列不动场。
特别地，任一有限磁窗表若离 $Q_r$ 有该界所需的固定大余量，按自身概率核产生有限记录 $Y$ 后，对任意一致有界的 $g_r$ 有
$$
        \limsup_r\left(|E_p Z_r g_r(Y)|-
                              C(E_p|g_r(Y)|^2)^{1/2}\right)\le0 .     \tag{4}
$$
确实磁信号有号律的矩极限按[固定表的平方估计](../stress/outside.md#固定表的平方估计)取得。其统一指数矩先在 $2r$ 上作预测，再切 $8r$ 的盒，在外部自由图用同色 Wick 和[原格两阶单位 (1)](../aperture/kernel.md)的共同上盖。碰撞带亦用该式中 $3/2-\alpha$ 的局部可积上盖。由矩唯一性和有界连续核可传到各个输出概率。对每张固定表只含有限个数值，$g_r$ 也可取子列收敛。表中的归一窗如果按 $R$ 而非 $r$ 定标，固定 $k$ 后 $R/r$ 趋于固定正数，沿本列方差比对应同一场。$C$ 与表的大小无关。

## 从有限表到任意外部

按[两端的密度换元 (3)](../stress/vacuum.md#权放在远端)取 $n=\lfloor Dr\rfloor$，$s=\lfloor2n/(3A)\rfloor$，$D$ 大到 $s/r$ 满足上节外球余量及 $8r<s/4$。以 $\pi$ 表 $Q_{4As}$ 完整自由盒的律。置
$$
   f(U)=E_\pi[Z_r\mid U]\,\frac{d\pi_U}{d(\mathbb Q_s)_U},
   \quad f_0(U)=\frac{d\pi_U}{d(\mathbb Q_s)_U},\quad
   \rho(V)=\frac{dp_V}{d\pi_V}.
$$
三者一致有界。前一项先在 $2r$ 的真角层预测，同时切 $8r$ 和 $s/2$ 盒即可，其余只用固定比例删边。原测试 $H_r$ 可先在 $\partial Q_n\subset V$ 上作条件平均，二阶范数只减小。
归一到 $|H_r|\le1$，取
$$
      g_r(Y)=\frac{E_{\mathbb Q_s}[\rho H_r\mid Y]}
                         {E_{\mathbb Q_s}[\rho\mid Y]},
                \qquad Y=Y_{s,k},
$$
分母为零时取零。于是 $|g_r|\le1$。按 $\mathbb Q_s$ 给定 $Y$，以 (3) 分离 $f$ 和 $\rho(H_r-g_r)$、$f_0$ 和 $\rho(|g_r|^2-|H_r|^2)$，后两枚外端量的条件均值分别为零及非正。换回全格即得
$$
   |E_p[Z_r(H_r-g_r)]|\le C b_{s,k},\qquad
   E_p|g_r|^2\le E_p|H_r|^2+C b_{s,k}
$$
其中 $b_{s,k}$ 为 (3) 中送极限前的误差。先固定 $k$ 用 (4)，再送 $k\to\infty$，即得 (1)。此处只证明真空外部的均值比较，尚不能直接把 $m_{2r}$ 换成全格均值或同时切去外部。
