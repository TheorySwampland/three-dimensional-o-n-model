# 两个确定的完整小盒之间，一荷仍强而二荷昂贵

**研究推导，待复核。** 在[削弱总量](geometry.md)的三维临界自由 XY、W 及无纯接触假设下，可选固定的 $c,\kappa>0$ 和无穷多个 $R$，以及半径 $p\in(0,1]$ 的有限图和确定位置 $w$，$R/4\le|w|\le10LR$，使
$$
 \begin{gathered}
            J_{ij}=\beta_\chi p_i p_j,\qquad
     p_z=1\quad (z\in Q_{R^\kappa}\cup(w+Q_{R^\kappa})),\\
  \boxed{\quad
       G^J_{ab}\ge R^{-2+c},\qquad
       K^J_{ab}\le R^{-c}(G^J_{ab})^2
          \quad(a\in Q_{R^\kappa},\ b\in w+Q_{R^\kappa}).
       \quad}                                                       \tag{1}
 \end{gathered}
$$
整张图仍满足[各球的削弱总量 (1)](geometry.md)及其对数形式。这里 $G^J,K^J$ 是单位圆自旋的一荷、二荷二点。仅对原临界图的荷比做比较还不足以排除 (1)。

## 从整个外壳抽一个位置

先取[完整无权壳](geometry.md#远端可取以根为心的完整无权壳)的图。以 $B=B_R$ 记该外壳，令
$$
       g_z=G^J_{0z},\qquad H=\sum_{z\in B}g_z,\qquad
       U=\sum_{z,z'\in B}\langle \sigma_0^2\bar\sigma_z\bar\sigma_{z'}\rangle_J,
               \qquad \sigma_j=e^{\mathrm i\theta_j}.
$$
本节 $g_z$ 为改图点值。可取 $\delta>0$ 使 $H\ge R^{1+\delta}$，$U/H^2\le R^{-\delta}$，且 $Q_{R^\delta}$ 内半径全为一。用概率 $g_z/H$ 抽 $z$，则
$$
     \mathbb E\frac{K^J_{0z}}{g_z^2}\le \frac{2U}{H^2}.
$$
确实[同号三角](../../large-charge/collisionlimit.md#两条格点比较)取一对重合普通端 $z,z$，以 $z'$ 为第三枚普通端，得
$K^J_{0z}g_{z'}\le2g_z\langle\sigma_0^2\bar\sigma_z\bar\sigma_{z'}\rangle_J$。
对两点独立按该概率求和即可。

另有
$$
 \begin{aligned}
      \Pr\{g_z<R^{-2+\delta/2}\}
          &\lesssim R^{-\delta/2},\\
      \mathbb E\sum_{v\in z+Q_{A R^\kappa}}(-\log p_v^2)
          &\lesssim_A R^{-3/2+o(1)}
                   R^{3\kappa} R^{5/2+o(1)}/H
           \lesssim_A R^{3\kappa-\delta+o(1)}
 \end{aligned}
$$
对固定 $A$ 和 $\kappa<\delta/1000$。第一式只用外壳的体积，第二式用 $g_z\lesssim R^{-3/2+o(1)}$ 及[各球对数总量](geometry.md#还可用对数度量)。因此除了抽样权为 $o(1)$ 的位置，均有
$$
       g_z\ge R^{-2+\delta/2},\qquad
       K^J_{0z}/g_z^2\le R^{-\delta/2},\qquad
          \sum_{v\in z+Q_{A R^\kappa}}(-\log p_v^2)
                         \le R^{-\delta/2}.
$$
特别有至少 $R^{5/2+\delta-o(1)}$ 个可供选择的确定位置。任选一个记为 $w$，恢复其加厚盒中的半径。按[恢复内盒](protection.md#恢复内盒的全部半径)，一、二荷点值均只改变 $1+o(1)$ 的倍数。

## 两个小盒里的移动

$A$ 固定充分大。按[传播到其它内点](protection.md#传播到其它内点)的证明，两处加厚盒内均有一致下界
$$
        G^J_{0a},G^J_{wb}\gtrsim R^{-2\kappa},\qquad
          K^J_{0a},K^J_{wb}\gtrsim R^{-12\kappa}
$$
于 (1) 所取的点。普通三角乘积及同一证明中的同向两荷乘积给
$$
       G^J_{ab}\ge G^J_{a0}G^J_{0w}G^J_{wb},\qquad
        K^J_{0w}\ge 6^{-2} K^J_{0a} K^J_{ab} K^J_{bw}.
$$
因此第二个比值至多多付 $C R^{32\kappa}$。取 $c=\delta/4$ 即得 (1)。也可以选取至多 $R^{\delta/4}$ 个上述合格的远点，共同恢复全部加厚盒，因对数的总恢复量仍是 $o(1)$，所有选中点同时满足结论。

由此，若能在满足[总削弱上界](geometry.md)的这类图上，仅对两端已有完整小盒且 $G^J_{0w}\ge R^{-2+c}$ 的点对，证明 $K^J_{0w}/(G^J_{0w})^2\ge R^{-o(1)}$，即可排除本反设。这里得到的是必要构形，未证明这样的下界。
