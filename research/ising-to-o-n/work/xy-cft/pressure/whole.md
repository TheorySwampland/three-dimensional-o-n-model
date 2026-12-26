# 整圈真实外角下虚部的条件绝对平均

**研究推导，待复核。** 取任意有限自由零场铁磁 XY 图，顶点分为内部 $V$ 和外部 $E$。允许 $E$ 带任意非负内部键。记 $X_i=\cos\theta_i,\ Y_i=\sin\theta_i,\ z_i=X_i+\mathrm iY_i$，$d_i=X_i^2$。全外角资料记为 $\mathcal F_E$，只给出外部平方振幅时记 $\mathcal D_E=\sigma(d_j:j\in E)$。用 $+$ 表把全部外部固定为 $X$ 正向的图，写
$$
      m_i=E_+ X_i,\qquad P(A)=E_+X_A,\qquad
      G_{ij}=E_+ z_i\bar z_j,\qquad M_{ij}=E_+ z_i z_j,
$$
$X_A$ 表按内部标号表作积，$Y_B$ 类似。两张表都允许重合。这里的 $\mathcal D_E$ 包含外部每枚自旋的两色绝对值。外部符号仍服从真实的条件分布。以下不需要任何半圆假设。

## 混合词与二点

有
$$
 \boxed{\quad
 \mathbb E\left[\left|\mathbb E[X_A Y_B\mid\mathcal F_E]\right|
                         \,\middle|\,\mathcal D_E\right]\le P(A)P(B).
 \quad}                                                            \tag{1}
$$
左侧甚至可以在最内层条件中补上**全部内点平方振幅**。由此
$$
 \boxed{\begin{aligned}
 \mathbb E\!\left[\left|\Im\mathbb E[z_i\bar z_j\mid\mathcal F_E]\right|
                                  \,\middle|\,\mathcal D_E\right]
           &\le 2m_i m_j,\\
 \mathbb E\!\left[\left|G_{ij}-\mathbb E[z_i\bar z_j\mid\mathcal F_E]\right|
                                  \,\middle|\,\mathcal D_E\right]
           &\le 2M_{ij}+2m_i m_j\le4m_i m_j .
 \end{aligned}}                                                      \tag{2}
$$
第二式利用[只取外部第一色时的实部 (4)](../risk/axis.md#磁词亏损)。事实上全外角条件下中性二点实部总不超过 $G_{ij}$，故先对第一色记录平均时实部的绝对差不损失。换成一张中性高阶词时，实部仍按该文 (3) 先付同号二荷，虚部逐项用 (1)，每项两色各有奇数腿。与[固定闭半圆的逐表界](skew.md)相比，此处对外部符号取了真实的平均，绝对值在平均之前。

## 条件的两个相反偏序

固定任一外部振幅表。记 $a_i=\sqrt{d_i},\ b_i=\sqrt{1-d_i}$。给定全部振幅以后，两组符号是独立的零场 Ising 模型，耦合分别为 $J_{ij}a_i a_j$ 与 $J_{ij}b_i b_j$。把外部符号随后也给出。对第一色条件词的模，按[符号的绝对值比较](../risk/half.md#一个投影的全部磁矩)放到全部外号为正，再把外振幅全加到一，得到上界
$$
             F_A(d)=\left(\prod_{i\in A} a_i\right)
              \langle \sigma_A\rangle_{V,Jaa,\;h a},
                 \qquad h_i=\sum_{j\in E} J_{ij}.
$$
第二色上界为 $F_B(1-d)$。这一步逐个外号实现成立。$F_A(d)$ 随内点的 $d$ 递增，$F_B(1-d)$ 递减。

现在只保留外振幅，内振幅的律 $\mu$ 对独立的 $\mathrm{Beta}(1/2,1/2)$ 参考律密度正比于
$$
                 Z_{V\cup E}(a)\,Z_{V\cup E}(b),
$$
其中 $Z_D(c)$ 为耦合 $J_{ij}c_i c_j$ 的零场 Ising 配分。$\mu$ 满足 FKG 格条件，因两份配分对不同内点的对数混合偏导非负，见[振幅单调差](../../os/vector/cluster.md#振幅单调差与正链权)。因此
$$
          \int F_A(d) F_B(1-d)\,d\mu
             \le \int F_A(d)\,d\mu\;\int F_B(1-d)\,d\mu .
$$

为上估第一因子，比较外角全钉 $X$ 正向时的内振幅律。对 $\mu$ 的密度比正比于
$$
         \frac{Z_{V}(a;h a)}{Z_{V\cup E}(a)}
               \frac{Z_{V}(b)}{Z_{V\cup E}(b)} .
$$
两份均随内点的 $d$ 递增。第一份先在第一色 Ising 中把外号都钉正，再把所有外振幅提到一。每个内点幅度 $a_i$ 的对数配分导数为邻边项之和，各边的符号矩及外幅度都只会增加，由 Griffiths 比较，钉扎可由增场至无穷取得。第二份则是第二色删去跨边，点 $b_i$ 的对数配分导数只会减小，而 $b_i$ 随 $d_i$ 下降。由 $\mu$ 的正关联，第一因子至多为 $P(A)$。第二因子改取全钉 $Y$ 正向后用同一比较，至多为 $P(B)$。对零振幅按连续性处理。故 (1) 成立，包括补给内振幅的版本。

所有操作保留给定的外振幅。对仅取一部分外振幅或由它们生成的随机记录，再作条件平均即可。若固定有限 $V$ 后沿有限自由图取零场极限，可先对外部有限资料应用条件 Jensen，按有界柱函数测试积分不等式，再用递增鞅恢复完整外部。此时结论按真实外部平方振幅几乎处处成立。
