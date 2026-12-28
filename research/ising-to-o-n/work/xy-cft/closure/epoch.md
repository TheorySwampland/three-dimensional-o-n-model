# 低速窗口可比活动倒数长任意固定倍

**原格推导，待复核。** C139 在 [C138](brake.md#结论) 的同一问题中，改用对整段实际速度的求和。设 W 失败，取任意磁聚点 $Q$。沿用 [C137 (1)](hull.md#时间权) 的 $w_i,A_i,r_i,m_i,\beta,\eta,\delta$，取
$$
           s_i=\min(i-a_0+1,b_0-i+1),\qquad
                    J=[a_0,b_0]\cap\mathbb Z .
$$
这里 $s_i$ 只计到访问端的步数，故 $m_i=\min(t_i^\xi,s_i)$。给每个第二种内点记 $a_i=|e_i|$，$\rho=2\gamma$。将 $\epsilon,\theta$ 预取小到除 C138 所用条件以外还满足
$$
       (\rho+\epsilon)(1+\theta)<3(\gamma-\epsilon),\qquad
              \beta\gamma/(\gamma-\epsilon)<\rho .
$$
再将 $\delta$ 取充分小。

## 结论

存在趋于 $Q$ 的第二种内点列 $i$，$d=r_i\to0$，$a=a_i=d^{\gamma+o(1)}$，$a s_i\to\infty$。对每个固定 $C>0$ 有
$$
 \boxed{\begin{aligned}
    \max_{|j-i|\le C/a} w_j&=o(a^2),\qquad
       \sum_{|j-i|\le C/a} w_j=o(a),\\
    \sup_{|j-i|\le C/a}
       \big(|e_j-e_i|+|D_*(t_j)-D_*(t_i)|+
                           |x_j^\sharp-x_i^\sharp|\big)&=o(a),\\
                       r_j&=d^{1+o(1)}\qquad (|j-i|\le C/a).
 \end{aligned}}                                                       \tag{1}
$$
每个这样的 $j$ 都是第二种内点。这里 $x^\sharp$ 取同一 [Ca7](../calibration/common.md#固定坐标) 坐标，$e_j$ 允许按 [C134](matching.md#结论) 每步重选细层。实际轴截断及两端余量在所问整段远大于对数。以下先只求第一行及到两端的余量。

## 正向行给沿途的共同标尺

固定 C134 为各轨道选定的正几何，并让每一份同时满足 [Ac5](../activation/forward.md#要取的坐标) 的损失小于 $\epsilon$。将 [真实正向读数](../extended/scalar.md#结论) 的全纯版本 $\mathfrak r_{+,O}$ 分别除以 $c_{+,O}$ 后沿 $e_O$ 相加，记为 $h_i$。在第二种内点，沿缩邻域的任意列有
$$
                 h_i=e_i+o(a_i),\qquad |h_i|\asymp a_i .          \tag{2}
$$
由 [C137 (5)](hull.md#两种峰)，$a_i=r_i^{\gamma+o(1)}$。按 [C136 (3)](joint.md#按实际幅度归一) 的同一证明和 [Ga12 (2)](../gas/derivative.md#结论) 即得 (2)。也可直接在 [C134 (5)–(6)](matching.md#一份只读真实表的有限方程) 用 $e_i$ 读，二次项为 $o(a_i)$，激发为 $o(a_i)$，投影多项式在一取值趋一，各固定步行之差均为 $o(a_i)$。

对任意有充分深度的 $l\in J$，记
$$
                d_l'=\max\{r_l,m_l^{-1/\delta}\}.
$$
有
$$
                    |h_l|\le C(d_l')^{\gamma-\epsilon} .            \tag{3}
$$
若 $m_l\to\infty$，则在 $d_l'$ 的任意固定倍数对数窗口内，$r_{l+k}\le 2d_l'$。沿用 C137 的共同距离估计和真实速度上盖，在此用 Ac5，再把 $O(w_l)$ 及余量尾吸收。无需 $l$ 是内点。在有共同余量的一段上另有
$$
      |h_l-h_i|\le C \sum_{j\text{ 介于 }l,i}
                             \big(w_j+e^{-c m_j^{1/2}}\big).        \tag{4}
$$
这是直接对全纯行的速度积分。固定几何及 $\nu$、$\xi$ 可以在 $\delta$ 以前选定。

## 对固定倒数长度求和

若取不到所需的第二种内点列，则缩小邻域并提高门槛后，有固定 $B\ge1,\ c_1>0$，使每个满足 $a_i s_i>10(B+2)$ 的第二种内点都满足
$$
                \max_{|j-i|\le B/a_i} w_j\ge c_1 a_i^2 .
                                                                    \tag{5}
$$
确实若否，令 $B$ 逐次增大、$c_1$ 趋零即得所求列。置 $T_i=\lceil(B+1)/a_i\rceil$。在 $|j-i|\le T_i$ 有 $s_j\gtrsim a_i^{-1}$ 且 $t_j\gtrsim a_i^{-1}$，故 $m_j\gtrsim a_i^{-\xi}$。所有指数尾在整个区间的和皆可小于 $a_i$ 的任意预定幂。

我们断言
$$
                          \sum_{|j-i|\le T_i} w_j\ge c_2 a_i       \tag{6}
$$
某个 $c_2>0$。记左端为 $W$，最大处 (5) 的时刻为 $j_0$。在其左右各有至少 $1/(2a_i)$ 个位置，可在两侧分别选 $l,r$ 使 $w_l+w_r\le C a_i W$。由[真实对称矩阵方程](../extended/matrix.md#结论)，在两端之间冻结 $D_*(t_{j_0})$，有
$$
 \begin{aligned}
         \sup\|D_*(s)-D_*(t_{j_0})\|&\le C W+o(a_i^3),\\
         \int_{t_l}^{t_r}|V'(s)+D_*(t_{j_0})V(s)|\,ds
                                         &\le C W^2+o(a_i^3).
 \end{aligned}
$$
后一项用速度包络在每份固定步的可比性，$\sum w_j^2\le W^2$。如 [C138 的两向估计](brake.md#由一次较大速度得到一批)，按非负谱从 $l$ 向右、负谱从 $r$ 向左，
$$
           c' a_i^2\le |V(t_{j_0})|
                       \le C(a_i W+ W^2)+o(a_i^3).
$$
故 (6) 成立。关键是积分误差按**速度总量的平方**估计，未用区间长度乘速度最大值的平方。

## 只用附近最先累计的速度

在 (6) 的区间内从 $i$ 向两侧按距离递增选取位置，直到其 $w_j$ 和首次不小于 $q_1 a_i$，取 $0<q_1<c_2$ 足够小。与 $i$ 等距时先取左端。所得一段的和不超过 $C q_1 a_i$，由相邻 $w_j$ 可比，且 $w_i=o(a_i)$。去掉 $w_j<q_2 a_i^2$ 的位置，$q_2$ 充分小使删去的总量不超过 $q_1 a_i/2$。记所余位置为 $J_i^*$，$W_i^*=\sum_{J_i^*}w_j$。于是
$$
             W_i^*\ge q_1 a_i/2,\qquad
           |h_l|\ge a_i/2\quad
                (l\text{ 介于 }i\text{ 和某个 }j\in J_i^*) .       \tag{7}
$$
第二式先用 (2)、(4)，令 $q_1$ 足够小。等价地若只求固定正下盖，可把 $1/2$ 改成任意较小常数。

对本节各第二种内点从 $j\in J_i^*$ 分配给 $i$ 的数额改为
$$
                       b_{ij}=q_0 a_i^4\,w_j/W_i^* .
$$
每个 $j$ 的总支出至多 $C q_0 w_j^2$。确实给 $a_i$ 分二进档 $A/2<a_i\le A$，所用档必有 $A\le C\sqrt{w_j}$。每档 $i$ 只在距 $j$ 至多 $C/A$ 的区间内，每一份数据至多 $C q_0 A^3 w_j$，按 $A$ 求几何和即得。取 $q_0$ 充分小后仍可支付 [C138 (4)](brake.md#分配原函数的增量) 的负项，$\varepsilon_0<q_0/2$。若收取与支出在同一时刻，照常同时记账。

修改切口 $l$ 处原函数的绝对费用至多
$$
                     C(d_l')^{3(\gamma-\epsilon)}.                 \tag{8}
$$
对任何从 $i$ 发生的跨越，(7)、(3) 给 $a_i\le C(d_l')^{\gamma-\epsilon}$。每个二进档中 $|i-l|\le C/A$，各个 $i$ 的总额至多 $q_0 A^4$。求和得 (8)。沿需要这项估计的最坏列，跨越本身给 $m_l\gtrsim a_i^{-\xi}\to\infty$，故不会在实际余量不够处引用 (3)。这份证明允许相距很远的两点有不同的 $r$。

## 短于倒数长度的端部

保留 C138 对第一种内点的原分配。上述第二种分配只漏 $a_i s_i\le10(B+2)$ 的第二种内点。记 $p_i=q_0 a_i^4$ 于这些位置，其余位置置零。于是 $p_i\le C s_i^{-4}$。用确定数列
$$
      z_l=-\sum_{\substack{i\ge l\\i\text{ 在左半段}}}p_i
                    +\sum_{\substack{i<l\\i\text{ 在右半段}}}p_i ,
$$
这里左右按 $J$ 的中点分，$z_l$ 与实零层参照参数无关。有 $z_{l+1}-z_l=p_l$，$|z_l|\le C s_l^{-3}$。

设 $\mathcal E_l'$ 为 [C138](brake.md#分配原函数的增量) 按当前两种分配改过的原函数，$\mathcal E_l''=\mathcal E_l'+z_l$。用 C138 的 $F_l$ 及其内点定义，则在内点有
$$
 \begin{aligned}
        \mathcal E_{i+1}''-\mathcal E_i''&\ge c F_i^2,\\
            |\mathcal E_i''|+|\mathcal E_{i+1}''|
                              &\le C(F_i^{1+\theta}+s_i^{-3}).
 \end{aligned}                                                       \tag{9}
$$
第二行用 (8) 时 $d_i'=r_i$，$d_{i+1}'\le C r_i$，以及开头选取的 $\theta$。在非内点两端有 $|\mathcal E_i'|+|\mathcal E_{i+1}'|\le C m_i^{-c'/\delta}$，$c'>0$ 不依赖小 $\delta$，由 C138 的原估计及 (8) 的 $d_i'\le C m_i^{-1/\delta}$ 即可。

取 $\phi(x)=\operatorname{sgn}(x)|x|^{\theta/(1+\theta)}$，$H_i=\phi(\mathcal E_i'')$。内点若 $F_i\ge s_i^{-3/(1+\theta)}$，由 (9) 仍有 $H_{i+1}-H_i\ge c F_i$，否则差仍非负。非内点由 $z_{i+1}\ge z_i$ 有
$$
          H_{i+1}-H_i\ge
               -C\big(|\mathcal E_i'|^{\theta/(1+\theta)}
                         +|\mathcal E_{i+1}'|^{\theta/(1+\theta)}\big).
$$
这一步保留了端部修正的单调性，未逐步支付 $s_i^{-3\theta/(1+\theta)}$。故取足够小的 $\delta$ 后，对所有相邻位置有
$$
       |u_i|+F_i\le C(H_{i+1}-H_i)+C m_i^{-P_0}
                                      +C s_i^{-3/(1+\theta)} ,
                           \qquad P_0>2+2/\xi .                    \tag{10}
$$
按 [C138 的首出](brake.md#各内点及两端的长度) 再取两端各 $M$ 个位置中的两枚小 $F$。两端 $H$ 除原上盖外只多 $C M^{-3\theta/(1+\theta)}$，求和余项只多 $C M^{1-3/(1+\theta)}$；均趋零。由同一单射矛盾得 (5) 不成立。至此得到任意固定倍倒数窗口中 (1) 的第一行、$a s_i\to\infty$ 及 $a=d^{\gamma+o(1)}$。

## 恢复整个窗口的活动

固定 $C$，对 $|j-i|\le (C+2)/a$ 的区间，$s_j a\to\infty$，$m_j\gtrsim a^{-\xi}$。由 (1) 首行及 (4) 有 $h_j=h_i+o(a)$。故 (3) 蕴含
$$
                d_j'\ge c a^{1/(\gamma-\epsilon)} .
$$
因 $\xi/\delta$ 可预取大于 $2/(\gamma-\epsilon)$，$m_j^{-1/\delta}$ 远小于此下盖，所以是 $r_j$ 本身有该下盖，且 $m_j\ge C_0 r_j^{-\delta}$。其所配峰 $k(j)$ 距 $j$ 至多 $r_j^{-\delta}=o(1/a)$。若为第一种，按 [C137 (4)](hull.md#两种峰) 有
$$
                   w_{k(j)}\ge c r_j^\beta
                           \ge c' a^{\beta/(\gamma-\epsilon)}
                                      \gg a^2 ,
$$
矛盾。故在所需的稍小区间全是第二种。由 (2) 和 $h_j=h_i+o(a)$ 得 $e_j=e_i+o(a)$，再由 $|e_j|=r_j^{\gamma+o(1)}$ 得 $r_j=d^{1+o(1)}$，均可取最坏列。(1) 中 $D_*$ 和 $x^\sharp$ 的上盖由矩阵速度与点矩速度积分立即得到。
