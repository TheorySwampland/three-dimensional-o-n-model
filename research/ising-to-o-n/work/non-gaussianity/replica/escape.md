# 换接两条近臂后排除真实外逃

**研究推导，待复核。** 采用[两枚近端的前缀](retreat.md#目标与缺口)的全部假设及记号。三维最近邻零场单位球面，$N=3,4$，偶周期磁化率端点，W，磁盒和上指数二。$r\ll t\ll s$，普通磁振幅匹配，$c_t/c_r$ 有正下界，最内端另满足[近胞选择](../reconnect/cell.md#内端的选择)。先送偶周期热力学体积。

## 结论

任意固定的充分大 $D>4l$ 和 $l\ge1$ 有
$$
       \boxed{\quad \limsup_{\eta\downarrow0}
                 \limsup_{\rm 格距}\nu_4^{ff}(E_p(l))=0 .\quad}      \tag{1}
$$
因而[前缀的条件推论 (2)](retreat.md#目标与缺口)成立，
$$
       \boxed{\quad
           \frac{B_4(h_r,h_t,h_s^2)}{\sigma_r}
                          \le M_3(r,t)q_{ts}+o(1).
                \quad}                                              \tag{2}
$$
$E_p(l)$ 读的是格步走出 $tQ_l$ 后再到 $p_i$，不需要在外部有任何给定的时间下界。

将 $p_i$ 臂和一条远臂接成第一桥，把 $P_i$ 臂和另一条远臂接成第二桥。第一桥出盒再回标记胞的概率小，却不能单靠整个二阶估计抵消远磁窗自身的二阶增长。把两次标记距离小的部分单独估计，余下部分用互离的三次标记。

## 移到标记小胞的尺度

设 $b=\eta t,\ \Lambda=D/\eta$。先固定比例再送格距。把 $v$ 的支撑按边长 $\epsilon b$ 分成至多 $C\eta^{-3}$ 个小胞，$\epsilon>0$ 固定充分小。平移任一胞中心到零，以 $b$ 为空间单位，用支在 $Q_{2\epsilon}$ 内的一枚非负光滑窗 $w$ 覆盖该胞及原位置权。三类端各提出 $\sqrt{g_t/g_b}$ 后作如下替换。

* $p_i$ 用一枚共同的普通磁窗 $p$ 上控，母窗支在 $(7,10)^3$，由原来的有界小平移得到。
* $P_i$ 保留随点平移，写 $P_i'=\sqrt{g_b}\,\tau_i h_r$。
* 两枚 $f$ 均记作 $F$，母窗是 $\Lambda^{-2}\phi_\ast(x/\Lambda)$，$\phi_\ast$ 取固定正包络吸收平移，支在 $(7,10)^3$。

改用四臂单位 $b^3u_4(b)$，恢复原量时每胞的总倍数是
$$
         \left(\frac{g_t}{g_b}\right)^2
                          \frac{b^3u_4(b)}{t^3u_4(t)}
                =\eta^3\frac{\sigma_b}{\sigma_t}=(1+o(1))\eta^3 .
$$
最后一步用固定倍率的四荷传递。因此每胞只需在 $\Lambda\to\infty$ 时趋零。

在一条从 $p$ 到 $F$ 的普通桥 $\gamma$ 上，记实际停留为 $T_i$。再在余图抽取两根实轴的合计平方半径 $\rho$，联合测度记为 $\widehat\mu_{pF}$。置
$$
   B_i=\frac{w(i/b)T_i}{b^3u_4(b)}\,\frac12
                        [z_i^2\bar z_F\bar z_{P'_i}]_\rho,\qquad
   B=\sum_i B_i .
$$
以 $\mathcal E$ 记 $\gamma$ 从 $p$ 出发走出 $Q_{l/(2\eta)}$ 再回到 $Q_{2\epsilon}$ 的事件，空间用 $b$ 单位。若 $E_p(l)$ 发生，则从 $p$ 反读至标记已完成这样的行程。由[角图实际时间的切开](../reconnect/angular.md#结论)，每胞所需估计至多是上述倍数乘
$$
                      \int\mathbf1_{\mathcal E}B\,d\widehat\mu_{pF}.
                                                                    \tag{3}
$$
第二桥只提供在 $i$ 的一次真实时间，故取条件圆周均值保留第一桥的任何筛选。

对固定 $\Lambda$ 用[普通桥实际曲线](../saturation/zero.md#牛顿平台)的收敛得
$$
              \limsup_{\rm 格距}\widehat\mu_{pF}(\mathcal E)
                                        \le C_{D,l}\Lambda^{-1}.    \tag{4}
$$
布朗路径从有界支撑出发，第一次到达距离 $l/(3\eta)$ 以后，回到小盒略大包络的概率至多 $C\eta/l$，回返处的终点势一致有界。扩大回返盒、稍缩外盒可用闭事件取上限。

## 二次标记的薄条

用[小胞截断 (3)](../reconnect/cell.md#只读角图预测的近胞)，在每个 $r$ 级小胞上把 $B_i$ 乘该胞的同一保留指示，记为 $B'_i$，$B'=\sum_i B'_i$。三份普通端现在是 $p,F,F$。由于先固定 $\Lambda$，所引估计的常数允许依赖 $\Lambda$。故 $\int(B-B')\,d\widehat\mu_{pF}\to0$。对 $0<h<\epsilon$，置
$$
      d_*(i,j)=\min_{1\le a\le3}|i_a-j_a|,\qquad
      H_h=\sum_{d_*(i,j)<hb} B'_i B'_j,\qquad
      \omega(h)=\int_{\substack{|x|_\infty\le1\\ \min_a|x_a|<h}}
                                                   |x|^{-2}\,dx .
$$
则
$$
            \limsup_{\rm 格距}\int H_h\,d\widehat\mu_{pF}
                        \le C\Lambda\omega(h),\qquad \omega(h)\to0.
                                                                    \tag{5}
$$
这里常数与 $\Lambda,h$ 无关。

先去掉距离 $d=|i-j|_\infty<\delta b$，$\delta<h$。在 $d<Kr$ 用小胞截断的平方和趋零。对 $Kr\le d\le\delta b$，按[条件圆周 Ginibre 与中间距离 (5)](../reconnect/angular.md#中间距离的上界)同样有
$$
   \int B_i B_j\,d\widehat\mu_{pF}
           \le C_\Lambda b^{-6} (b/d)^3\sqrt{d/b}.
$$
原桥端是 $p,F$，所加的两枚普通反端均为 $F$。所有普通窗都在离两根正距离的同一侧。在所引论证中以 $b$ 作归一，把中间普通反端的尺度参数取一，磁高矩只需依赖 $\Lambda$ 的上界。两个根各带一枚小窗的六面近镜代价为 $C K_4(d)g_b/g_d$。普通侧的投影减去真空，六面传播给 $\sqrt{d/b}$，余下标度由 $K_4(d)/K_4(b)\lesssim(b/d)^4,\ g_b/g_d\lesssim d/b$ 得到。因此这部分总费用至多 $C_\Lambda\sqrt{\delta}$。

剩下的是 $\delta\le |x-y|_\infty$，$x=i/b,y=j/b$。可撤除截断，展开所引页的 Ginibre 上界。两处四荷各有一枚小窗，原桥的 $p,F$ 两个端必须分别接到一个真根。其余两枚 $F$ 可相接。按[同号小窗的额外因子](../reconnect/angular.md#异胞的两次标记)，任一 $P'$ 没有接回本根的项在固定 $\delta,\Lambda$ 下可略。下面给出一致上界
$$
           \limsup_{\rm 格距} b^6\int B_i B_j\,d\widehat\mu_{pF}
                               \lesssim \Lambda |x-y|^{-2}.         \tag{6}
$$
两根用 $e=(e_1+\mathrm i e_2)/\sqrt2$ 及 $\bar e$，各自小窗用相反零方向。四枚普通腿没有互配的项可把它们全部取成 $w_0=(e_1+\mathrm i e_3)/\sqrt2$ 上控，所有允许的配对内积非负且各所需项的系数有正下界。用[两处合并词全投影](../reconnect/clusterword.md#结论)后，每根各剩三枚同号腿，在四枚普通腿都接到两根时，根间只剩一根线。$p,F$ 的势在小盒上均为 $O(1)$，故这部分至多 $C|x-y|^{-1}$。

若有两枚 $F$ 直接相接，令这两枚取实方向 $e_2$，其它普通腿仍为 $w_0$。$e_2\cdot w_0=0$。两枚 $e_2$ 互配时所需系数仍为正；不互配时各系数的绝对值可按上一段四枚 $w_0$ 的读数上控。用相同的全投影，$e_2$ 互配多一份 $O(\Lambda)$ 的磁二点，根间至多两根线。固定 $\Lambda$ 时普通窗重叠可先在对侧用磁高矩分片去掉近碰。即得 (6)。按位置积分，$|x-y|^{-2}$ 在所用薄条的积分至多 $C\omega(h)$。固定 $\Lambda$ 后先送 $\delta\downarrow0$ 得 (5)，故没有要求前一段的 $C_\Lambda$ 一致有界。

## 三处互离后再用稀有事件

置
$$
       J_h=\sum_{\min(d_*(i,j),d_*(i,k),d_*(j,k))\ge hb}
                                       B'_i B'_j B'_k .
$$
按[三处互离的角图估计](../reconnect/threecell.md)，
$$
             \limsup_{\rm 格距}\int J_h\,d\widehat\mu_{pF}
                                   \le C_h\Lambda^{3/2}.             \tag{7}
$$
逐配置有 $(B')^3\le J_h+3B'H_h$。分 $H_h\ge(B')^2/6$ 与补集得到
$$
                                B'\le\sqrt{6H_h}+(2J_h)^{1/3}.
$$
因此由 (4)、(5)、(7)，先用 Cauchy 再用 Hölder，(3) 的格距上极限至多
$$
                         C_{D,l}\sqrt{\omega(h)}
                                +C_{D,l,h}\Lambda^{-1/6}.
$$
还原各胞的 $\eta^3$ 倍数并求和，在固定 $D,l,h$ 时送 $\eta\downarrow0$，再送 $h\downarrow0$ 得 (1)。整个论证只在普通桥上取实际曲线极限，未将四臂的时间占用收敛当作四臂的一致轨迹收敛。
