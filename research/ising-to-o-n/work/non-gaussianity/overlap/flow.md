# 按后验协方差选分隔面并恢复穿带流

**研究推导，待复核。** 在[自适应穿带判据](pass.md)中，改为每一小段时间重新选择速率。所用后验量只是一枚磁窗和各点的协方差。低费用路径可加强为同一时刻的一份穿带流。该流在每个点的负荷由后验协方差的平方控制，只允许全带合计 $O(t^{-1})$ 的例外。

## 窗和试验

取[逐点关闭](pass.md#逐点关闭)的三维零场最近邻、固定有限 $N\ge3$、偶周期磁化率端点的周期极限、W、$3/2<\rho<2$ 宽二荷纪录和多质量假设。仍取同处的 $S,t$，但本页只需 $t\log R\to0$、$td\to\infty$ 及 $d/R\to0$。取距带有固定正定标距离、支在负侧的实磁窗 $U$ 和镜像 $U'$，两窗有统一四阶矩，绝对值窗所用留盒及出盒上界同[低剂量的穿越路](pass.md#必须有低剂量的穿越路)，且
$$
                       \liminf_R \mathbb E U U'>0.
$$
可以用带号或非负窗。取下文的对称平均作目标时，可用[消掉法向导数](outside.md#消掉法向导数)的两份窗，使初始相关很小。以下先对单侧 $U$ 叙述。

令 $g_i(s)=\operatorname{Cov}_s(U,\mathbf X_i)$，$c_i(s)=|g_i(s)|^2$，均为给出历史至 $s$ 后的条件量。记 $\mathcal P$ 为带内从下表面到上表面的全部简单最近邻路径。对充分小的固定 $\delta>0$，在报告时段 $[0,t]$ 每次更新时，取 $\lambda$ 使
$$
           \mathcal D(c)=
             \max_{\substack{0\le\lambda_i\le1\\
                         \sum_i\lambda_i c_i\le\delta/t}}
                        \ \min_{\pi\in\mathcal P}\sum_{i\in\pi}\lambda_i .
                                                                    \tag{1}
$$
在足够细的确定性时间分割上更新即可。每次使用当时的 $c$，在这一小段内保持 $\lambda$ 不变，同时报告每点全部分量，允许 $\lambda_i$ 任意分数值。记 $s_-$ 为 $s$ 所在小段的左端。存在固定 $K$，使在此试验中以不趋零的概率，至少一半的时间有
$$
 \boxed{\quad
  \exists\text{ 路径概率 }\nu_s,\ e_i\ge0:\qquad
       \nu_s\{\pi:i\in\pi\}\le K c_i(s_-)+e_i,\qquad
                         \sum_{i\in S}e_i\le K/t .
             \quad}                                                \tag{2}
$$
这里及下文的概率下界均为严格正的下极限。路径概率允许按当时资料选择。特别，对同一时刻的**所有**割 $D$ 同时有
$$
                  K\sum_{i\in D} c_i(s_-)+\sum_{i\in D}e_i\ge1.
$$
故任意一族互不相交的割中至多 $2K/t$ 个允许 $\sum_{i\in D} c_i(s_-)<1/(2K)$。割只要求与每条穿带路相交，可以是看完报告以后选择的非平面割。若取一切高度的整层，则因 $td\to\infty$，绝大多数高度都必须有表面协方差平方和的固定正底。

## 总预测的代价

固定 $R$ 时 $U$ 可取有界的有限窗，上述最优解由线性规划给出，可按预定的基编号次序选择可测解。由[创新表示](filter.md#三阶漂移中的抵消)，
$$
             \mathbb E|\mathbb E_t U|^2
                        =\mathbb E\int_0^t \sum_i\lambda_i(s)c_i(s)\,ds .
$$
在原图零场这里 $\mathbb E U=0$。给定 $R$ 后，各后验一、二阶矩的鞅噪声系数由有界窗口及有界速率给出有限上界，故 $c_i(s)$ 在一个网格段内偏离左端的期望至多 $C_R\sqrt{s-s_-}$，常数与更新次数及规则无关。取足够细的确定性分割，使上式右侧用 $c_i(s_-)$ 替换所付误差至多 $\delta$，即得
$$
                       \mathbb E|\mathbb E_t U|^2\le 2\delta .
$$
因此由 Cauchy 有 $\liminf_R\mathbb E\operatorname{Cov}_t(U,U')>0$。同样可选 $(U+U')/2$ 作协方差表的目标，此时使用 $\mathbb E[(\mathbb E_t U)(\mathbb E_t U')]\le\mathbb E|\mathbb E_t[(U+U')/2]|^2$。对[带外窗](outside.md)按[逐点关闭](pass.md#逐点关闭)的参数取值，有 $t\sum_i c_i(0)\to0$。

在[真实报告的路径上界 (1)](pass.md#自适应报告的分隔作用)取相同留盒事件。对足够大固定的 $M$ 及 $L$，得到
$$
       \liminf_R\Pr\left\{\min_{\pi\in\mathcal P}
                 \sum_{i\in\pi}\int_0^t\lambda_i(s)ds\le L\right\}>0 .
$$
此处同用实场的鞅上界，$t\log R\to0$ 即够。每个时刻的最小值后积分不超过上式最小值。因此在该事件上至少一半时间满足 $\mathcal D(c(s_-))\le2L/t$。

## 线性规划的对偶

把 (1) 中的最小值写成对路径概率的下确界，有限维极小极大定理给出
$$
      \mathcal D(c)=\min_{\nu}
         \max_{0\le\lambda\le1,\ c^\top\lambda\le\delta/t}
                            \sum_i p_i\lambda_i
         =\min_{\nu,b\ge0}
              \left\{\frac{\delta b}t+\sum_i(p_i-bc_i)_+\right\},
        \qquad p_i=\nu\{\pi:i\in\pi\}.
$$
第二步是对唯一预算约束作线性规划对偶，$b$ 可取不超过 $t|S|/\delta$，最小值达到。取 $e_i=(p_i-bc_i)_+$，在上述至少一半时刻有 $b\le 2L/\delta,\ \sum_i e_i\le2L/t$。这就证明 (2)。

还可在同一份路径概率上加几何限制。若仅对 $\mathcal P$ 的子族做 (1)，而真实留盒路除去总质量足够小的例外后都含该子族中的路径，则同一结论成立。确实这只需在路径屏蔽中缩小所用的留盒事件。

例如当二荷上指数 $1<p<2$ 时，对固定 $\epsilon>0$，可同时要求所有边长为 $l$ 的坐标面片或立方盒分别满足
$$
             |\pi\cap D|\le R^\epsilon l^{p-1},\qquad
             |\pi\cap D|\le R^\epsilon l^p.
$$
确实先用[面片及体积的时间界](../replica/recordtime.md#任意一层的局部时间)，取损失 $\epsilon/2$。给定步列后每个访问点的时间有统一正下界概率，由[最后一次参数](../../continuity/noisy-path.md#每个走过的点)逐点取条件平均即可。因此给定步列后，固定位置集上有 $h$ 个不同访问点而其时间少于 $c h$ 的概率至多 $e^{-c'h}$。对多项式个位置集及两端的多项式混合求和，除去总质量趋零的步列后，即得上述几何界。擦去折返时仍然成立。

若继续取 $td=R^\alpha$，在 (2) 的同一时刻，可以选这样一条路，使其上至多 $C/t$ 个点不满足
$$
                |\operatorname{Cov}_{s_-}(U,\mathbf X_i)|
                                     \ge R^{-1-\alpha/2}.
$$
事实上，对不满足的点把 (2) 求和，右边至多 $K|S|R^{-2-\alpha}+K/t\lesssim1/t$。故[连续一段的跨度](pass.md#逐点关闭)在这里对**同一时刻**的二阶响应成立。上述结论并未给出这类响应表出现的概率上界。
