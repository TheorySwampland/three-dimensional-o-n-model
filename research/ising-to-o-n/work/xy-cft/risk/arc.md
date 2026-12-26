# 闭半圆外场的中性差只付路径配分比的对数

**格点推导，待复核。** 采用[任意外角的径向输运](../../lee/phase/exterior.md)和[两端反向比较](../charge/antipode.md)。有限铁磁 XY 图的外点角 $a_b$ 全在同一闭半圆。$G_{xy}$ 表外点全部对齐时的点积均值，$m_x$ 是此时的磁化，$g_{xy}$ 是所给外角时的点积均值。下列估计允许强度任意的外场边，一点可接多个方向。若外角在长度 $\phi<\pi$ 的一段中，则
$$
 \boxed{\qquad
       0\le G_{xy}-g_{xy}
               \le \left(2+\log\sec(\phi/2)\right)m_xm_y .
          \qquad}                                                  \tag{1}
$$
当 $\phi\le\pi/2$，常数可取二。若只有两类外角，以 $T$ 表两类在对齐时的相对角曲率，则对**所有**角距包括 $\pi$，
$$
 \boxed{\qquad
      0\le G_{xy}-g_{xy}\le C\log(2+T)\,m_xm_y .
         \qquad}                                                   \tag{2}
$$
两端之间的直接键若有，可先删去，不影响内部测量，也不会增大所用曲率。

## 负点积

将闭半圆转到 $[0,\pi]$。记 $z_i=e^{\mathrm i\theta_i}$，在外角模型下令
$$
          A=E z_i,\qquad B=E\bar z_j,\qquad C=E z_i\bar z_j .
$$
则有
$$
   |C-AB|-\Re(C-AB)
                      \le 2(\Im A)(-\Im B),\qquad
                 g_{ij}=\Re C\ge(\Re A)(\Re B).                     \tag{3}
$$
确实，二元多项式
$$
              E[(z_i+u)(1+v\bar z_j)]=A+u+v C+uv B
$$
在 $\Im u,\Im v>0$ 不为零。先把外角取在开半圆内。在内部有向角变量 $z_k$ 中，每条有向边因子 $e^{c z_k/z_l}$ 用 $(1+c z_k/(n z_l))^n$ 逼近，清分母后给 $(z_l+c z_k/n)^n$。外点取 $z_b=e^{\mathrm i a_b}$，两向按同一规则。插入的两项清分母后给 $z_i+u,z_j+v$。各因子在相应上半平面非零。对内部变量作角积分只需提取某个固定次数，仍稳定或恒零，由逐变量求导与实值特化即得。有限图上一致收敛至上述未归一多项式，$u$ 的系数为原来严格正的配分，故 Hurwitz 给非零，外角碰到端点时再用一次。此论证也容许 $i=j$。

由实值特化或取最高次，$\Im A\ge0$、$\Im B\le0$。考虑
$$
                \frac{A+v C}{1+v B}
                    = A+(C-AB)\frac{v}{1+v B}.
$$
此式在 $\Im v>0$ 不能有负虚部，否则选 $u$ 为它的负值。在 $b=-\Im B>0$ 时，$v/(1+v B)$ 遍历中心 $\mathrm i/(2b)$、半径 $1/(2b)$ 的圆盘。取虚部的下确界得 (3) 第一式。若 $b=0$，相同的像是上半平面，迫使 $C-AB$ 实且非负。第二式由 $|w|-\Re w\ge-2\Re w$ 得到。

按[任意外角的一阶比较](../../continuity/order.md#正边界的极端性与四单位电荷)，$|A|\le m_i,|B|\le m_j$，因此
$$
                         g_{ij}\ge-m_i m_j .                        \tag{4}
$$
若 $\phi\le\pi/2$，可令外点都在第一象限，按 (3) 的单点半平面结论分别取两条轴，$\Re A,\Re B$ 均非负。于是 $g_{ij}\ge0$。这些结论在任何逐点削弱后仍成立。

## 对齐路径的尾概率

沿[正路径](../../lee/phase/exterior.md#同一条前缀的两种权)，当前顶点 $i$，当前削弱向量 $p$，以 $p^r$ 表将 $p_i$ 再乘 $0\le r\le1$。把 $p$ 写入自变量时，$m_i(p)$ 为未乘 $p_i$ 的单位角磁化。设 $Z_+(p),Z_\eta(p)$ 为对齐与实际外角的配分，
$$
               \ell_i(r)=\partial_r
                       \log[Z_+(p^r)/Z_\eta(p^r)]\ge0 .
$$
从 $x$ 出发到首次抵达外部，以对齐模型的正路径权 $W_0^x$ 归一成 $\Pi_x=W_0^x/m_x$。若 $m_x=0$，该点所在分支不连外部，结论直接成立。记最终削弱向量为 $p_*$，置
$$
               L=\frac{Z_\eta(p_*)/Z_\eta(\mathbf1)}
                         {Z_+(p_*)/Z_+(\mathbf1)}\ge1 .
$$
则闭半圆上有
$$
              0\le G_{xy}-g_{xy}
                   \le m_xm_y\left(2+E_{\Pi_x}\log L\right).
                                                                    \tag{5}
$$

在引文的径向公式 (2) 中取 $\alpha=0$。首次抵达外点的剩余差由 $2m_y$ 上盖，未停前缀的额外费用按 (4) 至多为
$$
        m_y\int_0^1 r\,\frac{Z_+(p^r)}{Z_+(p)}
                          \ell_i(r)m_i(p^r)\,dr .
                                                                    \tag{6}
$$
这里 $m_y(p^r)\le m_y$ 用铁磁单调性。对齐的单腿径向公式给
$$
      \Pr_{\Pi_x}(r_{\rm next}\le r\mid\text{此前路径})
                    =\frac{r Z_+(p^r)m_i(p^r)}{Z_+(p)m_i(p)} .
$$
事实上对下一跳半径 $a\in[0,r]$ 求和，所有剩余路径的总权按其起点为 $m_j(p^a)$，到达外部时为一。故分子正是把 $\partial_a(a Z_+(p^a)m_i(p^a))$ 从零积到 $r$。于是 (6) 等于
$$
        m_y m_i(p)\,E_{\Pi_x}
                \left[\int_{r_{\rm next}}^1\ell_i(r)\,dr
                                  \ \middle|\ \text{此前路径}\right] .
$$
乘回此前路径权再求和，$m_i(p)$ 就是前缀的剩余质量，每步的积分望远镜相加为 $\log L$。有限图的径向展开余项消失由原来的阶乘估计保证，所有上盖也可直接用非负求和。得到 (5)。若 $g_{ij}\ge0$ 在全部削弱中成立，(6) 可以完全删去。

## 开半圆和精确反向

按[终点的投影](../charge/cone.md#用路径终点的投影)，
$$
               E_{\Pi_x}L=\frac{\int dW_1^x}{m_x}
                              \le\sec(\phi/2)
$$
在开半圆中成立。由 Jensen 得 (1)。只有两角时，取 $\phi'=\min(\phi,\pi-(1+T)^{-1})$。按[全部削弱历史上的角比较](../charge/antipode.md#全部削弱历史上的角比较)，每个 $p$ 均有 $|\partial_\phi\log Z_\phi(p)|\le\pi T$。沿同一份对齐路径，比较 $p_*$ 和 $\mathbf1$ 的两项得
$$
                 \log L_\phi\le \log L_{\phi'}+2\pi ,
        \qquad E_{\Pi_x}\log L_{\phi}
                             \le 2\pi+\log[\pi(1+T)] .
$$
这证明 (2)。整个论证不用普通边的温度导数界，也不要求外角处的后验协方差受零场比较。

## 对反向端角的真实报告

在[两端角的报告熵](../charge/antipode.md)的其余输入下，沿曲率无界纪录重新计算其一次迹。记 $a_r,\delta,\Lambda_d(r)$ 等如彼处。由 (2)，每对 $i,j$ 有
$$
             0\le G_{ij}-g_{ij}
                       \le C a_r^2 T^{1-\delta}\log(2+T).
$$
故不需要再用全格二点截断这个差，对 $d=2,3$ 都可将一次迹中的场费取为 $T^{1-\delta}\log(2+T)$。求和只用参考核的非负性和行和。特别地，对 $d=2$，原来任意 $\delta_2<2\delta/3$ 的上界现在可取到**任意 $\delta_2<\delta$**。四步卷积的那一项未变。
