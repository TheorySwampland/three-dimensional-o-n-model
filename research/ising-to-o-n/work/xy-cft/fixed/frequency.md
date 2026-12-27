# 不变角上概率算子的低频障碍

**研究推导，待复核。** 取三维临界自由 XY 的一个伸缩不动磁聚点，及一枚三次正底荷。假设有[可积的热调和角权](../pairball/affine.md#结论)，归一 $\int vh=1$。本页用[不变事件上的紧概率算子 (1)–(2)](../pulse/casimir.md#概率算子)和[整群平均的逃逸](../pulse/orbit.md#先作紧旋转平均)。给出只涉及一阶空间的必要谱条件。文末的排除检验尚未由真格证明。

## 一阶空间中的一条曲线

令 $P=\Pi_1$ 作用于保球不变事件的 $L^1(\sigma)$，以下用复化空间。记 $\mathcal C=2(P^{-1}-1)$ 为**二阶**上的标量 Casimir。则有一列实数 $\omega_j\to0$ 且 $\omega_j\ne0$，使
$$
           \boxed{\qquad
        \lambda_j=\frac{2}{2-\omega_j^2+3i\omega_j}
                       \in\operatorname{spec}_{L^1(\sigma)} P .
                  \qquad}                                          \tag{1}
$$
可以要求这些点都属于一阶空间上的近似点谱。它们也可在积分零的闭子空间上取得。特别，
$$
           |\operatorname{Im}\lambda_j|\asymp|\omega_j|,
      \qquad
           1-|\lambda_j|\asymp\omega_j^2 .
$$
这与二阶上的紧性、正自伴性不矛盾，一阶近似本征向量不用有共同二阶界。

## 用一份固定的尺度平均

置 $m(t)=m_{e^t}$，为[不变事件的密度](../pulse/orbit.md#在不变事件上计算密度)。在一阶中 $m$ 连续，范数恒为一。按 $\Pi_1$ 的时间混合式，
$$
              P m(t)=\int_0^\infty 2(e^{-s}-e^{-2s})\,m(t-s)\,ds .
                                                                    \tag{2}
$$
用 $L^1(\sigma)$ 值温和分布读取，记 $D_t=\partial/\partial t$，有
$$
                      P(D_t^2+3D_t+2)m=2m .                         \tag{3}
$$
确实 (2) 的核是两个一阶逆的卷积乘二。取任意 $\delta>0$。选 Schwartz 概率函数 $\varphi\ge0$，其 Fourier 支撑在 $(-\delta,\delta)$，用半宽频带内非零的光滑函数作逆变换取模平方再归一即可。则
$$
          \varphi*m(t)\longrightarrow1
                 \quad\text{于 }L^1(\sigma),\ t\to-\infty ,
    \qquad
          \varphi*m(t)\longrightarrow0
                 \quad\text{依 }\sigma\text{ 概率},\ t\to+\infty .
                                                                    \tag{4}
$$
第一项先对原密度。按[正底权变换](../pairball/affine.md#用正底权变换)，$F_a\to1$ 于 $L^1(v^2 q)$，当 $a\downarrow0$。换成等价的 $u\,d\rho$ 后仍依概率趋一，而 $\int F_a u\,d\rho=\int p_a\,d\rho=1$，故有一阶收敛。将这份密度限制到不变事件得到 $m_a$，再作固定平均即可。第二项用 $h$ 的正混合
$$
                      \int_{\mathbb R}\varphi(s) h_{\exp(-s)}\,ds .
$$
它仍热调和、平移不变且正底矩为一，产生的密度正是 $\varphi*m$，由非负换序和[整群平均](../pulse/orbit.md#结论)得到第二项。只用原密度的依概率消失不足以把上极限传入连续平均。

因此 $\widehat m$ 的支撑在任意 $(-\delta,\delta)$ 内都有非零点。如果没有，则 $\widehat{\varphi*m}$ 支在原点。对任一有界线性泛函配对后，其逆变换是多项式，又全程有界，故为常数。由对偶分离得到 $\varphi*m$ 本身恒定，违反 (4)。

## 从频率支撑构造向量

取 $\omega\ne0$ 属于 $\operatorname{supp}\widehat m$。对 $0<\epsilon<\min(1,|\omega|/2)$，选光滑 Fourier 截断，支在 $(\omega-\epsilon,\omega+\epsilon)$ 且在 $\omega$ 附近等于一。记得到的非零向量值函数为 $g_\epsilon(t)$，即用截断的逆变换卷积 $m$。它在一阶空间有界且每个时刻的积分为零。记 $M_\epsilon=\sup_t\|g_\epsilon(t)\|_1>0$。调制到零频后再用一次宽度 $2\epsilon$ 的平滑截断，在原频带上取一。对第二次卷积的核求导，得到
$$
       \sup_t\|(D_t-i\omega)^k g_\epsilon(t)\|_1
                     \le C_k \epsilon^k M_\epsilon
                                  \qquad (k=1,2).
$$
常数来自一份固定 Schwartz 核的各导数一阶范数。按 (3)，
$$
      \sup_t\|((2-\omega^2+3i\omega)P-2)g_\epsilon(t)\|_1
                               \le C(1+|\omega|)\epsilon M_\epsilon .
$$
取范数至少为 $M_\epsilon/2$ 的时刻并将所得向量归一，即证所述近似点谱。上节给出 (1)。

这里还可同时对任意有限份 $\Pi_s$ 使用同一向量。按[含半径的混合式 (2)](../pulse/casimir.md#概率算子)，其近似本征值分别为
$$
                    \lambda_s(\omega)=\int_0^1(sl)^{i\omega}\,
                                                        d\nu_s(l),
$$
只须在调制后的向量上使用一阶导数上盖及 $\int |\log(sl)|\,d\nu_s(l)<\infty$。

## 两种一阶排除检验

第一种检验无需任何新算子。由 (1)，
$$
          \boxed{\quad
         \limsup_{n\to\infty}\sqrt n\,
                   \|P^{n+1}-P^n\|_{1\to1}
                    \ge \frac3{\sqrt{5e}} .
                  \quad}                                           \tag{5}
$$
事实上每个 $n$ 的范数至少为 $|1-\lambda_j||\lambda_j|^n$，取 $n_j=\lfloor4/(5\omega_j^2)\rfloor$。此时
$\log|\lambda_j|=-(5/8)\omega_j^2+O(\omega_j^4)$，
$|1-\lambda_j|/|\omega_j|\to3/2$，即得。故若能证明 (5) 左端小于该常数，已排除所假定的调和函数。

第二种检验只用一次二阶谱演算。取 $0<\alpha<2/9$，设
$$
                         R_\alpha=(1+\alpha\mathcal C)^{-1}
$$
在 $L^1$ 有一致于二阶作用的有界延拓，则其一阶谱半径**严格大于一**。在二阶上
$$
           R_\alpha\big(2\alpha+(1-2\alpha)P\big)=P .
$$
若有延拓则由稠密性在一阶上也成立。将上节的近似本征向量代入，得到 $R_\alpha$ 的一阶近似本征值
$$
             \frac{\lambda_j}{2\alpha+(1-2\alpha)\lambda_j}
                              =\frac1{1-\alpha\omega_j^2+
                                                   3i\alpha\omega_j}.
$$
其模长的负二次方为
$1+(9\alpha^2-2\alpha)\omega_j^2+\alpha^2\omega_j^4$，对充分大的 $j$ 严格小于一。

所以只要有一个这样的 $R_\alpha$ 保正，就能排除可积的非零调和余量。确实它二阶自伴且保常数，保正使它在一阶收缩。更一般地，只要有一份延拓，其幂的算子范数至多次指数增长即可。若有 $\mathcal C$ 生成的 Markov 热半群，自然通过全部这类检验。本页未证明 $\mathcal C$ 的 Markov 性，亦未由 $\Pi_1$ 自身保正推出较小参数的预解式保正。
