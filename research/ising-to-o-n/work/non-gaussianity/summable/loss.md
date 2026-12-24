# 磁红外振幅不消失时，每次二荷折半的代价

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先送热力学极限。记
$$
        g_R=\langle z_0\bar z_{R e_1}\rangle,\qquad
        b_R=\langle z_0^2\bar z_{R e_1}^2\rangle^{1/2},\qquad
                           z_i=s_i^1+\mathrm i s_i^2.
$$
本页假设 $\limsup Rg_R>0$。不需要另加 W。

## 结论

若普通二点在红外单位下不消失，二荷轴值满足
$$
     \boxed{\qquad
          Rb_R\longrightarrow0,\qquad
          -\log(Rb_R)=o\big((\log\log R)^2\big).
           \qquad}                                                  \tag{1}
$$
第一句为[无条件结论](charge.md)。第二句加强了[相邻差平方可和](../plateau/drift.md#结论)给出的速度限制。更具体地，记
$$
            u_j=\frac{b_{2^j}}{\sqrt2\, g_{2^j}}.
$$
任意一列互不交的半开整数段 $[a_i,b_i)$，只要 $u_{b_i}\le u_{a_i}/2$，都有
$$
             \sum_i\frac1{\log^2(2+b_i-a_i)}<\infty .                \tag{2}
$$
这里 $b_i$ 在区间下标中是整数端点。因 (1) 仍允许 $R b_R$ 是 $\log R$ 的任意固定负幂，尚未排除本页假设。

## 在一段上读出二荷比

由[全部充分大半径的比较](../plateau/drift.md#全部充分大的半径可用)，有 $Rg_R\to A>0$，W，全部大二进尺度都是任意 $1<\rho<3$ 下的二荷纪录，分离核为牛顿核且[二荷余核消失](../plateau/selector.md)。特别 $u_{j+1}/u_j\to1$。若 $a\to\infty,\ b-a\to\infty$，取 $r=2^a,\ s=2^b$。在 $Q_{r/1000}$ 里以固定非零非负光滑形状取格点概率 $p_r$。取[整段估计](interval.md)中的 $w_j,q_p,\chi$。沿任何使 $u_b/u_a\to t\le1/2$ 的子列，
$$
 \begin{aligned}
    V(p_r,w_a),\ V(p_r,w_b)&\longrightarrow 2\pi A ,\\
    \tfrac12\langle z_{p_r}^2\bar z_{w_a}^2\rangle
                       &\longrightarrow (2\pi A)^2 ,\\
    \tfrac12\langle z_{p_r}^2\bar z_{w_b}^2\rangle
                       &\longrightarrow t(2\pi A)^2 .
 \end{aligned}                                                       \tag{3}
$$
第一行用普通分离核和 $|\cdot|^{-1}*(-\Delta\chi)=4\pi\chi$。在内球中位势恒为 $2\pi$。第二行四枚窗都是内尺度的普通窗，两个不同规范的因子相消，故由 W 成立。第三行用[磁振幅相同时的双弱质量 (1)](../arrival/ratio.md#结论)，两端的光滑一访比均与相应的 $u_j$ 渐近。外腿为带号格点 Laplace 时，在固定环带内把 $-\Delta\chi$ 写成两个非负光滑窗之差，再以同窗的和作极化。格点权与连续形状的误差为 $O(s^{-4})$，用[逐对抽取](../reconnect/exchange.md#结论)以绝对权上控，误差根的总响应是 $O(s^{-2})$，其余根响应有界。故 (3) 对这里的准确格点窗也成立。

因此 $q_{p_r}(w_a)\to2\pi A$，而 $q_{p_r}(w_b)\to\sqrt{2-t}\,2\pi A$。由反三角不等式，
$$
         \liminf q_{p_r}(w_b-w_a)\ge(\sqrt{3/2}-1)\,2\pi A .
$$
该下界适用于任何 $u_b\le u_a/2$ 的区间列且 $a\to\infty$，因为相邻比趋一保证了 $b-a\to\infty$，可再取比值的聚点。

## 对所有折半相加

将[区间界 (1)](interval.md#结论)用于以上窗口，取 $M=2$。随 $b-a\to\infty$，右侧多出来的负幂乘对数平方趋零，故对所有充分晚的折半区间有
$$
                 \sum_{j=a}^{b-1}\mu_j
                       \gtrsim \frac1{\log^2(2+b-a)} .
$$
不交时总费用不超过 $\sum_j\mu_j$，得到 (2)。

从充分晚的 $j_0$ 出发递推，$j_{k+1}$ 是 $j_k$ 以后首个 $u$ 不超过 $u_{j_k}/2$ 的时刻，因 $u_j\to0$ 总存在。相邻比趋一，故 $u_{j_{k+1}}/u_{j_k}\ge1/3$。设 $K(J)$ 是在 $J$ 以前完成的区间数，包含右端点等于 $J$ 的情形。固定 $k_0$ 后，
$$
       \frac{(K(J)-k_0)_+}{\log^2(2+J)}
              \le\sum_{k\ge k_0}\frac1{\log^2(2+j_{k+1}-j_k)} .
$$
先送 $J$ 再送 $k_0$，得 $K(J)=o(\log^2 J)$。按首达定义，在每个未完成的区间内 $u$ 仍大于左端的一半，故 $-\log u_J=o(\log^2 J)$。由 $2^J g_{2^J}\to A$ 和 $b_R$ 沿轴不增填入非二进半径，得到 (1)。

还有稍强的可和形式，
$$
               \sum_{j\ge3}
                 \frac{\log_+(1/u_j)}{j\log^3 j}<\infty .
$$
确实分子至多 $C(1+K(j))$。每一完成区间向后贡献至多 $C/\log^2(2+j_{k+1})$，由 (2) 可和。
