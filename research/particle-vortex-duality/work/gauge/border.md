# 单位点、稀疏列与指定磁密度的热剂量

**研究推导，待复核。** 固定真实 GG 的共同校准、物理电荷 $e$，实质量平方增量 $t$。写 $c_e=e/(2\pi)$，$J=*F/(2\pi)$，热场 $T$ 取共同加法中心。记
$$
     a_t(B)=A(t,B e_0),\quad h_t=h_*(t),\quad w_t=w_{t+}.
$$
这里 $B>0$ 是单位磁通制的磁密度，$w_t$ 是右侧真空在动能归一化下的零质量谱重。$S_{b,t}(r)$ 是逐点定标的轴向配对，$m_b(t)$ 是其指数率。下文按需要显式区分左右端。

## 指定磁密度的热场

由[实际周期的切态](../convex/slice.md#局部联合律)，记 $\mathcal K_B(t)$ 为指定磁密度 $B e_0$ 的热磁联合切态集。在 $P(t)$ 和 $q_B(t)=P(t)-a_t(B)$ 可微的点，所有 $\nu\in\mathcal K_B(t)$ 及所有积分一的非负光滑紧支窗 $\phi$ 都给出同一数
$$
       \theta_t(B)=\frac{\mathbb E_{t,0} T(\phi)-\nu[T(\phi)]}{2e}
                 = q_B'(t)-P'(t)\ \ge0 .
$$
两份压强均有限凸，其差局部绝对连续，且[质量序](../convex/constant.md#结论)给 $a_t(B)$ 随 $t$ 不增。因此对任意 $s\in\mathbb R$，有
$$
  \boxed{\begin{aligned}
       \mathcal D_s(B):=\int_s^\infty\theta_t(B)\,dt
                    &= a_s(B)-\frac{B^2}{2c_e^2},\\
       \lim_{B\downarrow0}\frac{\mathcal D_s(B)}B&=h_s,\\
       \lim_{B\downarrow0}\frac{\mathcal D_s(B)}{B^2}
                    &=\frac{w_s^{-1}-1}{2c_e^2}.
  \end{aligned}}                                                     \tag{1}
$$
给定 $B$ 的不可微点不影响积分。第一式用 $B^2/(2c_e^2)\le a_t(B)\le B^2/(2c_e^2 w_t)$ 及 $w_t\to1$，后两式用[稀释的两种读法](../guard/equality.md#结论)和 $a_s'(0+)=h_s$。最后一式允许 $+\infty$。固定 $B$ 时无需增加跳跃项。作为 $s$ 的函数，$h_s$ 是左连续的，因为它等于 $\inf_{B>0}a_s(B)/B$，上半连续且不增。因此在紧支连续测试上，
$$
      B^{-1}\theta_t(B)\,dt \ \longrightarrow\ -d h_t .
                                                                    \tag{2}
$$
在 $w_t>0$ 的开半轴内，$B^{-2}\theta_t(B)\,dt$ 同样趋于 $-d(1/w_t)/(2c_e^2)$。确实尾积分在每个固定紧区间有界，分部积分即可。内层密度连续情形也允许极限有原子。

## 不只比较均值

在任意 $t,B$，包括任一折点，**每个** $\nu\in\mathcal K_B(t)$ 都有
$$
                    T_\nu\preceq T_{t-}.
                                                                    \tag{3}
$$
此处是任意有限组非负光滑紧支热窗上的联合随机序。直接取[全部恒源切态的控制 (1)](../convex/domination.md#结论)中磁通测试为零，因[支撑恒源](../convex/slice.md#局部联合律)可将任一指定周期切态写成该源的切态。按[热斜率例外集](../convex/thin.md#结论)，除去一个 $\mathcal H^{1/2}$ 零集，可同时对全部 $B$ 使用同一份 $\theta_t(B)$，不依赖切态。

特别地在两个压强可微的 $t$，若 $f_i\ge0$，以 $\ell^1$ 距离度量有限向量 $X=(T(f_i))_i$，有精确公式
$$
        W_1(\nu_X,(\mathbb P_t)_X)
                 = 2e\,\theta_t(B)\sum_i\int f_i .
                                                                    \tag{4}
$$
确实对任一 $1$-Lipschitz 函数 $F$，$\sum_i X_i\pm F(X)$ 都逐坐标不减，用 (3) 即得上界，取线性函数达到它。这样 (1) 也同时计量一组局部热窗的整个分布。这里没有比较磁场的 Wasserstein 距离。若取折点，用左边真空及 $\theta=r_\nu-P'_-(t)$ 代替即可，$r_\nu$ 为所选切态的负热密度均值除以 $2e$。

## 同一份稀疏阵列的两次极限

取[错时后选出的点列 (1)](release.md#总松弛量)，单列荷固定 $b=1$，列数 $k_n\to\infty$，传播时间 $r_n$ 及下端表 $\mathcal X_n$ 不依赖质量。任给固定 $R>0$，写
$$
  \lambda_{n,R}=\frac1{k_n R}\,d_t\log S_{\mathcal X_n,t+}(R).
$$
这是非负测度。按[有限热盒读取](scale.md#两次极限保留折点)，将其中一个点对换为整份点表，得到在任一基线 $a$ 的连续真空上
$$
 \lambda_{n,R}=
   \lim_{L\to\infty}
      \frac{\mathbb E_{0}^{(t,L)}T(\mathbf1_{Q_L})
           -\mathbb E_{\mathcal X_n,R}^{(t,L)}T(\mathbf1_{Q_L})}
                                   {2e k_n R}\,dt .
$$
两份都以 $(t-a)\mathbf1_{Q_L}$ 改质量，再各自归一。每次耗尽先固定 $n,R$，故[固定点表耗尽](fill.md#中性点组)足够。极限按紧支连续测试理解。则
$$
 \boxed{\quad
     \lim_n\lambda_{n,r_n}=-d m_1,\qquad
     \lim_n\lim_{R\to\infty}\lambda_{n,R}=-d h_t
                          =\lim_{B\downarrow0}B^{-1}\theta_t(B)\,dt .
           \quad}                                                   \tag{5}
$$
第一式由所引选列的第一行。第二式逐张表的指数率为 $m_{k_n}(t)$，再除以 $k_n$ 读[大荷宽度](../current/width.md#结论)。各次极限都是不减原函数逐点收敛，紧段有界变差，故可取测度极限。没有比较 (5) 中两份极限测度的序。

对任何 $s<v$，起点 $a<s$，还可把各个 $L$ 有限时的剂量在 $[s,v]$ 上积分，然后按相同次序取极限。结果分别为
$$
                  m_1(s-)-m_1(v-),\qquad h_s-h_v ,
$$
因为耗尽给左侧律。按[有序门槛](../match/phase.md#点荷的有序判据)取 $v$ 在单位点有序开半轴，这两个差就分别是 $m_1(s-)$ 及 $h_s$。若起点 $a>v$，相应改为固定距离先取右侧律，结果分别为 $m_1(s+)$ 及 $h_s$。这里 $m_1(s+)$ [未必已知等于](escape.md#两个不同的右极限) $\lim_{t\downarrow s}m_1(t-)$。

## 两条相界比较

记 $t_{\rm M},t_{\rm C}$ 为[恒源平台变零及 Maxwell 留数变正的门槛](../guard/physical.md#零源与去格距交换的判据)，$t_{1,0},t_{1,\rm ord}$ 为[单位点零隙与有序门槛](escape.md#两个不同的右极限)。则
$$
         t_{\rm M}\ \le\ \min(t_{1,0},t_{\rm C})
           \ \le\ \max(t_{1,0},t_{\rm C})\ \le\ t_{1,\rm ord}.
                                                                    \tag{6}
$$
用 $h_t\le m_1(t\pm)$、(1) 及[单位点有序给正留数](../match/phase.md#点荷的有序判据)即可。按[校准质量窗](../mass/corridor.md#结论)，四数都在 $[t_e^\diamond-A_-e^4,t_e^\diamond+A_+ e^4]$。目前 (6) 没有给中间两数的次序。

若 $t_{\rm M}<s<t_{1,0}$，则 (5) 中**同一批列**的前一种总剂量在 $[s,v]$ 上严格正，后一种趋零，且 (1) 给 $\mathcal D_s(B)=o(B)$。进一步若 $s>t_{\rm C}$，则 $\mathcal D_s(B)\sim (w_s^{-1}-1)B^2/(2c_e^2)$，系数有限严格正，见[有限质量留数上界](../current/coulomb.md#结论)。反之若 $t_{1,0}<s<t_{\rm C}$，则两种总剂量都为零，但 $\mathcal D_s(B)/B^2\to\infty$。端点处始终按 (1) 及先读有限表的约定，不按这些开区间的推论。

一个充分条件是存在 $\gamma>0$，使同一批列在 $[s,v]$ 的第二种极限总剂量至少为第一种的 $\gamma$ 倍。这样 $m_1(s-)>0$ 就有 $h_s>0$，常数可依赖 $s$。若只在所有 $s>t_{\rm C}$ 或该开半轴上稠密的一组 $s$ 能证此条件，仍能得到 $t_{1,0}\le t_{\rm C}$。不能将该条件换成任意有限表上的单独正性，因为每个固定 $R,n$ 的[局部剂量本来就严格正](dose.md#结论)，而这里要除以总时间和点数。另一条只需两列、但提高点荷的检验是[方差级数 (6)](release.md#只用两列的检验)。
