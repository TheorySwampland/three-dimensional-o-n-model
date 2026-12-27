# 有号报告的虚方向可以凸化

**研究推导，待复核。** 取[共同零集](divisor.md#每份报告的管)及[可见根的响应](residue.md#多重根的梯度)的三维最近邻零场模型、取态、W、宽二荷纪录与共同子列。此处给出整个函数的直接论证，同时处理多重根和只在凸化以后才出现的方向。

## 凸管

在闭盒 $D$ 的连续实向量场空间，令
$$
           \mathscr D=\bigcup_{\mathcal Q}P_{\mathcal Q}\mathscr C,
              \qquad \mathscr H=\operatorname{conv}\mathscr D .
$$
$\mathscr C$ 是严格未来锥。$\mathscr D$ 是开锥，且道路连通，因为 $P_{t\mathcal Q}b$ 从原锥的 $b$ 连到 $P_{\mathcal Q}b$。$\mathscr H$ 也是开锥。则
$$
        \boxed{\quad
          \Phi(a+\mathrm i h)\ne0
                     \qquad(a\text{ 实},\ h\in\mathscr H).
           \quad}                                                   \tag{1}
$$
若需要极限方向，可在每个严格点上作逼近；这里没有断言任一边界方向本身仍给无零点性。

设 $h=\sum_{j=1}^p t_j h_j$，$h_j\in\mathscr D$，$t_j>0$，$\sum t_j=1$。在 $\mathscr D$ 内从同一个基点用折线分别接到各 $h_j$，可由道路的紧性及开性做到。所有折线及 $a$ 在同一个有限维实空间中。构造圆周上的连续实向量场 $b(\theta)$，沿每条折线从基点到 $h_j$，停留，再原路返回。全部过渡共用圆周比例 $\epsilon$，各停留段占 $(1-\epsilon)t_j$。圆周平均为 $h+O(\epsilon)$。乘一份支在第一段停留区中的连续实截断，平均值一、上界只依赖 $t_1$，用它把这份误差扣回。$\epsilon$ 充分小时整个圆周仍在 $\mathscr D$ 内，并能在其中连续缩回基点。确实先按线性插值撤去扣除，再把每段往返沿原折线缩短。

可用三角多项式一致逼近 $b$，保持实性及平均值 $h$，且其值仍在 $\mathscr D$ 中并能在那里缩回基点。在有限维坐标上取全纯多项式圆盘 $Z$，边界虚部就是该三角多项式，$Z(0)=a+\mathrm i h$。例如对正频 Fourier 系数乘 $2\mathrm i$，常数项取指定中心。在边界可先把实部连续缩到 $a$，再用上述虚部的缩回，全程 $\Phi$ 都非零，因[每份报告的管 (3)](divisor.md#每份报告的管)。故 $\Phi\circ Z$ 在边界的绕数为零，用辩值原理得 (1)。此证明不要求不同报告的四次修正相同。

## 凸管中的负幂和

在 $\mathscr H$ 内取 $f$，记 $P(z)=\Phi(zf)$，其根表 $\lambda$ 按重数计，全部实且非零。在有界 $f$ 上，$\log|P(z)|\le C(1+|z|^4)$，见[初始整个函数](divisor.md#初始极限)。有
$$
          \sum_\lambda |\lambda|^{-4}\le C',\qquad
     C_{2l}(f;f)=\sum_\lambda \lambda^{-2l}\qquad(l\ge3),             \tag{2}
$$
$C_{2l}$ 如[单腿响应](residue.md#只移动一条腿)。这一步不预设 $f$ 能直接用一份报告得到。

取 $R>1$ 使圆周没有根。在圆盘中除掉每个内部实根对应的 Blaschke 因子，再将余下无零点函数的对数按实部在边界上的 Fourier 系数展开。对 $m\ge1$ 有
$$
       [z^m]\log P(z)
       =\frac1{\pi R^m}\int_0^{2\pi}
                 \log|P(Re^{\mathrm i\theta})| e^{-\mathrm i m\theta}
                                                        d\theta
         -\frac1m\sum_{|\lambda|<R}
                   \big(\lambda^{-m}-\lambda^m/R^{2m}\big).
$$
因 $P(0)=1$，Jensen 公式使 $\log|P|$ 的圆周积分非负，绝对积分至多为正部积分的两倍，故积分项为 $O(R^{4-m})$。令 $m=4$，所求和式非负且随 $R$ 增大，立得第一项。$m=2l\ge6$ 再送 $R\to\infty$ 得第二项。

## 每枚实根的运动

给 $h\in\mathscr H$，令 $f_s=f+s h$，$s$ 在原点附近的一个小闭区间中。可取常数 $0<c<C$ 使
$$
            h-c f_s\in\mathscr H,\qquad C f_s-h\in\mathscr H .
$$
在 $\Phi$ 的实零点 $\lambda f_s$ 处，记有限维限制的首个非零齐次式为 $B$。如[多重根的梯度](residue.md#多重根的梯度)，(1) 使 $B$ 无零点的管包含同一凸管，$B(f_s)\ne0$，该式次数恰为根重数 $m$。于是 $B(x f_s+h)$ 关于 $x$ 的全部根都在 $[-C,-c]$ 中。确实代入 $h-c f_s$ 或 $C f_s-h$，用从 $f_s$ 开始沿凸锥内直线移动时，实根不能穿过零即可。

在 $s$ 再增加一个小量 $t$。以 $(\lambda+t z)f_{s+t}$ 为自变量展开，在 $z$ 紧集上有
$$
            t^{-m}\Phi((\lambda+t z)f_{s+t})
                             \longrightarrow B(z f_s+\lambda h).
$$
所以重根分出的 $m$ 个根都有一阶展开
$\lambda(1-t c_i+o(t))$，其中 $-c_i$ 为 $B(x f_s+h)$ 的根。这里按一侧分别排序即可，结论只用根群收敛。且
$$
                c\le c_i\le C,\qquad
       \sum_i c_i=m r_\lambda(h),\qquad
       r_\lambda(h)=\frac{\partial_h B(f_s)}{m B(f_s)} .
$$

把正根的倒数按降序记为 $\tau_i(s)$，不足补零。它们连续，因为任何固定的正门槛以上只需在有界根区用 Hurwitz 计数，原点附近一致没有根。每个 $\tau_i>0$ 的区间上 $\log\tau_i$ 的左右导数均在 $[c,C]$。由一侧导数的中值不等式，
$$
       e^{c t}\tau_i(s)\le \tau_i(s+t)
                            \le e^{C t}\tau_i(s)\qquad(t\ge0).
                                                                    \tag{3}
$$
为见该不等式，可先把上界常数增加任意小正数，减去相应线性函数；若区间末值比初值大，则最小值在某个非末点取得，与严格负的右导数矛盾。下界相同。正值区间因此不能在有限参数处以零结束或开始，恒零的项也满足 (3)。

## 分别凸化两种方向

对 (2) 的第二式沿 $s$ 求导。由 (3) 可对正根逐项通过差商，负根由偶性处理。同一重根的全部一侧导数相加与侧别无关，得
$$
        \boxed{\qquad
           C_{2l}(f;h)=\sum_{\lambda\ {\rm 不同根}}
                   m_\lambda\lambda^{-2l}r_\lambda(h)\ge0
               \qquad(f,h\in\mathscr H,\ l\ge3).
          \qquad}                                                   \tag{4}
$$
因此 (4) 的非负性也适用于 $f,h$ 分别在 $\mathscr H$ 的闭包中。若有一枚可见根，(4) 在开锥中严格为正。对 $l=2$，根和本身仍能求同样的导数，但 (2) 的积分项不再自动消失。故没有把该结论推广到整个四阶余量。
