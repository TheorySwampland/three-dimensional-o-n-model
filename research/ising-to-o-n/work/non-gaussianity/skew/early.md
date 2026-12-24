# 较早报告挑出的稀疏位置也可删去

**研究推导，待复核。** 在[两枚磁开关](../cascade/switch.md)的三维最近邻 $N=3,4$ 周期磁化率端点 $\beta_*$，在[预定候选](../cascade/menu.md)之外，允许每个目标看一段实际报告后再任意挑选一批测量位置。即使切向距离与盒长同阶，要承担必要费用的振幅协方差也须在距这批测量至多 $R v^{1-a}$ 张面内放大。$a>0$ 可以任意小。以下没有把这段时间缩到 $vR$ 以内，也没有证明无条件的磁亏损下界。

## 结论

沿用[逐面时钟 (2)](../cascade/switch.md#一份时钟)的记号，取幂八，$n=R^3,\ b=b_R,\ Y=nb^2$，二进纪录满足
$$
     b_l\lesssim (R/l)^\rho b,\qquad
                 1\le l\le R,\quad \rho=1+\eta .
$$
固定 $0<\delta<a<1$，按两者取 $\eta>0$ 充分小。对 $1/R\le v\le1$ 的二进法向档，记 $D(j,v)$ 为测量点 $k$ 在目标 $j$ 后方该档时的时段。设这批测量点最小的第一坐标为 $p_{jv}$。只考虑时段非空者，置
$$
                    u=v^{1-a},\qquad
                    r_{jv}=p_{jv}-\lceil R u\rceil.
$$
令 $\mathcal F_{jv}^-$ 为读完第 $r_{jv}$ 面时的报告，尚未开始时取平凡域。对各 $j,v$ 可按 $\mathcal F_{jv}^-$ 任意选择该段中的位置集 $S_{jv}$，只要求逐路径
$$
                             |S_{jv}|\le C n v^{2-\delta}.
$$
则存在 $c>0$，使得
$$
  \boxed{\quad
   \frac1Y\sum_{j,T=P,Q}
       \mathbb E_\nu \int_{D(j,v)}
       \sum_{k\in J_s\cap S_{jv}}\lambda_k |K_{Tq_jk}|^2\,ds
                         \lesssim \tau v^c .
                \quad}                                               \tag{1}
$$
这里 $\sum_{j,T=P,Q}$ 表示对全部目标、两枚开关求和。无须预设挑选规则的复杂度。

应用时，在[每个目标的检验 (3)](../cascade/switch.md#一份时钟)中把入选下限取为 $b^2v^{-1+\delta/4}$，还可以要求入选点对满足
$$
  \boxed{\quad
       \sup_{t\le\mathrm{end}(r_{jv})} C_{jk}(t)
                            < b^2 v^{-1+\delta/2}.
                     \quad}                                          \tag{2}
$$
未开始时只看初值。确实先挑不满足 (2) 的位置。因 $C_{jk}$ 是非负超鞅，弱一次最大不等式和[薄层行和](../cascade/exchange.md#合并)将每个 $j,v$ 的期望点数控制在
$$
       \frac{C Y v^{1-2\eta}}{b^2 v^{-1+\delta/2}}
                                = C n v^{2-\delta/2-2\eta}.
$$
若点数已超过 $n v^{2-\delta}$ 则改选空集，每个目标发生这种更改的概率至多为 $C v^{\delta/2-2\eta}$。其余按 (1) 删除。对任意固定 $v_0$，可先把检验中的档限制在 $v\le v_1<v_0$。固定 $u_0>0$，在 $D/\tau,\tau\to0$ 的列上使用原检验的阈值 $2u_0$，(1) 的和除以 $u_0$ 趋零，更改的档给出 $O(v_1^{\delta/2-2\eta})$ 的比例上界。放回 $v_0$ 再送 $v_1\downarrow0$，即保留原检验在阈值 $u_0$ 的结论。

## 任意固定枚未来点的预测

此节只用零场原图 $\mu$，固定有限 $N\ge2$。令 $\mathcal P$ 是给定第一坐标不超过零的全部真实自旋，$q_i$ 是固定实无迹二次型。取任意固定 $m$ 个位置 $i_l$，第一坐标均至少 $uR$，$1/R\le u\le1$。置
$$
       D_l=1\vee\min\left(uR,\min_{k\ne l}|i_k-i_l|_\infty\right),
              \qquad D_*=\min_l D_l.
$$
内层空最小为无穷。对于任意固定 $2\le p<\infty,\ \zeta>0$，
$$
  \boxed{\quad
    \left\|\mathbb E_\mu\left[\prod_{l=1}^m q_{i_l}\ \middle|\ \mathcal P
                                              \right]\right\|_p
       \lesssim_{m,p,\zeta}
        (R/D_*)^\zeta\prod_{l=1}^m b(R/D_l)^\rho .
              \quad}                                                  \tag{3}
$$
相较于[两点估计](../discovery/tilt/tensor.md)付一项任意小的幂，允许不同点采用不同的最近距离。

用[保持消矩的逐层平均 (3)–(4)](../symmetric/chart.md#保持消矩的逐层平均)的 $\psi_h$，取阶 $k$ 充分大，进位整数记为 $B$。置 $\xi=c_m(D_*/R)^\lambda$，$\lambda>0$ 取到 $m\rho\lambda<\zeta$，$c_m$ 足够小。每点从 $h=1$ 起，平滑至 $h=1\vee\max\{B^l:B^l\le \xi D_i,\ l\ge0\}$，空集时保留点质量。按 $h$ 递增进行，各级内逐枚替换。因此每次从 $h$ 到 $Bh$ 时，其余点当前的支撑半径至多 $2Bh$，允许它们已有部分停在较小的尺度。

考虑替换第 $i$ 枚的乘积之差向 $\mathcal P$ 的投影 $U$。其二阶范数的平方由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)等于这份乘积差与镜像的期望。展开本枚读数从 $\psi_h$ 到 $\psi_h*\omega_{Bh}$ 的变化及镜像变化，只在原侧对本枚读数用消矩。它距其余 $2m-1$ 枚中心至少 $D_i$，允许其余中心之间重合。$Bh\le\xi D_i$，故由[局部插入的差分 (2)](../symmetric/chart.md#局部插入的差分)及离散 Taylor 公式，写 $d=D_*/R$，有
$$
     \|U\|_2
           \lesssim_{m,k} (Bh/D_i)^{k/2}
                     [b\,\max\{R/h,1/(\xi d)\}^{\rho}]^m .
$$
右边方括号来自每个当前读数的固定高矩。未停者的尺度不小于 $h$，已停者的尺度不小于 $\xi D_*/B$，用 $\psi_1$ 时仍满足同一界。镜像一侧只付系数绝对和。条件 Jensen 和 Hölder 给 $\|U\|_{2p}$ 同一右边去掉消矩因子。插值到 $p$ 阶后，消矩幂为 $K=k/(2(p-1))$。

取 $k$ 使 $K>m\rho$ 且 $\lambda K>(1+\lambda)m\rho+1$。在 $h\le\xi D_*$ 上，用 $D_i\ge D_*$ 后按 $h$ 求和，得到
$$
       C b^m\,\xi^K(\xi d)^{-m\rho}\lesssim b^m .
$$
在 $h>\xi D_*$ 上，改用 $Bh/D_i\le\xi$，至多再乘 $C(1+\log(1/d))$，仍是 $O(b^m)$。最后全部平滑的乘积由逐点固定高矩及条件收缩至多付
$C\xi^{-m\rho}\prod_i b(R/D_i)^\rho$。得到 (3)。

## 一份已知的稀疏表

令 $B_0$ 为测量盒中厚度 $C vR$ 的一层，体积至多 $C n v$，全在距真实过去至少 $uR$ 的前方。可用真实过去及独立噪声确定任意非负权 $w_i\le1$，支在 $B_0$，满足 $\sum_i w_i\le V=n v^{2-\delta}$，固定倍数无妨。则 $M=n b v^{1-\eta}$，存在只依赖于 $a,\delta$ 的 $\chi>0$，使任意固定 $p<\infty$ 有
$$
          \left\|\sum_i w_i q_i\right\|_{p,\mu}
                                   \lesssim_p M v^\chi .              \tag{4}
$$
此处 $u=v^{1-a}$。真实过去可平移。即使 $\mathcal F^-_{jv}$ 在实际使用时仅为平凡域，也可照常给出位于指定平面以前的真自旋用于估计。

先取任意固定偶数 $m\ge p$，展开 $m$ 次矩。取 $\alpha=\rho+\zeta<3/2$。对元组 $\mathbf i=(i_1,\ldots,i_m)$，记 $L_{\mathbf i}=\prod_l(R/D_l)^\alpha$，$w_{\mathbf i}=\prod_l w_{i_l}$。由 (3) 在足够高的固定阶及 Hölder，每项的绝对期望至多为
$$
                C b^m L_{\mathbf i}
                          (\mathbb E w_{\mathbf i})^{1-\epsilon}.
$$
$\epsilon>0$ 可任意小。独立噪声不改变投影。求和再用 Hölder，所得 $m$ 次矩至多为
$$
   C b^m
      \left(\mathbb E\sum_{\mathbf i} L_{\mathbf i}w_{\mathbf i}
                                                   \right)^{1-\epsilon}
      \left(\sum_{\mathbf i} L_{\mathbf i}\right)^\epsilon .
                                                                    \tag{5}
$$

对给定非负权，令 $V'$ 为总权上界。则
$$
       \left(\sum_{\mathbf i} L_{\mathbf i}w_{\mathbf i}\right)^{1/m}
              \lesssim_m V' u^{-\alpha}
                          + \sqrt{V' n v^{3-2\alpha}} .             \tag{6}
$$
事实上每点的最近距离因子可上界为 $u^{-\alpha}$ 加与每个其它点相连的边权 $K(i,j)=(R/(1\vee|i-j|_\infty))^\alpha$ 之和。平方行和 $\sup_i\sum_{j\in B_0} K(i,j)^2\lesssim n v^{3-2\alpha}$，在 $vR$ 内按三维求和，外面按厚层求和，使用 $1<\alpha<3/2$。展开后每个标号或无出边，或指向另一个标号。逐个删无入边而有出边的标号，求和后每步付出后项，由 Cauchy 即得。无出边的终点每枚付出首项。剩下的有向圈长至少二，每个圈的求和是矩阵 $(\sqrt{w_i}K(i,j)\sqrt{w_j})$ 的相应次幂的迹，用该矩阵的 Hilbert–Schmidt 范数即可逐枚付出后项。这样也包含两枚标号格点重合的情形。

在 (5) 两因子分别用 $V'=V,\ C n v$。第二个 (6) 右端至多是第一个上界的 $C v^{-1+\delta}$ 倍。第一个除以 $M/b$ 后，两项分别为
$$
             v^{a-\delta+\eta-(1-a)(\eta+\zeta)},\qquad
                         v^{(1-\delta)/2-\zeta}.
$$
所以可取 $\chi=(a-\delta)/4$，先按此取 $\zeta,\epsilon,\eta$ 充分小即可。对实际开关报告可用相同规则与独立噪声在原图下构造权，因只读 $\mathcal F_{jv}^-$。由开关边缘密度的二阶界，(4) 也在 $\nu$ 下成立。

## 代回四阶交换

在[候选删去的四阶交换](../cascade/menu.md#四阶交换)中取单一候选，$x_{jk}=\mathbf1_{\{k\in S_{jv}\}}$，无需连续选择权及停时。它在相应时段开始前已知。具体地，对一对目标 $j,l$ 及任一对齐块内的共同确定子段，逐时累加
$$
       \omega_k^{7/8} x_{jk}x_{lk}
                   \operatorname{sgn}\mathcal T(T,q_k;A_j,A_l) q_k .
$$
段末的系数绝对值逐点至多为 $\mathbf1_{\{k\in S_{jv}\}}$，即使先逐时取系数绝对值再累加也成立。给定段末报告，候选集合已经给定。按[两个递增读数的凸比较](../discovery/table.md#可在另一块乘任意磁词)，拆正负部后，减去段末后验均值的各阶范数至多为 $C_p\|\sum_{k\in S_{jv}}q_k\|_{p,\nu}$。由 (4) 这是 $O_p(Mv^\chi)$。对所有更短确定子段仍有同一结论。

这给出了[原候选证明 (8)](../cascade/menu.md#预定稀疏集合上的高矩)的替代。从此处起只用该估计、权逐点至多为一及可预测性，不再用候选表是否事前确定。按[幂增益代回四阶量](../cascade/count.md#代回四阶量)取 $\xi=\chi$，在段长矩界之间插值到 $r^{2/3}$，故原页末式给 (1)，可取 $c=\chi/16-30\eta>0$。

这一改进的限制也见于 (6)。若仅在距测量点 $uR\asymp vR$ 时才看完挑选报告，则 $V u^{-\alpha}$ 这一项除以 $M/b$ 后不再有正幂。这里估计的是未中心化的稀疏量，尚未利用这项中可能有很大一部分已经由早期报告所确定。
