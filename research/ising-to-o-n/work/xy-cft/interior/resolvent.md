# 凸输运的每个坐标与后验均值

**有限维引理，待复核。** 令 $S$ 为 $\mathbb R^d$ 中有界随机向量，$Z$ 为独立标准高斯，$\Sigma$ 为固定正定对称矩阵。用 $T=\nabla\psi$ 表从标准高斯 $\gamma$ 到 $X=S+\Sigma Z$ 的 Brenier 映射，$M=DT$。由[凸梯度收缩](../exit/monge.md#收缩及其逆)，$T$ 为光滑微分同胚且 $M\ge\sigma_{\min}I$，其中 $\sigma_{\min}$ 是 $\Sigma$ 的最小特征值。因为在最小方差的等向独立高斯外，其余部分可以并入信号。以下坐标界不付这个最小特征值的倒数。

## 一次对称算子

写 $m(x)=E[S\mid X=x]$。在 $\gamma$ 下以二次型定义非负算子 $\mathcal L$，
$$
                 \mathcal E(f,g)=\int\nabla f\cdot M^{-1}\nabla g\,d\gamma.
$$
先在紧支光滑函数上取闭包。因矩阵在紧集有正下界，收敛到零且梯度在此二次型下为 Cauchy 的序列，其梯度在每个紧集极限均为零，故可闭。常数属于定义域，正部及截断可用光滑收缩逼近。取 $\Sigma e=\sigma e$，$e$ 为单位向量，记 $T_e=e\cdot T$，$z_e=e\cdot z$，$m_e=e\cdot m$。有
$$
        \boxed{\quad
          T_e-\sigma z_e=(I+\sigma\mathcal L)^{-1} m_e(T).
           \quad}                                                   \tag{1}
$$

确实，紧支光滑 $g$ 满足
$$
 \mathcal E(T_e,g)=\int z_e g\,d\gamma,\qquad
 \mathcal E(z_e,g)=\int\frac{T_e-m_e(T)}{\sigma^2}\,g\,d\gamma .
$$
第一式因为 $\nabla T_e=M e$，直接高斯分部积分。第二式换到 $X$ 的坐标后，在 $e$ 方向对 $g\circ T^{-1}$ 分部积分，其密度的负对数导数为 $(x_e-m_e(x))/\sigma^2$。可用于 $T_e$ 和 $z_e$ 的闭包：$T_e$ 的能量为 $\int e\cdot M e\,d\gamma=\int z_eT_e\,d\gamma<\infty$，用非负截断和 $T_e\in L^2(\gamma)$ 即得。$z_e$ 的能量直接有界。两者乘大球截断时梯度落在截断的代价都趋零，因 $M^{-1}$ 有统一上盖。上述两式相减便是 (1) 的弱形式。

## 与噪声共用坐标

对于同一特征值的整个空间 $V$，有
$$
      \boxed{\quad
             \Pi_V(T(z)-\Sigma z)\in
                      \overline{\operatorname{conv}}
                                  \operatorname{supp}(\Pi_V S).
           \quad}                                                   \tag{2}
$$
确实若 $m_e\le b$，在 (1) 的弱式取 $g=(T_e-\sigma z_e-b)_+$，得到 $\int g^2d\gamma+\sigma\mathcal E(g,g)\le0$。因此
$$
       \inf\operatorname{supp}(e\cdot S)\le T_e-\sigma z_e
                           \le\sup\operatorname{supp}(e\cdot S)
$$
几乎处处成立，连续性使其在所有点成立。过所有方向即得 (2)。特别在标准坐标中，若第 $i$ 个信号有模上盖 $b_i$、噪声标准差为 $\sigma_i$，且噪声独立，则
$$
                         |T_i(z)-\sigma_i z_i|\le b_i .
$$
这里 $z$ 是凸输运的输入，不能把它与原先用于构造 $X$ 的独立 $Z$ 等同。不同标准差对应不同的逆算子，(2) 没有给所有特征空间共享一份凸组合。
