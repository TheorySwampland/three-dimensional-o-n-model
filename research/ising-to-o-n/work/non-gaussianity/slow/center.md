# 每组一对的中心化乘积

**研究推导，待复核。** 固定有限 $N\ge2$，零场铁磁球面图。沿用[标号根式交换](../reconnect/exchange.md)的平面变量 $z$。下式允许已有任意多对平衡背景腿，新增的一对各只取一次。它把[固定第一对](../replica/anchor.md)以后所需的组距从组数的高次幂改为小的固定行和。这里不要求本组两腿的高阶近高斯性。

## 指数小的乘积估计

取任意固定背景 $Z$，由相同数目的正负标签组成，每腿可用独立的非负窗，$\langle Z\rangle>0$。记 $\mathcal L(H)=\langle ZH\rangle/\langle Z\rangle$。这只是线性泛函。再放 $k$ 个槽，每槽有 $u_i=z_{P_i},v_i=\bar z_{Q_i}$，$P_i,Q_i$ 也是非负窗。记 $G_{ij}=\mathcal L(u_i v_j)$。将槽划为单槽组和至多含 $D$ 个槽的其它组，$I$ 为单槽指标集，$J$ 为其余指标。给定实数 $m_i$。设
$$
 \begin{aligned}
      & |m_i|,\ G_{ij}\le C_0,\qquad
             |G_{ii}-m_i|\le\delta \quad(i\in I),\\
      &\max_i\sum_{j\text{ 与 }i\text{ 异组}}
              \left(\sqrt{G_{ij}}+\sqrt{G_{ji}}\right)\le\delta,
                       \qquad 0<\delta<1 .
 \end{aligned}
$$
则 $C$ 只依赖 $D,C_0$，且
$$
    \boxed{\quad
       \left|\mathcal L\left(\prod_{i=1}^k (u_i v_i-m_i)\right)\right|
                  \le (C\delta)^{|I|} C^{|J|}.
          \quad}                                                     \tag{1}
$$
允许一组中有若干槽不作中心化，只须把相应的 $m_i$ 置零并将整组归入 $J$。

## 先截去重复项

给定 $q\in[0,1]^k$，写
$$
        F(p)=\mathcal L\left(\prod_i(1+p_i u_i)
                                     e^{\sum_j q_j v_j}\right).
$$
因总荷配平，$F$ 为有限多项式，$F(0)=1$。它是 $p$ 的实稳定多仿式。确实在[全体标号的多仿式](../reconnect/exchange.md#全体标号的齐次多仿式)中先固定背景，给每枚 $v_j$ 放 $L$ 枚相同的负标签，将其变量专门化为 $L/q_j$ 并除以该数，$q_j=0$ 按极限处理。逐系数取 $L\to\infty$ 即可。

置 $a_i=\partial_i F(0)=\sum_j G_{ij}q_j$。对 $i\ne h$，在同一背景上使用[四标签三角](../../large-charge/labelexchange.md#三角不等式)，得
$$
 \begin{aligned}
     0\le K_{ih}
       &:=a_i a_h-\partial_i\partial_h F(0)\\
       &\le \left(\sum_j q_j\sqrt{G_{ij}G_{hj}}\right)^2 .
 \end{aligned}                                                       \tag{2}
$$
左边由实稳定性。右边只须用
$\mathcal L(u_i u_h v_j v_l)\ge
(\sqrt{G_{ij}G_{hl}}-\sqrt{G_{il}G_{hj}})^2$，按 $q_jq_l/2$ 求和。窗版的不等式可先在各标签上作非负代换。令 $A$ 的各项为 $\sqrt{G_{ij}}$，其行、列和均为 $O(1)$，去掉本组后均为 $O(\delta)$。由 (2)，异组的 $\sqrt K$ 行和至多 $C\delta$，只要将 $A A^{\mathsf T}$ 展开，乘积至少一步异组。特别 $i\in I$ 时
$$
           |a_i-m_i q_i|\le C\delta,\qquad
           \sum_{h\ne i} K_{ih}\le C\delta^2 .
$$
对 $i\in J$ 两项亦均有固定上界。

## 用实根读最高项

同时令
$$
 P(p)=\prod_i(1-m_i q_i p_i)\,
      F\left(\left(\frac{p_i}{1-m_i q_i p_i}\right)_i\right)
   =\mathcal L\left(\prod_i[1+p_i(u_i-m_iq_i)]
                                      e^{\sum_j q_jv_j}\right).
$$
每个分式线性变换保持开上半平面。故 $P$ 仍是多仿实稳定式，常数项一。对不同指标，$-\partial_i\partial_h\log P(0)=K_{ih}$，而对角是 $(a_i-m_iq_i)^2$。取 $w_i=\delta^{-1}$ 于 $I$，$w_i=1$ 于 $J$。则
$$
        P(tw)=\prod_{l=1}^k(1+t\lambda_l),\qquad \lambda_l\in\mathbb R,
 \qquad
       \sum_l \lambda_l^2
         =\sum_i w_i^2(a_i-m_iq_i)^2+
                       \sum_{i\ne h}w_i w_h K_{ih}\le C k .
$$
次数不足补零。最后的异组项只需逐行使用上节估计，$J$ 内各组至多 $D$ 枚。几何平均给
$$
               |[p_1\cdots p_k]P(p)|\le C^k\delta^{|I|}.
$$
左端取绝对值以前是 $q$ 的 $k$ 次齐次式。取 $q_1\cdots q_k$ 的系数时可以在 $\{0,1\}^k$ 作差分，至多再付 $2^k$。每次选 $-m_iq_i$ 已用去相应负源，故所得系数恰为 (1) 左端取绝对值前的值。

只要背景和响应有相应极限，上述结论逐个有限表传到热力学极限。该估计不允许在已固定的槽中无代价地重复取多对。两次使用同一空间块时可以把两个槽明确放在同一组内，再单独给出其响应上界。
