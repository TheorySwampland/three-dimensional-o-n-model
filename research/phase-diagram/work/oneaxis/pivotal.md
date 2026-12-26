# 方向位移还须命中主动符号双流的桥

**研究推导，待复核。** 在[加权记录的方向次序](logit.md)中保留测试的实际斜率。对每个被命中位置都能多乘一个概率，要求在给定同一张绝对坐标表后，另取的 $X,T$ 符号双流从根 $X_i$ 到 $T_j$ 有一条必经边触及该位置。这个概率内部使用的源只在原来的根上。

## 一张固定的符号图

取零场铁磁 Ising 图，边 $e=pq$ 的耦合记为 $K_e>0$。对 $u\ne v$ 写
$G_{uv}=\langle\sigma_u\sigma_v\rangle>0$。按普通整数流权
$\prod_e K_e^{n_e}/n_e!$ 独立取奇点为 $u,v$ 及无奇点的两份流。令 $\pi_e$ 为下述事件的概率。两份流在 $e$ 上共有一枚副本，且删去它后 $p,q$ 在合并图上断开。则
$$
                \partial_{\log K_e}\log G_{uv}=\pi_e .              \tag{1}
$$
这枚副本必在第一份流中，而且删去后 $u,v$ 断开。事实上无奇点的图中没有桥，合并图上的桥必须将两个奇点分开。

用 $Z_S$ 表奇点集 $S$ 的总权，$0$ 表空集，$P=\{u,v\},E=\{p,q\}$。左侧等于
$$
          K_e\frac{Z_{P\triangle E}Z_0-Z_P Z_E}{Z_P Z_0}.
$$
第一项权和中若 $p,q$ 连通，就在合并编号图上按固定规则选一条路，交换它经过的副本所属流，得到第二项。反向也成立，因为第二项的后一份流已使 $p,q$ 连通。这里对固定合并重数的副本编号后再分色，组合数恰好保留阶乘权。相减只剩不连通部分，给第一份流添一枚 $e$ 即得 (1)。若 $u=v$，按零导数和零桥理解。

## 只对 $M$ 取对数

保留[四张表及其公共均值](cross.md#四种条件读数)。固定 $x_A,a=(i,j)$，$m_a>0$。对给定的绝对坐标，在 $X,T$ 的主动符号图上取上述双流，源为 $X_i,T_j$。写 $\Pi_a^{(1)}(r)$ 为触及第一层顶点 $X_r$ 的桥概率之和，$\Pi_a^{(2)}(r)$ 为触及第二层顶点 $T_r$ 的相同和。给定绝对坐标后，每个和至多为二，因为合并图的桥都在任一条 $u,v$ 简单路上。

由 $M_a=|X_i T_j|G_{X_i,T_j}$ 和 (1)，在[对数比坐标](logit.md#四个转动公式)上有
$$
 \begin{aligned}
    \partial_{u_r}\log M_a&=\tfrac12 y_r^2
                          (\mathbf1_{r=i}+\Pi_a^{(1)}(r)),\\
    \partial_{w_r}\log M_a&=\tfrac12 c_r^2
                          (\mathbf1_{r=j}+\Pi_a^{(2)}(r)).
 \end{aligned}                                                       \tag{2}
$$
因为 $h$ 只读 $x_A$，不随这些方向坐标改变。每条被改的主动符号边强都乘回恰一份该点的主动绝对分量。公式不含任何耦合上界。

此处只须测试 $\log M_a$，不必对 $W_a$ 的加权和取导数。事实上
$$
 \begin{aligned}
       \mathbb E[(M_a-W_a)\log M_a]
        &\ge m_a\log m_a-m_a\log
                              \frac{\mathbb E[M_aW_a]}{m_a}\\
        &\ge m_a\log(m_a^2/D_a).
 \end{aligned}                                                       \tag{3}
$$
首行对 $M_a$ 用 $x\log x$ 的凸性，对 $W_a/m_a$ 加权后的律用对数凹性，次行是[四次谐波比较 (3)](cross.md#四种条件读数)。测试可按[有界偏导的截断](logit.md#方向位移控制相对熵)减去不随方向改变的常数后使用。固定 $x_A$ 时，也可先固定 $T,C$ 两轴外的绝对坐标，在这个条件下做完 (3) 首行，再对剩余坐标用 Jensen。

## 与去重访问的重叠

令 $(P_a,Q_a)$ 在下式取 $(A_a,B'_a)$ 或 $(A'_a,B_a)$，均用[四个转动公式 (1)](logit.md#四个转动公式)中的密度。给定 $x_A$ 置
$$
 \begin{split}
  I_a(S)=\frac1{2m_a}\bigg[&
     \sum_{r\notin S}\mathbb E\big[P_a(r)y_r^2\Pi_a^{(1)}(r)\big]\\
      &+\sum_{r\notin S}\mathbb E\big[Q_a(r)c_r^2\Pi_a^{(2)}(r)\big]\bigg].
 \end{split}
$$
$m_a=0$ 时置零。两个和各按本层顶点计算。每根可选择一套删去的位置 $S=S(a,x_A)$，允许分层指定，并可包括根本身。则在每张有限图、任意实最优场上，
$$
  \boxed{\quad
      I_a(S)\ \ge\ \log(m_a^2/D_a)-C(1+|S|)
                       \qquad(m_a>0).
       \quad}                                                       \tag{4}
$$
事实上在 (3) 左侧分成 $(M_a-U_a)+(U_a-W_a)$，或分成 $(M_a-V_a)+(V_a-W_a)$。用转动公式及 (2) 后取回 $I_a$。两个端点指标及被删处的损失由[逐点去重访问 (2)](range.md#逐点公式)控制，因为
$$
       \mathbb E A_a(r)=\mathbb E A'_a(r)\le4m_a,
                   \qquad
       \mathbb E B_a(r)=\mathbb E B'_a(r)\le4m_a.
$$
这里 $h_a=v m_a>0$，无须给 $v$ 正下界。

根与记录按[共同边缘](split.md#四份记录)取样，由 Jensen，
$$
 \frac1{np}\mathbb E_\nu\sum_a m_a^2 I_a(S)
         \ge \log(p/D)-C\big(1+\sup_{a,x_A}|S|\big).
$$
因此沿[小熵序列](split.md#小熵序列的必要条件)，若 $p_*\ge c d_*^\kappa$，$\kappa<e<e_*$，且 $|S|=o(\log(1/d_*))$ 一致，则
$$
    \boxed{\quad
     \liminf_n \frac1{np}\mathbb E_\nu\sum_a m_a^2 I_a(S)
             \ge(e-\kappa)\log(1/d_*)-o(\log(1/d_*)).
             \quad}                                                 \tag{5}
$$
两种选取各自都要满足 (5)。这里不需要对叶时刻的额外限制。

[去重访问](range.md)给出的是 $P_a(r),Q_a(r)$ **分别对绝对坐标平均之后**的路径解释。在本页的 (4)、(5) 中，桥概率须在同一份绝对坐标下相乘，再把绝对坐标积分掉。不能改成两张独立绝对坐标表各取一个因子。这里尚未给出这种重叠和的严格上界。
