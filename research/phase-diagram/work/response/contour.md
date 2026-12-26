# 同一增压和同一观测半径上的有号预测检验

研究推导，待复核。三维最近邻，任意固定 $N\ge2$。令 $P_\beta(h)$ 为每点增压，$M=M_\beta(h)$ 为真实磁化。给定小量 $u>0$，在每个温度上取 $h=b_\beta(u)>0$ 使 $P_\beta(h)=u$。观察半径 $R$ 为二的幂，在整个温区固定。用[两臂预测](partition.md)的 $T_R$，这是零场预测函数在两份真实律下的期望差的带权和。在每一档 $r$ 允许至多 $n_r$ 个组，或取 $1/p_r\le n_r$。设
$$
                  K_R=1+\sum_{r<R,\ r\ {\rm 二进}} n_r/r .
$$
也可用[仅需有限条带](predict.md#只需求有限零场条带的规则)的版本。以 $B$ 为横截面边长，令
$$
           V_u(\beta)=\frac{1}{hM}
                  \liminf_{B\to\infty}\ \inf_{\rm 规则} T_R .
$$
可只取全部确定分组及组内次序，每个有限 $B$ 的候选数有限，$V_u$ 可测。若扩大到任意辅助记录，以下积分可以直接对文中给出的公共可测下界进行。预测次序及分组均可逐温度、逐档重新选。

## 阈值差的两种强制增长

若 $\beta_*<b<\beta_c$，取 $J=[\beta_*,b]$ 和
$$
      R=2^{\lceil\log_2(L u^{-1/3})\rceil},\qquad
                  w(\beta)=\frac{b-\beta}{b-\beta_*},
$$
$L$ 为充分大固定数。设 $K_R=o(\log R)$。必有
$$
    \boxed{\qquad
         \liminf_{u\downarrow0}
            \frac{\int_J w(\beta)V_u(\beta)\,d\beta}{\log(1/u)}
                  \ \ge\ \frac3{16} .
         \qquad}                                                    \tag{1}
$$
若 $J\cap\mathcal D_N$ 的 Lebesgue 测度为正，则更强，对所有充分小的 $u$，
$$
   \boxed{\quad
        \int_J V_u(\beta)\,d\beta\ \gtrsim_J R^{1/8},
               \qquad
        \int_J w(\beta)V_u(\beta)\,d\beta\ \gtrsim_J R^{1/8}.
        \quad}                                                      \tag{2}
$$
(2) 允许 $K_R=o(R^{1/8})$。若 $b$ 本身零场可和，(1) 也可去掉 $w$。因此不必另估最近邻读数的负部，也不需要判断发散集在右侧是否有内点。这里只用零场条件预测，但计算期望差时须保留真实有场律。

确实，[两臂误差式 (1)](partition.md#真实短键的误差)和[等增压线的导数](../pressure/strip.md#沿一条等增压线)给
$$
 \boxed{\qquad
       V_u(\beta)\ \ge\
        \partial_\beta\log b_\beta(u)+\frac{2\bar D_R}{R hM}
                                                  -C K_R .
        \qquad}                                                     \tag{3}
$$
这里 $3d=\partial_\beta P_\beta(h)$ 在定场下微分，$-3d/(hM)=\partial_\beta\log b_\beta(u)$，$u\le hM\le2u$。有限规则下右侧加回 $C K_R$ 也是上界。由[长键的符号](criterion.md#长键的符号)，在 $J$ 中 $\bar D_R\ge M^2/2$，所以第二项非负。在发散点还由[全分量弱场下界](../disorder/average.md)有 $h\le C u^{11/16}$，从而
$$
         \frac{2\bar D_R}{R hM}\ \gtrsim\
                        \frac{u}{R h^2}\ \gtrsim R^{1/8}.
$$
在所有温度 $u\le b_\beta(u)\le C\sqrt u$。对数导数直接积分或用 $w$ 分部都至多损失 $O_J(\log(1/u))$，故发散点占正测度时得 (2)。

若发散点零测度，对几乎所有 $\beta\in J$，有
$b_\beta(u)\sim \sqrt{2u/S(\beta)}$，而 $b_{\beta_*}(u)\le C u^{11/16}$。于是
$$
      \int_J w(\beta)\partial_\beta\log b_\beta(u)\,d\beta
       = \frac1{|J|}\int_J\log\frac{b_\beta(u)}{b_{\beta_*}(u)}\,d\beta
       \ge (3/16-o(1))\log(1/u)
$$
用归一化之后的统一下界及 Fatou 即可。可和右端则直接读两个端点。此处 $\beta_*\in\mathcal D_N$ 的事实和 $S=\chi/N$ 的归一化见[端点与场](../../input/README.md#哪些温度必须分清)。

## 有序分支的有限右端

若 $N\ge3$，$[a,b)$ 在同一有序分支内且 $m_*(b)=0$，取 $R=2^{\lceil\log_2(u^{-1/2})\rceil}$，$K_R=o(\log R)$，则
$$
      \boxed{\qquad
             \liminf_{u\downarrow0}
              \frac{\int_a^b V_u(\beta)\,d\beta}{\log(1/u)}
                      \ge\frac7{142}.
             \qquad}                                                \tag{4}
$$
不需在趋近 $b$ 时把有序内点的长键渐近作一致估计。

事实上任意 $r\ge1$ 时 $D_r\ge-C/r$，常数只读正紧温区与分量数。为见此，先在更小的齐次正场 $s$ 下计算点积，减去 $M_\beta(s)^2$。对每个中心化实分量用[单点最大相关](../../../ising-to-o-n/work/continuity/maximal.md#反射正性的任意块最大相关界)，得绝对值至多 $C/r$。正场混合及反射输入如[邻温轴值](../fieldpower/single.md#压强半径内的真横向读数)。固定距离送 $s\downarrow0$ 后，点积由平移不变态分类识别，均值长度趋于 $m_*(\beta)$。真实 $h$ 场的轴向点积至少为 $M_\beta(h)^2\ge m_*(\beta)^2$，这由反射正性对中心化分量直接得到。故 (3) 第二项在所取半径下至少为 $-C/(R^2u)\ge-C$。

又有 $b_a(u)\le u/m_*(a)$，而[终点幂次](../anisotropy/combine.md#终点横向磁化率与两种稀疏记录)给任意 $0<\alpha<7/135$ 下 $b_b(u)\ge c_\alpha u^{1/(1+\alpha)}$。在 (3) 积分、除以 $\log(1/u)$ 后令 $\alpha$ 增至 $7/135$，即得 (4)。

两种检验都可取 $n_r=1+\lfloor r/\log(2+r)\rfloor$，此时 $K_R=O(\log\log(4+R))$。尚须从有限零场条带的预测给出相应积分上界。仅控制各固定半径或各固定有序内点不能排除 (1) 或 (4)。
