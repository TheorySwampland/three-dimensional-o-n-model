# 弱端桥走完后在原位置另开桥

**研究推导，待复核。** 三维零场最近邻球面，$N=3,4$，偶周期磁化率端点先取该温度的周期热力学极限，假设 W。在[有效尺度极限](baseline.md#如何取有效尺度极限)使用 $3/2<\rho<2$、向外幂 $1+\delta>1$ 及原有的空带。以下已选定一份合格的旧桥报告及其当前图 $q$。本页要处理的是**再读完一条任意弱端的桥以后**的条件律。该桥可以进入测试盒并耗尽其中若干处的大部分预算。

## 真实时间的切口

取[有序二访](restart.md#结论)中的 $S=z/\sqrt{g_s}$，$m_s=s^3 b_s$，$\alpha=1/\sqrt2$。在有效尺度的每个固定盒中使用格胞测度 $s^{-3}$ 倍计数，$G$ 是原图磁核的分离极限，$p_h=G*h$。每条普通桥按实际时间测量，位置除以 $s$，时间除以 $m_s$。记
$$
       d\nu=d\mu^q_{W,f}(\gamma),\qquad p=q-T^\gamma ,
$$
其中 $T^\gamma$ 用原始单位，$f$ 是非负非零光滑紧支磁窗，$W$ 是任意非负磁端，以 $V_q(W,f)=1$ 为单位。这里 $V_q$ 用 $S$ 的规范。$W$ 可以随旧桥改变。另在 $p$ 上开一条 $u\to h$ 桥。$u,h,\phi,\psi$ 是固定光滑紧支窗，$u\ge0$。读数 $|J_t|\le1$ 可看完 $\gamma$，还可看新桥到 $t$ 为止的全部格步和已读时间，不能预读剩余停留或实际终点。允许辅助随机数。

写 $I_t$ 为新桥位置，$\zeta$ 为寿命。则
$$
 \boxed{\begin{aligned}
  &\int d\nu\int d\mu^p_{u,h}
         \int_{0<t<l<\zeta}
               J_t \phi(I_t)\psi(I_l)\,dt\,dl\\
  &\qquad=\alpha\int d\nu\int d\mu^p_{u,\psi p_h}
                \int_0^\zeta J_t\phi(I_t)\,dt+o(1).
 \end{aligned}}                                                     \tag{1}
$$
误差对这些读数一致。有号终窗只用于积分。固定窗与位置都在定标空间，不要求窗的支撑彼此分离。

## 两份带场测度

用[给出辅助桥的角图](../onset/guest.md#在余图作两次平均)的记号，在图 $p$ 的三个实轴 $X,Y,Z$ 各取 $\sqrt2$ 倍实际坐标。单点不包含磁单位，磁窗另乘 $s^{-3}/\sqrt{g_s}$。在 $Y$ 上加场 $\lambda Y(h)$，$\lambda>0$ 固定。由线性先取 $\phi,\psi\ge0$，以及 $h\ge u+f$ 并在测试区域有正底。一般 $h$ 可用两张这样的正窗相减。记 $P_a$ 为表 $a$ 的纵向配分除以零场配分，令
$$
       \overline{A}=\int d\nu\,(P_p/P_q) A_p .
$$
若在 $p$ 上再读新桥，带场权写成两条零场桥共表测度乘 $P_{p_*}/P_q$，$p_*$ 为两桥都完成的表。

两份带场权均可在固定 $\lambda$ 时撤去，允许乘新桥在固定紧区的总时间的任意固定次幂。理由如下。

1. 取覆盖全部普通窗的非负光滑大窗 $F$，$V_q(W,F)$ 有界，由[换胞](adjacent.md#结论)。在 $q$ 上普通磁四阶由[角词](chamber.md#结论)取高斯值到小误差。因此按[弱腿末图 (3)](../arrival/linear.md#结论)，$p,p_*$ 的 $h$ 方差依测度趋于 $G(h,h)$，四阶亏损趋零。单变量根乘积给两个配分比均趋一。
2. 配分比有任意固定阶矩。用 Jensen 把场强乘该阶数，在末图先展开指数，正轴放开配对，所有普通端用 $F$ 盖住，弱端按[弱端同窗磁矩 (4)](../unmarked/extra/weak.md#同窗磁矩)只付一次 $V_q(W,F)$。第 $2j$ 项的配分系数至多 $C^{j+1}(2j+3)!!/(2j)!$。再用[两条桥的时间高矩](restart.md#多添普通桥)和 Hölder 即得断言。
3. 若只读新桥的无场边缘，按[换序 (2)](../overlap/reopen.md#有限图的弱端)可去掉 $\gamma$，总变差误差趋零。以时间高矩截断，故新桥的零、一次及有序两次读数均可用 $q$ 上[有序二访 (1)](restart.md#结论)，此时取普通起窗，除掉质量规范以后再还原。普通窗的端点极限由磁角词给出。

## 均值中的两张核

在 $p$ 上按[双角比较 (3)–(4)](../duplicate/angle.md#逐路差和双角上界)记
$$
 \begin{aligned}
 B_{ij}&=\langle X_i X_j Z_i Z_j\rangle_{p,\lambda},\\
 D_{ij}&=\lambda^{-2}\langle X_i X_j(Y_iY_j-Z_iZ_j)\rangle_{p,\lambda}.
 \end{aligned}
$$
$C_{ij}$ 为该页用两次条件角均值所得的上界。则
$$
             0\le\overline C_{ij}-\overline D_{ij}
                       \le\lambda^{-1}\sqrt{2\overline D_{ij}\,\overline B_{ij}}.
                                                                    \tag{2}
$$
关键是在右侧 $B$ 中同时处理弱端和任意场强。写 $D_i^0=(X_i^2-Z_i^2)/2$，$K_q(i,j)=\langle z_i^2\bar z_j^2\rangle_q$，后者用 $X,Z$ 平面和未定标的 $z=(X+\mathrm i Z)/\sqrt2$。本页的 $K_q$ 专指这一二荷核。则
$$
  \boxed{\quad
       \overline B_{ij}
          \le \langle X(W)X(f) D_i^0 D_j^0\rangle_q
          \le \tfrac12 K_q(i,j)+\int T_i^\gamma T_j^\gamma\,d\nu .
        \quad}                                                     \tag{3}
$$
第一步在 $p$ 上将 $X_i Z_i$ 旋为 $D_i^0$。在 $q$ 的带场读数中让两端磁腿按 $X$ 配对，场在 $Y$ 上。两标记均不在磁路上的项恰为 $\overline B_{ij}$。其余项非负，因为磁路只携带 $X$ 轴，带奇数标记的独立圈因两色相减而消失。
再按 $X,Z$ 与余轴分块。给定振幅后，$X(W) X(f)D_i^0D_j^0$ 在第一平面是非负系数角词和，随本块振幅递增。另一块的场配分也随自己块振幅递增。由[两块振幅的格条件](../../os/vector/cluster.md#振幅单调差与正链权)，可以用零场读数上控带场读数。这里先撤掉整份场，故常数与 $\lambda$ 无关。

在该零场读数中按[真实时间切口](../tensor/cut.md#原格点恒等式)，两枚标记都在弱桥上给出 (3) 末项。一枚上路的情形为零。都不上路时，磁腿改用第三轴，因而可再用两块格条件把无标记的弱桥以质量一提出，剩余的原图读数为 $K_q(i,j)/2$。上述切口在同点时仍成立，按两种次序合计即为时间平方。

## 重合位置的费用

以 $\sum_r$ 表在固定定标紧盒内只对 $1\vee |i-j|_\infty\asymp rs$ 的点对求和，$r$ 取二进比例，$s^{-1}\lesssim r\lesssim1$，底档含同点。任给充分小的 $\epsilon>0$，有
$$
 \begin{aligned}
   m_s^{-2}\sum_r\overline B_{ij}&\lesssim_\epsilon r^{3-2\rho-\epsilon},\\
   m_s^{-2}\sum_r\overline D_{ij}&\lesssim_{\lambda,\epsilon} r^{3-\rho-\epsilon}.
 \end{aligned}                                                       \tag{4}
$$
第一行的弱桥时间部分总和有界。对二荷部分，取 $d'\asymp rs$。在[单锚点求和](stay.md#只固定一个标记)用两枚反号真二荷，不加磁窗。
具体将 $j-i$ 在这一档求和除以 $d'^3$，每处二荷先除以 $c_{d'}a_{d'}\le B_{d'}$。用[多点算子](multi.md#结论)及[三分量代入](../fock/orbit.md)，向外幂取[改进值](../fock/pursuit.md#结论及沿用的输入)。在[多模板](../fock/hinge.md#在同一侧付两份偏差)给该档权 $r^\epsilon$，其二进和有限，所以按[有效尺度约定](baseline.md#如何取有效尺度极限)可同时取
$$
      \sum_r K_q(i,j)\le C_\epsilon s^3 d'^3 r^{-\epsilon} B_{d'}^2
$$
（左边对两处求和）。代 $B_{d'}\lesssim r^{-\rho}b_s$ 即得所需。有界底档直接用实际自旋有界及 $s^\rho b_s\gtrsim1$。

第二行是 $h\to h$ 新桥上有序两次时间。给出第一处后，第二处只在有界数目边长 $O(r)$ 的小胞内。用紧集总时间和最大胞时间之积。为写清粒度，对任意充分大的固定奇数 $a$，新桥在该档小胞的 $a$ 次定标时间求和，无场积分至多
$$
                  C_a r^{a(3-\rho)-C_0}
$$
其中 $C_0$ 不随 $a$ 变。按[普通编号的分格](restart.md#多添普通桥)，放开弱桥后分离项有此界。递推选择 $M=M_a$ 足够大，使未分离项的系数小于 $M^{a(3-\rho)-C_0}/2$，底部用 $s^3/m_s^a$。先在 $M$ 进制相应各档使用，再用固定有界重叠覆盖一般二进档。由最大值的 $a$ 阶界、总时间高矩和配分比高矩得 (4) 第二行。

在每一固定档，第二行先取格距上极限后可去掉常数对 $\lambda$ 的依赖，由撤场及无场时间矩即可。取 $3-3\rho/2-\epsilon>0$，在各档作 Cauchy。先固定 $\lambda$ 用 (4) 舍去尾档，再逐档取上极限，给出
$$
     \limsup m_s^{-2}\sum_{ij}(\overline C_{ij}-\overline D_{ij})
                                             \lesssim\lambda^{-1}. \tag{5}
$$

## 在第二刀换端

记 $P_\psi=m_s^{-1}\sum_j\psi(j/s)X_j v_j$，其中 $v_j$ 是在 $Y,Z$ 角图上的条件磁化除以 $\lambda$。第一刀的 $U_J$ 按[在同一平面读前段](../duplicate/angle.md#两处用同一平面)从 $u$ 出发。角图以外先给完整的 $\gamma$，所以 $|U_J|$ 的二阶矩比较只用 $u\le h$，不将弱腿 $W$ 放进这一步。

按[两刀拼接 (5)](../duplicate/angle.md#逐路差和双角上界)，在每份余图上将带场的第一项换成 $\langle U_J P_\psi\rangle_{p,\lambda}$ 的误差，总和按 (5) 支付。第二项用 $\alpha\langle U_J X(\psi p_h)\rangle_{p,\lambda}$。设 $Q=G(\psi p_h,\psi p_h)$。由本页撤场及新桥的有序二访，
$$
 \begin{aligned}
   \overline{D(\psi,\psi)}&\to\alpha^2 Q,\\
   \overline{\langle P_\psi X(\psi p_h)\rangle_{p,\lambda}}
        &\to\alpha Q,\qquad
   \overline{\langle X(\psi p_h)^2\rangle_{p,\lambda}}\to Q .
 \end{aligned}
$$
这里第一行是 $m_s^{-2}\sum_{ij}\psi(i/s)\psi(j/s)\overline D_{ij}$。合用 $\langle P_\psi^2\rangle=C(\psi,\psi)$ 即知 $P_\psi-\alpha X(\psi p_h)$ 的平均平方误差上极限至多 $C/\lambda$。同一计算将 $\psi$ 换成 $\phi$，再用 $\langle |U_J|^2\rangle\le\langle P_\phi^2\rangle$，给出 $\lambda\ge1$ 时后者的统一上极限。最后用 Cauchy，固定 $\lambda$ 撤去两条实际路径上的场，再送 $\lambda\to\infty$，即证 (1)。

## 可读出的任意阶时间

令 $J$ 只看 $\gamma$ 且 $|J|\le1$。对任意 $n\ge1$ 及固定光滑窗 $\phi_i$，有
$$
 \boxed{\begin{aligned}
    &\int J\,d\nu\int d\mu^p_{u,h}
              \int_{0<t_1<\cdots<t_n<\zeta}
                              \prod_{i=1}^n\phi_i(I_{t_i})\,d\mathbf t\\
    &\quad=\alpha^n\int J\,d\nu
         \int p_u(x_1)\phi_1(x_1)
              \prod_{i=2}^n\big[G(x_{i-1}-x_i)\phi_i(x_i)\big]
                    p_h(x_n)\,d\mathbf x +o(1) .
 \end{aligned}}                                                     \tag{6}
$$
右侧 $\int J\,d\nu$ 单独作因子。$n=1$ 由[一枚普通标记](restart.md#多添普通桥)的经验平均，取 $u,h$ 的极化。$n\ge2$ 时用 (1) 于最后两枚标记，令前 $n-2$ 枚的有序积分乘 $J$ 作第一刀的历史权。先截为有界，再以高矩去掉截断。
于是少去最后一枚，终窗改成 $\phi_n p_h$，再用归纳假设。紧集内的 $p_h$ 光滑，因可将导数移给窗，故这是容许的终窗。证明没有假定新桥的总寿命或实际路径直径在整格上紧。
