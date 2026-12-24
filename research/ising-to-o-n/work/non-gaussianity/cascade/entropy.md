# 在每张面上重新挑选指数多个候选

**研究推导，待复核。** 用[整档候选](menu.md)的先验和精度。现在每张面单独限制候选集大小，且容许在每个报告时刻重新选择。用普通二点的算子范数压低分散集合的费用。以下同样不需要 W。

## 结论

固定 $0<\beta<1$，$0<\epsilon<\delta\le2$。取充分小的 $\eta>0$，可要求
$\eta<10^{-6}\beta\epsilon$。只看法向档 $v\le R^{-\beta}$。对每个目标 $j$ 和其后的每张活动面 $J_s$，有一份在报告前确定的非空有限集合族 $\mathcal D$。同一面内不更换集合族，允许不同目标、尺度、面使用各自的表。假定
$$
       D\subseteq J_s,\qquad |D|\le C R^2 v^\delta,
                 \qquad\log(2|\mathcal D|)\le C v^{-\delta+\epsilon}.
                                                                    \tag{1}
$$
在该面的每一时刻，令 $D_{js}$ 为表中使下面能量密度最大的一个集合，同分按固定顺序选。则有 $c>0$ 使
$$
   \boxed{\quad
    \frac1Y\mathbb E_\nu \sum_j\int_{D(j,v)}
         \sum_{k\in D_{js}}\lambda_k
              \sum_{T=P,Q}|K_{Tq_jk}|^2 ds
                          \lesssim \tau v^c .
          \quad}                                                    \tag{2}
$$
$D(j,v)$ 沿用[开关试验](switch.md#一份时钟)的法向时段记号。因为取逐时最大值，已经上控看完所有资料才选的任意可测规则。特别地，每面按边长 $vR$ 作方格，给每个目标可任意删掉 $v^{-1+\epsilon'}$ 个方格，$0<\epsilon'<1$ 固定。其并的面积比例是 $O(v^{1+\epsilon'})$，可能的选择数对数是 $O(v^{-1+\epsilon'}\log(2/v))$，故可用 (1)。不对 $R^{-\beta}<v$ 的全部档作这种断言。

## 两种矩阵范数

写 $H_D=\sum_{i\in D}q_i$，$G_D=(\mathbb E_\mu z_i\bar z_j)_{i,j\in D}$ 为零场普通二点，$z$ 为任意两个实色组成的复色。对任意确定有限集 $D$ 和 $p\ge2$，
$$
     \|H_D\|_{p,\nu}\le C_N
            \big(\sqrt p\,\|G_D\|_{\rm HS}+p\|G_D\|_{\rm op}\big).     \tag{3}
$$
确实先在零场取同一平面的平方差，在 $2m$ 次矩中每点贡献两枚同号腿。用[普通二点积和式 (1)](../discovery/charge.md#带重数的两端)，每项都由协方差为 $\mathrm e G_D$ 的圆对称复高斯同一项的期望上控，不平衡的词为零。设 $G_D$ 的特征值为 $\lambda_i$，去掉因子 $\mathrm e$ 后，高斯读数为 $\sum_i\lambda_i(X_i^2-Y_i^2)/2$，其中各变量独立标准正态。母函数是 $\prod_i(1-t^2\lambda_i^2)^{-1/2}$，$|t|\|G_D\|_{\rm op}\le1/2$ 时对数至多 $C t^2\|G_D\|_{\rm HS}^2$。指数尾优化再积分即得两项式。一般 $q$ 是固定有限个平方差的线性组合，向开关先验换律再加倍矩阶即可。

记 $g=g_R$，$f=v^\delta$，$L_0=v^{-\epsilon/4}$。一张面的格距尺度用 $R$ 归一。由[普通增长 (4)](../discovery/tilt/leg.md#普通点的高阶预测和差分)，在这张面上
$$
             \|G_D\|_{\rm HS}\lesssim g R^2 f^{1/2}R^\eta .
                                                                    \tag{4}
$$
这是因每一行的平方和至多 $C g^2 R^{2+2\eta}$。对每个 $D$，在所有边长 $rR$ 的二进格胞 $B$ 中，标出满足
$$
                         |D\cap B|> R^2 f L_0 r                     \tag{5}
$$
的格胞。$1/R\le r\lesssim1$。从 $D$ 去掉所有标出格胞，称余集为 $D_0$。任意半径 $rR$ 方块中至多有 $C R^2 f L_0 r$ 枚余点。于是
$$
       \|G_{D_0}\|_{\rm op}\le\max_i\sum_{j\in D_0}G_{ij}
                    \lesssim_\eta gR^2 f L_0 R^\eta .               \tag{6}
$$
按尺度求和的因子是 $\sum_r r^{-\eta}\lesssim_\eta R^\eta$，同点也包含于最小档。

## 余集和稠密格胞

固定一个目标和一张面，以 $\mathcal F$ 表任意共同的报告时刻的资料。对于一份读数 $H$，记 $N_{\mathcal F,p}(H)$ 为减去给定该资料的均值后的条件 $p$ 阶范数。对余集用 (3)–(6)，取矩阶 $p+\log(2|\mathcal D|)$ 并控制最大值，得到
$$
    \left\|\max_{D\in\mathcal D}N_{\mathcal F,p}(H_{D_0})\right\|_p
       \lesssim_p g R^2 R^\eta
                 (v^{\epsilon/2}+v^{3\epsilon/4}).
                                                                    \tag{7}
$$
确实左侧至多 $2\|\max_D |H_{D_0}|\|_p$，条件 Jensen 已够。

每个 $D$ 在第 $r$ 级标出的格胞数至多 $C/(L_0 r)$。由[薄层矩 (3)](../discovery/tilt/thin.md#薄层和变测度)，一张面上任一这种格胞的 $\|H_B\|_p$ 至多 $C_p b R^2 R^\eta r$。若格胞越过盒边界，只取交集。对该面全部 $O(r^{-2})$ 个格胞，用 $p'$ 阶代替 $p$ 可将最大值费用限于 $C_{p'} R^{2/p'}$。因此
$$
   \left\|\sum_r \frac{C}{L_0 r}
                    \max_B N_{\mathcal F,p}(H_B)\right\|_p
           \lesssim_{p'} b R^2 R^{\eta+2/p'} v^{\epsilon/4}
                                                      \log(2R).     \tag{8}
$$
$p'$ 取充分大，可令 $2/p'<\beta\epsilon/100$。$g/b\lesssim R^\eta$，又 $v\le R^{-\beta}$，所以 (7)、(8) 的和至多 $C_p b R^2 v^{\epsilon/8}$。

对每份 $D$，去掉的点逐个分给一枚包含它的标出格胞，给定报告后可以任意选择。用[递增函数凸比较](../discovery/table.md#可在另一块乘任意磁词)及三角不等式，该部分的任意模至多一的有号系数的条件中心化范数都不超过 (8) 中外层范数内读数的两倍。余集同样用 (7)。故这一张面上任一选集的费用，包括给出报告以后加上的任意有号系数，均有同一个报告可测的上界，其 $p$ 阶范数为 $O_p(b R^2 v^{\epsilon/8})$。

## 送回开关

在双重 Cauchy 中用目标 $j$ 的权 $\mathbf1_{\{k\in D_{js}\}}$，如[整档候选的末节](menu.md#四阶交换)。它是可预测的，因后验矩用连续版本。由此对每个 $j,l$ 需积累一份模至多一的有号权，在每个时刻只支于 $D_{js}$。对于任一确定子段 $B$，在段末给定历史以后，条件范数在每张面上可用刚才的共同上界，乘以该面实际启用的时间。确实可对时间先用积分三角不等式，因而不要求在整张面上只选一个候选。得到
$$
           \|W_B^\circ\|_p\lesssim_p |B| b R^2 v^{\epsilon/8}
                    \le C_p M r_B v^{\epsilon/8},
             \qquad r_B=|B|/(vR),\quad M=n b v^{1-\eta}.
$$
绝对系数也满足同一估计。取[分档计算](count.md#代回四阶量)中的 $\xi=\epsilon/8$，其余项照用，便得 (2)，可取 $c=\epsilon/128-30\eta$。若 $\xi$ 达到该页的参数上界，可再换成稍小的值。
