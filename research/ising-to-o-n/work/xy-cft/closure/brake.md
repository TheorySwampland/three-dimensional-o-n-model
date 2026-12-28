# 非唯一要求整段完整速度小于活动平方

**原格推导，待复核。** C138 用 [C137 的代数时间权](hull.md#时间权) 及 [C136 的共同原函数](joint.md#一步的两种结论)，所有常数仍可按固定磁聚点 $Q$ 预选。$N<\rho\le N+1,\ \rho\ge2,\ \gamma=\rho/2$。$w_i$ 是全轴非负速度包络加格长指数尾，$\ell$ 为报告步长。设 W 失败。

## 结论

在任意 $Q$ 有 $\delta_1>0$ 及趋于 $Q$ 的实际时刻列 $i$，$d\to0$，$a=|e_i|=d^{\gamma+o(1)}$，使
$$
 \boxed{\qquad
      \max_{|j-i|\le d^{-\delta_1}} w_j=o(a^2),\qquad
      \sup_{|j-i|\le d^{-\delta_1}} |e_j-e_i|=o(a).
             \qquad}                                               \tag{1}
$$
这整段的磁律一致趋于 $Q$，到访问端及真实格长截断仍有远大于对数的余量。以每个位置为中心，在其任意预定固定倍 $L=\log(\mathrm e/d)$ 步内有一份共同正驻定参照使混合距离至多 $d^{1-o(1)}$。该处的原磁力至多 $C d^\beta$，$N<\beta<\rho$。还可使
$$
             \sup_{|j-i|\le d^{-\delta_1}}
                       |D_*(t_j)-D_*(t_i)|=o(a).
$$
对 (1) 首式可先略缩半宽再改为全体实时间。$d$ 是代数峰包络值，未要求 $D_i=d$。

## 由一次较大速度得到一批

按 C137 取 $\beta,\eta$。取足够小的固定 $\epsilon>0$，使 $4\epsilon<\rho-\beta$。取
$$
   0<\theta\le \min(1/2,1/N),\qquad
              (\rho+\epsilon)(1+\theta)<2\beta .
$$
因 $\beta>N$，$\rho\le N+1$，可以同时满足。时间幂 $\delta$ 在这些选择以后取充分小。沿任意缩向 $Q$ 的晚期实段施 C137，记 $k(i)$ 为配峰，$r_i$ 为峰包络。$w_i>0$，$m_i$、两种内点均如该页。置 $T_i=\lfloor r_i^{-\delta/2}\rfloor$。

若取不到 (1)，则在一份固定邻域的充分晚期段，对每个第二种内点有
$$
                   \max_{|j-i|\le T_i} w_j \ge c_1 |e_i|^2        \tag{2}
$$
某个 $c_1>0$。确实否则可取邻域递缩、门槛趋于无穷、(2) 比值趋零的一列。按 [C137 (5)–(6)](hull.md#两种峰) 令 $d=r_i$，在 $T_i$ 的窗口上已有 $|e_i|=d^{\gamma+o(1)}$ 和其余条件。真实矩阵微分给 $|D_*'|\le C(H_\nu+\sigma)$，任意一个相邻报告间隔用包络对数 Lipschitz，故总改变量为 $o(T_i a^2)=o(a)$。取 $\delta_1=\delta/3$ 即够。以下假设 (2)。

对每个第二种内点 $i$ 有一组互异位置 $\mathcal J_i$，满足
$$
      |\mathcal J_i|\ge T_i,\qquad
            |j-i|\le2T_i,\qquad w_j\ge c_2 |e_i|^2
                                    \quad(j\in\mathcal J_i).        \tag{3}
$$
证明在 $|j-i|\le 3T_i$ 内有 $r_j/r_i\to1$，$w_j\le C r_i^{\gamma+\eta}$，(3) 所需的段端余量保持。取 (2) 取得处 $j_0$，由 C137 (3) 有 $|V(t_{j_0})|\ge c' |e_i|^2$。在上述实时间窗以 $D_*=D_*(t_i)$ 作常矩阵，由[对称速度方程](../extended/matrix.md#结论) 有
$$
       V'(s)=-D_* V(s)+G(s),\qquad
               \sup |G|\le C T_i r_i^{2\gamma+2\eta}.
$$
在 $D_*$ 的非负谱上从左端向中间传，负谱从右端反传。给任意 $1\le h\le T_i$，两段半群范数均不超过一。因此
$$
       |V(t_{j_0})|\le |V(t_{j_0-h})|+|V(t_{j_0+h})|
                                   +C T_i^2 r_i^{2\gamma+2\eta}.
$$
末项为 $o(|e_i|^2)$，每对至少一处有 (3) 的下盖。这里只冻结固定的一张对称矩阵，没有使用 $\|D_*\|T_i$ 的上盖。

## 分配原函数的增量

对 $m_i\ge(C_0/2)r_i^{-\delta}$ 的所有点定义 $\mathcal E_i$，其余置零。给第二种内点使用 C136 (4)，有
$$
          \mathcal E_{i+1}-\mathcal E_i
                     \ge c_3 w_i^2-\varepsilon_0 |e_i|^4 .         \tag{4}
$$
$\varepsilon_0>0$ 可在缩小邻域及提高晚期门槛时任取，$c_3>0$ 固定。这里及以下的统一性均按最坏列，$m_i$ 保证两个端点都定义了原函数。给第一种内点使用 C136 (2)，有
$$
       \mathcal E_{i+1}-\mathcal E_i
                       \ge c_3 w_i^2-C r_i^{2\rho-2\epsilon}.      \tag{5}
$$
只支付两种数额。
* 对每个第一种内点 $i$，从峰 $k(i)$ 向 $i$ 分配 $b_i=r_i^{2\beta+2\delta}$。按 [C137 (4)](hull.md#两种峰)，对每个峰 $k$ 的总支出至多
  $$
      2\sum_{h\ge0}(r_k^{-\delta}+h)^{-(2\beta+2\delta)/\delta}
             \le C_\delta r_k^{2\beta+\delta}
                     \le (c_3/4) w_k^2 .
  $$
  $r_k$ 一致充分小即可。$i=k$ 时把收支同时记账。
* 对每个第二种内点 $i$，从 $\mathcal J_i$ 的每个 $j$ 向 $i$ 分配 $b_{ij}=q_0|e_i|^4/|\mathcal J_i|$。由 (3)，每个 $j$ 的总支出至多 $C q_0 w_j^2$。确实若 $j\in\mathcal J_i$，则 $r_i\asymp r_j$，$T_i\asymp T_j$，这样的 $i$ 至多 $C T_j$ 个，各项至多 $C q_0 w_j^2/T_j$。取 $q_0$ 使 $Cq_0<c_3/4$，再取 $\varepsilon_0<q_0/2$。这些数额允许使用距内点 $2T_i$ 内的非内点，后面直接控制切口改变量。

将两种分配统一记为 $b_{ij}\ge0$，下标第一处是收取者，第二处为支出者。令
$$
       \widetilde{\mathcal E}_l=\mathcal E_l+
                   \sum_{i,j} b_{ij}
                        \left(\mathbf1_{\{i<l\}}-\mathbf1_{\{j<l\}}\right).
$$
各实际段有限，故此式逐格有意义。在全部切口包括非内点上有
$$
         |\widetilde{\mathcal E}_l-\mathcal E_l|
                                        \le C r_l^{2\beta+\delta}. \tag{6}
$$
第一种若跨过 $l$，由 C137 (2) 有 $r_i^{-\delta}\ge\max(r_l^{-\delta},|i-l|)$，故按刚才的级数求和。第二种若跨过 $l$，则 $r_i\asymp r_l$ 且 $|i-l|\le C T_l$，每份内点总额 $q_0 |e_i|^4\le C r_i^{2\rho-2\epsilon}$。因此共至多 $C r_l^{2\rho-2\epsilon-\delta/2}$，满足 (6)。

## 各内点及两端的长度

令
$$
            F_i=w_i+
             \begin{cases}
                 r_i^{\beta+\delta},&\text{第一种内点},\\
                 |e_i|^2,&\text{第二种内点},\\
                 r_i^{\rho+\epsilon},&\text{非内点}.
             \end{cases}
$$
每一处 $F_i\ge c r_i^{\rho+\epsilon}$，由 C137 (5) 对第二种的统一精度。按 (4)–(6)，对内点
$$
  \widetilde{\mathcal E}_{i+1}-\widetilde{\mathcal E}_i\ge c_4 F_i^2 ,
       \qquad
  |\widetilde{\mathcal E}_i|+|\widetilde{\mathcal E}_{i+1}|
                                                 \le C F_i^{1+\theta}.
                                                                    \tag{7}
$$
确实第一种所收 $b_i$ 严格盖住 (5) 的负项，第二种所收盖住 (4) 的负项。第二个上盖用 C136 逐种的两端式，(6) 可用 $(\rho+\epsilon)(1+\theta)<2\beta$。第一端的 $r_i$ 与第二端的 $r_{i+1}$ 可比。旧检测柱的一步 $|u_i|\le C w_i+O(r_i^B)$ 由[实际柱变分](../extended/letter.md#冻结公式)得出，$B$ 可任意预定。

令 $H_i=\operatorname{sgn}(\widetilde{\mathcal E}_i)
                      |\widetilde{\mathcal E}_i|^{\theta/(1+\theta)}$。由 (7)，从 $H$ 换回原函数的逆在整个端点区间内导数至多 $C F_i$。非内点有 $r_i\le C m_i^{-1/\delta}$，$|u_i|\le C D_i$ 用[同一份参照的根距离](../sixshell/summation.md#对同一份参照取折扣峰)。这时 $|H_i|+|H_{i+1}|\le C r_i^{c_5}$，某个 $c_5>0$ 可与小 $\delta$ 无关。确实若原函数已置零只须 (6)，未置零处用 C136 (2) 的上盖及 $w_i\le r_i^{\gamma+\eta}$，$r_{i+1}\asymp r_i$。故对全部相邻位置
$$
     \boxed{\qquad
         |u_i|+F_i\le C(H_{i+1}-H_i)+ C m_i^{-P_0},
          \qquad P_0=\min(1,c_5)/\delta .
           \qquad}                                                 \tag{8}
$$
可预取 $\delta$ 使 $P_0>2+2/\xi$。同时每个位置有 $|H_i|\le C F_i^{c_6}$，内点用 (7)，非内点用 $F_i\ge r_i^{\rho+\epsilon}$。以上对任意一份充分小的固定邻域及充分晚的实段成立。若某项统一估计不能取得，就取缩邻域中最坏的单点、相邻对或峰到该处的整段。C137 及本页前两节在该列上均适用。需要同时控制的只是有限个固定上盖与误差容差。

最后按 [Ac16 首出](../activation/envelope.md#从一次穿出到反例列)，在该固定邻域内取由趋于 $Q$ 开始到首次离开的段 $[a,b']$。邻域闭包在更大优先区内，端点仍可读取共同报告，亦可在最后的内部点停下。设终点磁极限为 $Q'\ne Q$。由 (8) 得 $\sum_{i<b'}F_i\le C$。固定大 $M$，分别在 $[a+M,a+2M]$ 及 $[b'-2M,b'-M]$ 选 $l,r$ 使 $F_l+F_r\le C/M$。对这两点之间再用 (8)，
$$
       |x_r-x_l|\le C\left(M^{-c_6}+M^{1-P_0}
                                  +\sum_{i\ge a} t_i^{-\xi P_0}\right).
$$
先令 $a\to\infty$，再令 $M\to\infty$。各固定端偏移有相同磁极限和报告极限，故 $x(Q')=0$。又 $D_r\le r_r\le C F_r^{1/(\rho+\epsilon)}$，$|x_r-z_r|\le C|f(x_r)|^{1/N}$。让 $M$ 变大并用固定盒连续性，$Q'$ 的报告即 $p(0)$，与[报告单射](../relative/step.md#在同一邻域重启)矛盾。于是 (2) 不成立，得 (1)。
