# 同步报告真边后的交比只需四次场差

**研究推导，待复核。** 在[四图交比](posterior.md)中设公共柱用最近邻作用，每个点度数至多六。左右端权 $f_a,g_b$ 可以是本端整层的正连续函数。现报告公共柱的**全部实际边**，包括层内边。与[低迹报告](posterior.md)不同，终点内部完全按单点分离。对任意 $0\le\theta_i\le1$，左端全为零，右端全为一，有
$$
 \boxed{\quad
        q\le 4\beta\sum_{ij\in E}(\theta_i-\theta_j)^2
             +C_\beta\sum_{i\text{ 内部}}\theta_i^2(1-\theta_i)^2
                      \mathbb E|h_i^0-h_i^1|^4 .
        \quad}                                                       \tag{1}
$$
$E$ 是公共柱的边。$h_i^a$ 是下文按相同创新生成的 $aa$ 图终点场。无需比较两组端权的大小。内部指除两端层外的全部点。

## 终点条件分布的变分

记共同的球面乘积先验为 $\sigma$，取每边独立的标准 $N$ 维布朗运动 $W_e$，令
$$
      B_{ij}(X)=\sqrt\beta(X_i+X_j), \qquad
      F_{ab}(z)=\log\int f_a g_b\, e^{\sum_e z_e\cdot B_e(X)}d\sigma(X).
$$
于是
$$
                    \log Z_{ab}+\beta|E|=\log\mathbb E e^{F_{ab}(W(1))}.
$$
右侧等于在此布朗滤过上对有界适应漂移 $u$ 取上确界
$$
       \mathbb E F_{ab}\left(W(1)+\int_0^1u(t)dt\right)
          -\frac12\mathbb E\int_0^1 |u(t)|^2dt.                    \tag{2}
$$
确实令 $V(t,z)=\log\mathbb E e^{F_{ab}(z+\sqrt{1-t}\,G)}$，$G$ 为标准高斯。梯度是下述后验的 $B$ 均值，Hessian 是其协方差，均一致有界（固定有限图）。热方程和 Itô 公式给 (2) 距离最优值的差为 $\frac12\mathbb E\int|u-\nabla V(t,W+\int_0^t u)|^2dt$。取反馈漂移即达等号，解唯一。此时记 $T(t)=W(t)+\int_0^t u$。按指数鞅或有限维密度相乘，$T$ 的律等于先抽 $\mu_{ab}$ 下的 $X$，再看 $tB(X)$ 加独立布朗噪声。后验对 $\sigma$ 的密度正比
$$
                 f_a g_b\exp\{T(t)\cdot B+(1-t)|B|^2/2\}.
$$
$T$ 与 $W$ 的滤过相同。

另令 $\nu$ 为任意依终点以前全部读数而定的自旋概率，$m_i=\nu(X_i)$，$m_i(t)=\mathbb E[m_i\mid\mathcal F_t]$。对 $F_{ab}$ 用熵变分，在 (2) 中先固定这份随机概率再对 $u$ 优化，得
$$
 \begin{split}
 \log Z_{ab}+\beta|E|=\sup_\nu\ \mathbb E\Big[
       &\nu(\log f_a+\log g_b)-D(\nu\Vert\sigma)
       +\sqrt\beta\sum_{ij\in E} W_{ij}(1)\cdot(m_i+m_j)\\
       &+\frac{\beta}{2}\int_0^1\sum_{ij\in E}|m_i(t)+m_j(t)|^2dt
                                                    \Big].         \tag{3}
 \end{split}
$$
固定 $\nu$ 后的最优漂移为 $u_{ij}(t)=\sqrt\beta(m_i(t)+m_j(t))$。取上文最优 $T$ 的终末后验即实现联合等号。特别地，该后验按左右端层、每个内点独立相乘。它在内部 $i$ 的密度为 $\exp(h_i\cdot X_i)/\Phi_N(h_i)$，$\Phi_N$ 为球面归一配分，
$$
       h_i=\sqrt\beta\sum_{j\sim i}T_{ij}(1)
          =\sqrt\beta\sum_{j\sim i}W_{ij}(1)
             +\beta\sum_{j\sim i}\int_0^1 (m_i(t)+m_j(t))dt .       \tag{4}
$$

## 二次项消去

在同一份 $W$ 上分别取 $00,11$ 的最优终末后验，以 $0,1$ 作上标。记 $D_i=m_i^1-m_i^0$，$D_i(t)=\mathbb E[D_i\mid\mathcal F_t]$，$w_i=\theta_i(1-\theta_i)$。在 $01$ 图用左端 $0$ 和右端 $1$ 两块的后验，内部每点取
$$
           (1-\theta_i)\nu_i^0+\theta_i\nu_i^1
$$
然后把各块独立相乘。在 $10$ 图用互换后的选择。两图相加，(3) 的端权、端层熵及噪声线性项全部抵消。对每条边，原来两份平方和减去新两份平方和的二分之一等于
$$
       w_i D_i(t)\cdot(D_i(t)+D_j(t))
      +w_j D_j(t)\cdot(D_i(t)+D_j(t))
      +(\theta_i-\theta_j)^2 D_i(t)\cdot D_j(t).
$$
前两项求和、积分、取期望并乘 $\beta$ 后按 (4) 得
$$
                   \sum_i w_i\mathbb E D_i\cdot(h_i^1-h_i^0).
$$
这里用了条件期望的塔式，且端点 $w_i=0$。最后一项至多付 (1) 中的梯度代价。

对一个内部点，令 $p_0,p_1$ 为两份后验密度，$p_s=(1-s)p_0+s p_1$，$A(s)=\int p_s\log p_s$，积分用单点均匀概率。因 $\log(p_1/p_0)$ 为线性加常数，
$$
       D_i\cdot(h_i^1-h_i^0)=A'(1)-A'(0).
$$
所以前两项和单点熵合计，恰好只余
$$
       A(\theta_i)+A(1-\theta_i)-A(0)-A(1)
                    + w_i [A'(1)-A'(0)].                          \tag{5}
$$
这是 $A$ 相对两端值和一阶导数所作三次 Hermite 插值在两点的余项之和。其值在 $0$ 和 $\frac1{12}w_i^2\sup_{s\in[0,1]} A^{(4)}(s)$ 之间，因为
$$
                 A^{(4)}(s)=2\int \frac{(p_1-p_0)^4}{p_s^3}.
$$
由 (4) 有 $|h_i^1-h_i^0|\le24\beta$，故 $|\log(p_1/p_0)|\le2|h_i^1-h_i^0|$，$|p_1-p_0|/p_s\le C_\beta |h_i^1-h_i^0|$。取期望即得 (1)。整个论证也允许先定各边的报告快慢，只须把 (2)–(4) 中的 $B_e$ 换为 $b_e(t)B_e$，$b_e$ 为确定性有界函数，$\int_0^1 b_e^2=1$。此时噪声项使用 $\int b_e\,dW_e$，平方项及漂移对场的贡献以 $b_e^2dt$ 加权。按相同的热方程证明，(1) 的常数不变。

## 固定中心异常要求的量

若自由柱有固定中心异常，则取[两种长短端](posterior.md#保留对数交比所需的投影距离)，有 $n\asymp L,\ S\asymp L^2,\ q\ge cL\log L$。在任意连续 $w$ 条层间切口上使 $\theta$ 由零线性升至一，其余部分取常数，梯度代价为 $4\beta S/w$。取 $w=\lceil C L/\log L\rceil$，$C$ 足够大，(1) 给该带内部的场差四次总和至少为 $c' L\log L$。依次取不交带得
$$
                    \sum_{i\text{ 内部}}\mathbb E|h_i^1-h_i^0|^4
                              \ \ge\ c'' L\log^2 L .               \tag{6}
$$
这是在同一份布朗创新上构造的两个终点场之差，不是把两张物理图独立抽样后的局部场差。上面没有证明 (6) 不可能。
