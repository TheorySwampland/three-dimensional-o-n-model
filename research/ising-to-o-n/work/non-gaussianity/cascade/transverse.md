# 任意报告选权下的横向二荷及混合响应

**研究推导，待复核。** 取[逐面磁窗](window.md)的零场和振幅报告，$N=3,4$，亦可取该文的 XY。写 $X_i,Y_i$ 为两块中各一个不带 $\sqrt2$ 的实色，$T_i=X_iY_i$。本页得到按二荷单位 $b=b_R$ 的估计，无须 $b/g_R$ 的下界。不需要 W。

## 任意正交方向上的权

令 $\mathcal K$ 为有限维实 Hilbert 空间。报告只读振幅，也允许独立种子。任意用终时报告决定的向量 $a_i\in\mathcal K$ 只要 $|a_i|\le w_i$，$w_i\ge0$ 是确定的，就有
$$
   \boxed{\qquad
      \left\|\left|\sum_i a_i T_i\right|_{\mathcal K}\right\|_{2r}
                     \le \left\|\sum_i w_i T_i\right\|_{2r},
                                      \qquad r=1,2,\ldots .\qquad}    \tag{1}
$$
事实上给定全部振幅和报告后，两块各自的实轴偶词均值非负，且两块角度独立。展开向量模平方的 $r$ 次幂，每个内积 $\langle a_i,a_j\rangle$ 以 $w_i w_j$ 上界即可。$T_i$ 是无迹二次型，因此右边可用[张量矩界](../../large-charge/tensorhardy.md#结论)。这点也说明为何这里只需要普通磁颜色分属两块。对一般振幅二次型，给定振幅后的偶词没有这一符号。

例如在法向厚 $tR$，切向直径 $O(zR)$ 的盒 $K$ 中，$R^{-1}\le t\le z\le1$，令 $\rho=1+\eta$ 为二荷纪录指数。取 $w_i=\mathbf1_{i\in K}$，则 (1) 至多
$$
                          C_r n b\,t^{1-\eta}z=: C_r M
$$
由[薄层矩界 (3)](../discovery/tilt/thin.md#薄层和变测度)。这里取 $0<\eta\le1/40$。还可在左侧乘固定个过去的普通磁窗，代价只在常数中，由 Hölder 即可。

## 逐点停时与前方的振幅

以下 $K$ 的末面记为 $k$，$J$ 为其前方任意有限点集，法向距离至少为 $uR$，$1/R\le u\le1$。$W=X_fY_f$ 为过去两枚同非负窗磁腿的乘积，支撑不越过第 $k$ 面，使用固定有界的磁窗规范。令 $\sigma_i$ 为 $K$ 中每个点任取的报告停时，均不超过第 $k$ 面结束。在各自时刻定义
$$
                    A_{ij}=\operatorname{Cov}_{\sigma_i}(W T_i,q_j).
$$
则
$$
      \boxed{\qquad
        \mathbb E\sum_{i\in K}
               \left(\sum_{j\in J}|A_{ij}|^2\right)^{1/2}
                   \le C M\,|J|^{1/2} b u^{-\rho}.
               \qquad}                                                \tag{2}
$$
特别取 $J$ 为单点时，每个时间档中对整片活跃点的绝对和有两份二荷系数。若 $W$ 改成确定个数的非负窗磁词，每块仅用一个实轴且包括 $T_i$ 后各块腿数均为偶数，证明照用。

记 $\mathcal P_k$ 是该面及以前的真实自旋。令 $V_j=\mathbb E[q_j\mid\mathcal P_k]$，由[二荷预测 (3)](../../large-charge/tensorhardy.md#结论)有 $\|V_j\|_r\lesssim_r b u^{-\rho}$。$W,T_i$ 及报告规则只读这一侧，故条件乘积的两项中 $q_j$ 都可以换成 $V_j$。

取 $\mathcal K=\ell^2(J)$，在 $\sigma_i$ 选任意单位球中的 $a_i$。对于未减均值的一项，配对和等于
$$
         \mathbb E\left[ W\left\langle\sum_i a_i T_i,V\right\rangle\right] .
$$
用 (1) 及 $\||V|\|_2\le C |J|^{1/2}b u^{-\rho}$ 得界。对于两均值相乘的一项，其绝对值至多
$$
        \mathbb E\left[\left(\sum_{i\in K}\widehat{WT_i}_{\sigma_i}\right)
                              \sup_{s\le e_k}|\widehat V_s|\right] .
$$
第二因子用向量 Doob。第一因子非负，其二阶范数至多 $C M$。确实令 $L_i$ 为 $WT_i$ 在全部振幅下的条件角均值，则 $L_i\ge0$，且 $\widehat{WT_i}_{\sigma_i}=\widehat L_{i,\sigma_i}$。对任意非负二阶测试 $Z$，
$$
       \sum_i\mathbb E[Z\widehat L_{i,\sigma_i}]
                       \le\mathbb E[(\sup_s\widehat Z_s)\sum_i L_i].
$$
用 Doob、Jensen 和 (1) 即得所需对偶界。最后在每个时刻取 $a_i$ 为该行归一化，得到 (2)。

## 应用范围

(1) 还给出与[普通腿转移 (4)](transfer.md#联合二阶误差可以逐点送入普通腿)相同的误差处理。对任一联合误差 $L$，各点任意报告停时 $\sigma_i$，
$$
      \sum_{i\in K}\mathbb E\left|
                    \operatorname{Cov}_{\sigma_i}(L,T_i W)\right|
                                        \le C M \|L\|_2 .
$$
证明只需把 (2) 中的向量 $V$ 换成 $L$，不涉及前方预测。故在[逐面分割](partition.md)下，与任何报告选出的横向和配对，都可以把过去选集的中心振幅读数直接换成普通磁平方，保留到误差 $o(n b)$。这里没有得到横向和自身的体积比例极限。在 (2) 中若 $u=t$、$|J|\asymp n t$，按 $|J|^{1/2}$ 与距离负幂合计仍有 $t^{-1/2-\eta}$ 的损失，不能直接逐档求和。
