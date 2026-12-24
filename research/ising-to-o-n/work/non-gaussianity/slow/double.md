# 一对真腿和窗腿在同一格胞读两次

**研究推导，待复核。** 三维最近邻铁磁球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态。以下不用 W。在许多隔开的格胞上考虑一访对应的复读数。均值要保留在乘积内，每个格胞允许再取一次共轭，因此可以直接控制各个子表平均数的平方乘积。

## 结论

给定 $1<\rho<3/2$ 和固定 $C_0$。每个格胞有中心 $o_i$ 和充分大的二进半径 $r_i$，满足
$$
    b_l\le C_0 (r_i/l)^\rho b_{r_i}\quad(1\le l\le r_i),\qquad
    b_r^2=\langle z_0^2\bar z_{r e_1}^2\rangle,\qquad
    g_r=\langle z_0\bar z_{r e_1}\rangle,\qquad z=s^1+\mathrm i s^2 .
$$
格胞之间要求
$$
    d_{ij}=|o_i-o_j|_\infty\ge100\max(r_i,r_j),\qquad
          \max_i\sum_{j\ne i}(r_i r_j)^{1/4}/\sqrt{d_{ij}}
                                                \le\epsilon .
$$
记 $Q_r(o)$ 为最大范数格盒。以下局部定义中略去 $i$，取 $r=r_i,\ o=o_i$。设 $f$ 为 $Q_r(o)$ 上的均匀概率除以 $\sqrt{g_r}$，$\nu$ 为 $Q_{\lfloor r/8\rfloor}(o)$ 上的均匀概率。置
$$
 \begin{aligned}
     X_x &= z_x/\sqrt{g_r},\qquad F=z_f,\qquad c=b_r/g_r,\qquad
        L_x=X_x\bar F,\qquad A_x=X_x^2\bar F^2/c,\\
     m_x&=\langle A_x\rangle/\langle L_x\rangle,\qquad
        A_i=\sum_x\nu_x A_x,\qquad
        B_i=\sum_x\nu_x m_x L_x,\qquad Y_i=A_i-B_i .
 \end{aligned}
$$
取 $\epsilon$ 充分小。对任意不交的非空子表 $E_1,\ldots,E_h$，以 $\operatorname{av}_E$ 表格胞的算术平均。则
$$
 \boxed{\begin{aligned}
    \left\langle\prod_{a=1}^h
             |\operatorname{av}_{i\in E_a} Y_i|^2\right\rangle
         &\le\prod_{a=1}^h C(\epsilon^2+1/|E_a|),\\
    \left\langle\prod_{a=1}^h
             |\operatorname{av}_{i\in E_a}(B_i-\langle B_i\rangle)|^2
                                                        \right\rangle
         &\le\prod_{a=1}^h C(\epsilon^2+1/|E_a|),\\
    \left\langle\prod_{i\in E}|A_i|^2\right\rangle &\le C^{|E|}
                                        \qquad(\text{任一子表 }E).
 \end{aligned}}                                                      \tag{1}
$$
常数只依赖 $N,\rho,C_0$。任意有限格胞表也可先取充分大的偶周期图，保留固定余量。格胞个数不参与常数。普通窗可换为被固定倍数的 $f$ 上控且在 $Q_r(o)$ 有相应正底的窗。

## 同一格胞中的费用

在本格胞内取 $x,y\in\operatorname{supp}\nu$，记
$$
       d=1\vee |x-y|_\infty,\qquad D=(r/d)^\rho,\qquad
           U=1+\langle X_x\bar X_y\rangle,\qquad \beta=cD.
$$
由[普通增长 (1)、(3)](../twoplane/regular.md#结论)和[普通窗 (3)](../offdiagonal/window.md#把窗当作单腿)，
$$
 \begin{aligned}
     &1\le U\lesssim D,\qquad
       \langle X_x\bar F\rangle\asymp\langle |F|^2\rangle\asymp1,\qquad
       \langle X_x^2\bar F^2\rangle\lesssim c,\\
     &\langle X_x^2\bar X_y\bar F\rangle\lesssim\beta,\qquad
       \langle X_x^2\bar X_y^2\rangle\lesssim\beta^2,\qquad
       \langle X_x^2\bar X_y^2 |F|^2\rangle\lesssim\beta^2 .
 \end{aligned}                                                       \tag{2}
$$
这些文献取的包络指数可用任意固定 $\rho_1\in(3/2,3)$，其 $B(l)=\max_{h\le l}(h/l)^{\rho_1}b_h\lesssim (r/l)^\rho b_r$，故仍得到此处的较小指数。最后一项在不同点用[二荷与普通窗 (1)](../offdiagonal/window.md#结论)。同点时用 $|X_x|\le1/\sqrt{g_r}$ 及 $r^\rho b_r\gtrsim1$。普通下界可在 $x$ 附近固定比例的轴向小盒取和，用[轴点邻域的反射差](../../large-charge/endpointspread.md)。若将 $F$ 换为距中心 $O(r)$ 的其它同单位体积窗，上界仍可用。对距 $x,y$ 都为固定正倍率 $r$ 的另一真点 $x'$，也有
$$
       \langle X_x^2\bar X_y\bar X_{x'}\rangle\lesssim\beta,\qquad
       \langle X_x^2\bar X_{x'}\bar F\rangle\lesssim c.
$$

先证
$$
              \langle X_x\bar X_y |F|^2\rangle\asymp U.             \tag{3}
$$
上界按普通配对抽取。记 $v=U-1$。下界用[四标签三角](../../large-charge/labelexchange.md#三角不等式)，左侧开根至少为
$$
     \left|\sqrt{v\langle |F|^2\rangle}
         -\sqrt{\langle X_x\bar F\rangle\langle X_y\bar F\rangle}\right|.
$$
故 $v$ 很小时成立。对 $v$ 有固定正底的情形，将 $F$ 换成 $F_0$，为 $o+ \lfloor r/2\rfloor e_1$ 附近半径 $\tau r$ 的格盒上均匀概率除以 $\sqrt{g_r}$。则 $\langle X_x\bar F_0\rangle,\langle X_y\bar F_0\rangle\lesssim1$，但 $\langle |F_0|^2\rangle\gtrsim\tau^{-1}$。后者用[轴值和与盒内和](../../large-charge/tensorhardy.md#轴值和与盒内和)及[轴值尺度比较](../../continuity/prediction.md#逐点的尺度比较)，常数对 $\tau<1/8$ 一致。取 $\tau$ 足够小固定，三角式即给正下界。再按窗的逐点支配及矩非负性换回 $F$，至多付固定常数。

在距中心 $4r$ 的任一坐标面反射，记反射共轭为 $\Theta$。若 $W$ 是至多三枚 $F,\bar F$ 的乘积，则
$$
             \|X_x^2\bar X_y W\|_\Theta\lesssim \beta .             \tag{4}
$$
核对这一步是为避免在相近的 $x,y$ 上再损失一份 $U$。用 $x',y'$ 表镜像。反射平方的真点为 $+2x,-y,-2x',+y'$，单位均为 $1/\sqrt{g_r}$。与只含 $+x,-x'$ 的第二表作[根式交换](../reconnect/exchange.md#结论)，冻结这两枚共同标签。第二表分母 $\langle X_x\bar X_{x'}\rangle\asymp1$，因为镜像距离是轴距。交换第一表另一枚 $+x$，平方后只需如下三种乘积上界，窗包括其镜像。

* 同 $-x'$ 交换，第二表得 $O(c^2)$，第一表余下普通标签按对抽取至多 $O(U^2)$。
* 同 $-y$ 交换，第二表得 $O(\beta)$，第一表用[两枚同号成组抽取](../summable/group.md#两个正号组)抽出 $-2x'$，其两个伙伴至多一枚 $y'$，代价 $O(\beta)$，余下普通配对均有界。
* 同一枚负窗交换，第二表得 $O(c)$，第一表仍可用 $O(\beta)$ 抽出 $-2x'$，余下普通配对至多 $O(U)$。

由 $cU\lesssim\beta$ 得 (4)。同一格胞内 $X_x W,F W$ 的反射范数有界，$X_x\bar X_y W$ 的至多 $C U$，均由普通配对。$X_x^2 W$ 的范数至多 $C c$，由[分离的二荷与普通窗](../offdiagonal/window.md#结论)。

## 每个格胞的先后两组标签

第一式展开后一个格胞要么用一次 $A_x-m_xL_x$ 或其共轭，要么用一次及另一次的共轭，位置为 $x,y$。以下分别称为单次和双次。先在每胞按给定次序放一至两对**背景**，再把新一对写成 $u v$，正腿在前，负腿在后。

单次的背景取 $(X_x,\bar F)$，新一对为 $(X_x/c,\bar F)$。如读共轭，则两对均共轭并翻转次序。单次因子为
$$
                  L_x(u v-m_x).
$$
双次时依次取背景
$$
        (X_x,\bar F),\qquad(F,\bar X_y/U),
$$
新两对为
$$
     (u_1,v_1)=(X_x\sqrt U/\beta,\bar F),\qquad
     (u_2,v_2)=(F,\bar X_y\sqrt U/\beta).
$$
以 $a=D/\sqrt U$ 表示改标因子，$a$ 有固定正底。双次的原因子恰为
$$
       D^2\,\frac{L_x\bar L_y}{U}
                          (u_1v_1-m_x/a)(u_2v_2-m_y/a).             \tag{5}
$$
第三式中双次的写法相同，只要令两处减项为零。

只看一胞，在每个背景前缀 $Z$ 上，若有未放的背景，用其紧接的一对作为候选，否则用任一新对的正腿与任一新对的负腿作为候选。记候选为 $(u,v)$。则
$$
 \begin{aligned}
      &\langle Z\rangle\asymp1,\qquad
        \|Z u\|_\Theta+\|Z v\|_\Theta\lesssim1,\\
      &0\le\langle Z u v\rangle/\langle Z\rangle\lesssim1 .
 \end{aligned}                                                       \tag{6}
$$
当候选为下一个背景时末项另有固定正底。第一项用 (3)，第二项用上述反射界，双次时 (4) 的费用乘上 $\sqrt U/(\beta U)$ 后有界。末项在双次全背景下，两枚新真点腿用 (2) 的最后一项。仅有一枚新真点腿时，按同号成组抽取 $X_x^2$ 或 $\bar X_y^2$，与另一枚真点和一窗配对至多 $C\beta$，与两窗配对至多 $C c$，其余普通一对有界，故乘上 $\sqrt U/(\beta U)$ 后亦有界。均为新窗时只须普通配对。

## 从局部读数到全表

令 $Z$ 现为全部本地背景前缀的乘积，$G^Z_{ij}=\langle Z u_i v_j\rangle/\langle Z\rangle$，两腿可在相应格胞的候选中任选。当 $i=j$ 时，两腿可取同胞不同候选。若先只放 $i,j$ 两胞的背景且 $i\ne j$，由 (6) 和[远处预测 (2)](../../continuity/prediction.md#结论)，
$$
          \sqrt{G^Z_{ij}}\le V_{ij}:=
                       C_1(r_i r_j)^{1/4}/\sqrt{d_{ij}} .          \tag{7}
$$
这里分子两组各有净一荷，分母的正底与以下归纳同时得到。

写 $\alpha_l\in\{0,1,2\}$ 为格胞 $l$ 已经放入的背景对数，令 $W_{ij}^\alpha$ 为从 $i$ 到 $j$ 的所有正长步列的费用之和。每步用上式 $V$，$V_{ii}=0$。每个中间点 $l$ 再乘 $C_2\alpha_l$。常数 $C_2$ 取大于一个固定数，使下文所有分母的平方根倒数有此上界。$\epsilon$ 充分小时由几何级数可得 $W$ 的行列和均为 $O(\epsilon)$。

按 $\sum_l\alpha_l$ 归纳，枢纽是去掉异胞 $l$ 最后一对背景成 $Z'$ 时
$$
        |\sqrt{G^Z_{ij}}-\sqrt{G^{Z'}_{ij}}|
              \le \sqrt{G^{Z'}_{il}G^{Z'}_{lj}/G^{Z'}_{ll}} .      \tag{8}
$$
这是带背景的四标签三角，右边在 $l$ 的候选就是被去掉的那一对。先由较短背景的本胞下界保证 $\langle Z\rangle$ 为正。对 $i=j$ 从只放本胞背景的 (6) 出发，依次加上其它各胞，较短背景的异胞上界 $\sqrt{G^{Z'}_{il}}\le W_{il}^{\alpha-e_l}$ 使累计平方根误差至多 $2C_2\sum_l W_{il}^\alpha W_{li}^\alpha=O(\epsilon^2)$。故仍有 (6) 的本胞响应界及下一个背景的固定正底，后者可取原下界的一半。这也说明前面如何选 $C_2$。

若有背景的格胞只有 $i,j$，把第一胞全部放好后再按顺序放另一胞，所证局部正底给 $\langle Z\rangle$ 的固定正底，故 (7) 成立。若还有其它胞 $l$，去掉它最后一对，(8) 用步列中经过一次新编号的中间点 $l$ 的部分支付。确实把 $\alpha_l$ 理解为该处已有的不同编号数，则
$$
     W^\alpha_{ij}\ge W^{\alpha-e_l}_{ij}
                   +C_2 W^{\alpha-e_l}_{il}W^{\alpha-e_l}_{lj}.
$$
归纳得全部异胞的平方根上界及本胞的误差界。并有 $\langle Z\rangle\le C^{\#\text{格胞}}$，依次读下一对即可。

全部背景放完以后，单次的新一对在本胞的原值正是 $m_x$。按[中心化 (1)](center.md#指数小的乘积估计)，若 $I$ 是单次格胞，$J$ 是双次格胞，则乘积期望的绝对值至多
$$
               (C\epsilon)^{|I|} C^{|J|}
                                           \prod_{j\in J}D_j^2 .
$$
这里多计的 $D_j^2$ 来自 (5)。每个双次格胞按 $\nu_x\nu_y$ 求和，$2\rho<3$ 使其费用有界。展开每个子表的平方平均，在同一格胞读两次的比例为 $1/|E_a|$，否则得两枚单次。于是有 (1) 的第一、三式。

对于第二式，$B_i$ 本身是一对体积磁窗，$m_x$ 非负有界。无需任何背景，在同一胞取两次时当作两个槽。普通响应有界，异胞仍满足 (7)，以本胞均值为减项直接用[中心化 (1)](center.md#指数小的乘积估计)即可。
