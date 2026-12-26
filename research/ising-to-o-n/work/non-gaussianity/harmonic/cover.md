# 剂量覆盖区的树上严格余量

**研究推导，待复核。** 本页给[树上的严格余量](reserve.md#保留严格余量)一个与点数无关的版本。除沿边的增量外，必须使用合并时的一项余量。只轮换整棵树的根再对所有根平均，会损失点数。

## 结论

取[树的乘积权](reserve.md#剂量与乘积权)和相同记号，$m_*>0$。假定树的度至多固定 $\Delta$，边强在 $[j_0,N/\sqrt{15}]$ 内，$j_0>0$。固定 $\delta\in(0,1]$，非负整数 $r$。令 $\mathcal C$ 为距 $\{i:m_i\ge\delta m_*\}$ 至多 $r$ 的点集。对一切实列 $x,f$ 有
$$
 \boxed{\quad
 V_\omega(f,f)\ge 2 f^\top x - V^{-1}(x,x)
            -\sum_i \left(m_i+\frac{28 s_i}{129\alpha}\right)x_i^2
                        +c\,m_*\sum_{i\in\mathcal C}x_i^2 .
       \quad}                                                       \tag{1}
$$
$c>0$ 只依赖 $N,\Delta,j_0,r,\delta$。

## 补回三项

任取并固定一根 $o$。令 $n_i,\xi_i,\zeta_i$ 表点 $i$ 合并完的输入，$k_i,\xi'_i,\zeta'_i$ 表送给父点的输出。记 $d_i=\mathbb E[n_i/(\alpha+n_i)]$。在[逐边配方的证明](tree.md#抽去方差以前的二次式)和[输入数的方差损失](reserve.md#输入数的方差损失)中，除 $B_o(x)$ 外仍可保留以下三项。

* 对 $i\ne o$，$n_i=0$ 时有 $I_0=r_i e_i^2$，$r_i=(1-b_i^2)/\alpha\ge\rho/\alpha$。因此该文 (6) 中的 $e_i^2/[5(\alpha+n_i)]$ 在此事件可以保留，给出
  $$
     \frac1{5\alpha}\mathbb E\left[
          \mathbf1_{\{n_i=0\}}
             \left(\xi_i-\frac{x_i-b_i x_{p(i)}}{r_i}\right)^2\right].
                                                                    \tag{2}
  $$
* 在根处，最终配方的差和汇合的方差是
  $$
        \mathbb E\frac{(\xi_o-(\alpha+n_o)x_o)^2}{\alpha+n_o}
                           +\frac\tau\alpha\operatorname{Var}\xi_o .
  $$
  将首项系数减至 $A=28/45$，使用同一个带损失的输入下界。损失 $28s_o x_o^2/(129\alpha)$ 已列在 (1)，余下至少 $c_0d_o x_o^2$。
* 在每点合并时保留 $\widetilde B$ 超过各份之和的差。由其定义，每条子边都有一项
  $$
      \mathbb E\left[\zeta'_i
               \left(\frac1{\alpha+k_i}-\frac1{\alpha+n_{p(i)}}\right)\right].
                                                                    \tag{3}
  $$
  按[计数传递 (3)](../nullcone/prune.md#递推)，各 $\zeta_i,\zeta'_i$ 非负。在 $n_i=0$ 时必有 $k_i=0$，且有
  $$
             \zeta'_i=b_i b_1^{(i)}\zeta_i+
                               b_i(b_i-b_1^{(i)})\xi_i^2
                       \ge c_1(\zeta_i+\xi_i^2)
  $$
  其中 $b_1^{(i)}$ 为该边高两维的单球均值。因 $j_0>0$，两个系数均有统一正底。

记这些项与 $B_o(x)$ 的和为 $\mathcal E$，每一项记在相应的点或边上。它至少控制 $c_2\sum_i d_i x_i^2$。

## 从最近的共同祖先向下

由[沿父边的均值估计](reserve.md#保留严格余量)，存在统一的 $c_3\in(0,1)$ 使
$$
       d_i\ge c_3\min(1,m_i),\qquad
                             d_{p(i)}\ge c_3 d_i .
$$
因此对每个 $i\in\mathcal C$，在从 $i$ 向上的至多 $r$ 步中能找到一处 $j$ 满足
$d_j\ge c_3^{r+1}\delta m_*$。只须取 $i$ 和一处距离至多 $r$ 的剂量点的最近共同祖先。

写这条向上路径为 $v_0=i,v_1,\ldots,v_l=j$。选 $\eta>0$ 充分小，至多为 $c_3^{r+1}\delta$，且 $(\alpha+1)(r+1)\eta\le1/2$。令 $b$ 是首个满足
$$
                         d_{v_b}\ge 2^{b-r}\eta m_*
$$
的下标。若 $b=0$ 已经控制 $c_4m_* x_i^2$。否则，在 $v_b$ 合并的计数中去掉从 $v_{b-1}$ 送来的一份，记余数为 $N_*$。因为 $k_{v_{b-1}}\le n_{v_{b-1}}$ 且 $u/(\alpha+u)$ 次可加，
$$
  \mathbb E\frac{N_*}{\alpha+N_*}
             \ge d_{v_b}-d_{v_{b-1}}\ge2^{-r}\eta m_* .             \tag{4}
$$

在 $v_1,\ldots,v_{b-1}$ 各自合并时，要求本地数以及除路径以外的子边计数都为零。这一事件独立于 $v_0$ 的全部输入，也独立于 $N_*$。其概率至少 $1/2$，由各处
$\Pr(n_{v_a}>0)\le(\alpha+1)d_{v_a}$ 求和即可。若再有 $n_{v_0}=0$，则直至 $v_{b-1}$ 的各输入计数都为零。因此在这些事件上，沿路径保留 $\zeta$ 得
$$
                   \zeta'_{v_{b-1}}\ge c_5\sum_{a<b}\xi_{v_a}^2 .
$$
利用 $N_*$ 的独立性，(3) 在最后一条边的项由 (4) 至少支付 $c_6m_*$ 乘上述事件上 $\sum_{a<b}\xi_{v_a}^2$ 的积分。再合用各边 (2)，得到
$$
        \mathcal E_{\rm 路径}\ge
                c_7 m_*\sum_{a<b}(x_{v_a}-b_{v_a}x_{v_{a+1}})^2 .
$$
确实上述事件包括 $n_{v_0}=0$ 的交集仍有概率至少 $1/4$，而右边这些差都是确定的。另在 $v_b$ 有 $c_8m_* x_{v_b}^2$。因路径长至多 $r$，这几项合计控制 $c_9 m_* x_i^2$。最后对 $i$ 求和，每一项只会由距离至多 $r$ 的点使用，重数有统一上界，给出 (1)。
