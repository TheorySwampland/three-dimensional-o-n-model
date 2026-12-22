# 由短历史选出的点集必须有指数多个候选

**研究推导，待复核。** 取[平衡场的分割](split.md)。记
$$
    B_*=\delta+\mathbb E(J-H)^2+D/T,\qquad
                d_\sigma(E,E')^2=\operatorname{Var}_\sigma(H_E-H_{E'}).
$$
$d_\sigma$ 是给定历史后的半距离。所有常数只须在先取固定大纵场 $t$ 再取充分大体积和尺度时统一。结论适用于先令尺度趋大、再送 $t\to\infty$、$T,\delta\downarrow0$ 的对角列，只要 $B_*\to0$ 并保留文中列明的矩界。

## 排除预先给出的集合族

存在固定 $\eta,c,C>0$，使对任意报告前给定的有限集合族 $\mathcal D$，
$$
 \boxed{\quad
       \Pr\Big\{\min_{E\in\mathcal D}d_\sigma(E,S)\le\eta\Big\}
                \le C B_* + C|\mathcal D|e^{-c/T} .
       \quad}                                                        \tag{1}
$$
允许集合族由与原实验独立的随机种子给出。还可将左侧的半距离换成 $\big(\sum_{i\in E\triangle S}w_i v_i(\sigma)\big)^{1/2}$，因为[线性方差上界](budget.md#一次分配)控制前者。于是任一固定分区若只有 $o(1/T)$ 个格胞，其任意子集的并即使看完报告才挑选，也不能逼近 $S$。在 $B_*\to0$ 时，对 $S$ 的离散熵有 $\liminf T\,\operatorname{Ent}(S)>0$，只须将点概率超过 $e^{-c/(2T)}$ 的可能值列入 $\mathcal D$ 即得。

**证明。** 对固定 $E$ 记 $L_E=F-H_E$。对各个 $E$ 同时有
$$
          \mathbb E U L_E=\mathbb E U F\ge c_0>0,\qquad
          \|L_E\|_2+\|U\|_4\le C_0 .
$$
第一式是[原格点正交 (1)](split.md#平衡场与三个方向)和 $\mathbb E U F\to\sqrt{pp'}$。第二式用 $w\ge0$、振幅的 FKG、$\|H_E\|_2\le\|H\|_2$ 及磁窗矩界。故可选与 $E$ 无关的固定小 $z>0$，使
$$
            |\mathbb E e^{\mathrm i z L_E}|\le 1-\gamma
$$
对某固定 $\gamma>0$ 成立。确实 $|e^{\mathrm i x}-1-\mathrm i x|\le C|x|^{3/2}$ 及 Hölder 给
$|\mathbb E Ue^{\mathrm i z L_E}|\ge c_0 z-C z^{3/2}$，再用中心化的 $U$ 作 Cauchy 即可。此处只要 $L_E$ 的二阶界，不需要对所有集合取高矩。

若 $d_\sigma(E,S)\le\eta$ 且 $\operatorname{Var}_\sigma L_S\le\eta^2$，则 $\operatorname{Var}_\sigma L_E\le4\eta^2$。条件特征函数乘上去均值的相位，取实部得到
$$
              |\mathbb E_\sigma e^{\mathrm i z L_E}|
                         \ge 1-2 z^2\eta^2\ge1-\gamma/2 ,
$$
末步先取 $\eta$ 充分小。因此一个**预定** $E$ 要满足这两件事，概率最多 $C e^{-c/T}$，只须对实、虚部分别用[有界试验 (5)](budget.md#全部函数的小时间上界)。余下的例外概率由[分割 (4)](split.md#逐点选边)和 Markov 支付，得 (1)。

## 在同一份真信号上再试一次

给定全部原图资料，独立重复这份报告及选时，令 $S'$ 为第二次选得的集合。若 $T\downarrow0$ 且 $B_*\to0$，则
$$
                  \Pr\{S=S'\}\le
                      1-e^{-T}+ \max_E\Pr\{S=E\}
                                  \longrightarrow0 .                \tag{2}
$$
事实上对报告端的任意有界函数 $g$，其给定原图后的均值方差至多 $(1-e^{-T})\operatorname{Var} g$，由[最大相关上界 (3)](budget.md#全部函数的小时间上界)的对偶得到。分别取 $g=\mathbf1_{\{S=E\}}$，条件独立后对 $E$ 求和即可，最大点概率用 (1)。这项估计只给两个集合不完全相同，没有把两个后验上的半距离认作相同。

## 同一历史上的后续时间

若继续使用同一实验，先在 $[0,T]$ 取上述 $S$，以后一直读到固定 $s\ge T$，则
$$
  \mathbb E\left[\operatorname{Var}_s(F-H_S)
                     +\operatorname{Var}_s(G_1-H_{S^c})\right]
                                                        \le C B_* . \tag{3}
$$
因为两份差读数在选定集合后都是同一个原图上的固定读数，再条件化使平均剩余方差不增。这还给出同一历史上两次选集的相容性。例如将第二个均匀时刻取于 $[T,2T]$，所得 $S''$ 仍满足 $\mathbb E\operatorname{Var}_{2T}(F-H_{S''})\le C B_*$，直接用[积分费用 (2)](split.md#最接近方差上界的两个函数)和同一逐点选边。于是
$\mathbb E d_{2T}(S,S'')^2\le C B_*$。
这和 (2) 作用在不同的实验上，未推出矛盾。
