# 仅用无接触控制开迹的二阶尾

**研究推导，待复核。** 接[带号探针](../endpoint/signed.md)与[互补的两个正端](exclusion.md)。三维自由 XY 在 $\beta_\chi$，取一份二点为 $G(x,y)=|x-y|^{-q}$、无接触、非高斯且伸缩协变的磁场子列，$0<q<3$。以下只处理开迹部分。无需原格二点的局部平方上界，也不要求有某个一致可积的更高二点幂。闭圈尚有另一个条件。

## 正剂量的开迹二阶矩

采用[正剂量估计](../endpoint/positive.md)、[高荷转移](../endpoint/transfer.md)与[带号比较](../endpoint/closing.md)的单位及迭代极限。两端作用时间为 $T,-T$，正剂量把两者换成 $T,T$。用 $\mu_+$ 表示正剂量的测度，已包含 $e^{-4sT}$、各小环真空分母和远端单位 $R^{2dq}$。$M_i$ 为格点上正剂量的条件开迹均值，带磁单位的平方。取固定中板紧支非负光滑窗 $f$，原格距 $h$，写
$$
         m_i=2h^3 f(hi) M_i\ge0,\qquad M_f=\sum_i m_i .
$$
在固定 $R,T$ 后令 $*$ 表示格距、窗和全部环极限。则
$$
   \boxed{\quad \lim_{K\to\infty}\sup_{T,R}
       \limsup_*\int M_f^2\mathbf1_{M_f>K}\,d\mu_+=0 .\quad}         \tag{1}
$$
$T\ge1,R\ge10$，窗始终离端点、全部剂量区及远端有正距。若同处再预放一对普通外腿，其位置与本窗有正距且彼此有固定正距，结论也成立，常数可依赖该间距。

具体地，对 $0<\eta<1$ 记
$$
 D_\eta=\sum_{|hi-hj|\le\eta}m_i m_j,\qquad
 B_\eta=\sum_{\min(|hi-hj|,|hi-hk|,|hj-hk|)>\eta} m_i m_j m_k .
$$
有
$$
        \limsup_*\int D_\eta\,d\mu_+\le C_f\eta^{3-q},
        \qquad
        \limsup_*\int B_\eta\,d\mu_+\le C_{f,\eta}.                 \tag{2}
$$
第一式用[开迹真空扣除](../pole/arc.md)及[条件二阶矩](../endpoint/signed.md#正剂量的标记)。二标正图的磁矩上界经[双重直配的消去](../endpoint/positive.md#两枚探针间扣除双重直配)至多为 $C_{R,T}(1+G_h(i,j))$，$G_h$ 为已定标二点。此处固定每个参数的格距极限只需带体积权的 $G_h$ 对近对角一致可积。确实其非负二点测度在格距列上收敛，极限对角质量为零。先切去 $|hi-hj|<\epsilon$，其上极限贡献至多 $C_{R,T}\epsilon^{3-q}$。在剩余互异点上取极限，按[转移后的正端系数](../endpoint/closing.md#互补的两个正端)将常数换成与 $R,T$ 无关的 $C$，最后送 $\epsilon\downarrow0$。第二式直接用条件三阶矩及位置互离时的同一转移，根本不在三点靠近处使用三次估计。

上述固定参数粗界允许先按格距收敛列使用壳内二点行和。不同壳及板内到壳的费用只看固定间距的二点极限，故正剂量的链估计不需要将 $G_h$ 从零距离一直压在某个幂下。每一次取上极限时可在外层极限需要的充分细几何中取粗常数，$C_{R,T}$ 的切除误差在送 $R,T$ 以前已消失。

逐样本有 $M_f^3\le B_\eta+3M_fD_\eta$，故
$$
  \limsup_*\int M_f^2\mathbf1_{M_f>K}\,d\mu_+
                           \le C_{f,\eta}/K+3C_f\eta^{3-q}.
$$
先送 $K\to\infty$ 再送 $\eta\downarrow0$，得到 (1)。

## 剩余的单个闭圈

取另一个与 $f$ 正距分离的窗 $g$。若用 $\mu_\pm$ 表示混合符号的同单位测度，则其密度相对 $\mu_+$ 至多为一。由[符号消去](../endpoint/signed.md#负剂量只在总质量中保留)和 (1)，在混合总质量趋零时，$M_fM_g$ 项必趋零。写 $A_\ell=D_f(\ell)$，$B_\ell=D_g(\ell)$，包括体积权和重叠定标。用[未标记闭圈](../endpoint/signed.md#正剂量的标记)的扩张测度 $\widetilde\mu_+$，置
$$
            X=\sum_{\ell:n_\ell=0} A_\ell B_\ell.
$$
条件期望支配原来的 $C_{fg}$。由[两圈定向](../pole/loop.md#从同圈到两次开迹估计)，
$$
    \limsup_*\int\left(X^2-
             \sum_{\ell:n_\ell=0} A_\ell^2 B_\ell^2\right)
                                      d\widetilde\mu_+\le C_{f,g}.
$$
确实在一层中两枚 $f$ 标签同号、两枚 $g$ 标签反号，各窗内部没有直接边，因此在积分中没有二点奇性。若各项 $A_\ell B_\ell\le X/2$，括号至少为 $X^2/2$。否则 $X\le2\max A_\ell B_\ell$。因此使 (6) 的消失论证适用于这份子列只余下列充分条件，
$$
 \lim_{K\to\infty}\sup_{T,R}\limsup_*\int
    \sum_{\ell:n_\ell=0}A_\ell B_\ell\mathbf1_{A_\ell B_\ell>K}
                                                    d\widetilde\mu_+=0 .    \tag{3}
$$
例如两窗上的 $A_\ell^2B_\ell+A_\ell B_\ell^2$ 总和均值有界即可。这里并未断言原格模型总能满足 (3)。在[全格距正规变化的三半端点](../endpoint/strict.md)已有更强的二阶界。
