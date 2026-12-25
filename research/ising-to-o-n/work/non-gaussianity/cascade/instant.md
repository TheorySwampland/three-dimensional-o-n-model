# 磁极点上的可逆链在任意正时间内混合主窗

**研究推导，待复核。** 对[秩一磁极点](../arrival/polemode.md)的一轴条件 Ising 图作[梯度可逆链](liftchain.md)。任意相异固定时刻，链上环境的主磁窗在极限中是同一区间内的条件独立均匀数。区间半长由原图绝对值表决定。将时间改为链的位置时间后，每个固定小盒内与另一轴大簇的加权交量也必须沿时段均匀积累。这里的正时间按该链的时间规范，不能换成未变换的单点翻号时间。

## 设置和混合结论

采用[秩一磁极点 (1)](../arrival/polemode.md#正秩一增边后一个高斯向量的二次型)的三维最近邻、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$、W、可积牛顿纪录和增边图列。取其非负权 $F_i$，令 $M_b=\sum_i F_i s_i^b$。给定全部实轴绝对值和 $X$ 以外各轴真实坐标，记为 $\mathcal B$。对 $X$ 的符号写 $\sigma_i$，给定 $\mathcal B$ 后
$$
     M_X=\sigma(f),\qquad f_i=F_i|s_i^X|,\qquad
     W=\sqrt{\mathbb E[M_X^2\mid\mathcal B]} .
$$
本页公式里的 $W$ 只记这个非负数。按[极点条件符号 (3)](../arrival/polemode.md#条件符号的后果)，$M_X^2-W^2\to0$ 于所有固定有限次范数。故原图下 $W$ 趋于标准高斯的绝对值。

以 $f$ 作[可逆链](liftchain.md#指数时刻与最大估计)，位置 $i_t$，状态 $Z_t$，条件转移 $P_t=e^{-tA}$，平稳测度 $\rho$。$\mathbb E_*$ 表用原图的 $\mathcal B$ 分布平均这份未归一平稳路径律后，除以总质量 $\mathbb E W^2\to1$。故 $\mathbb E_*$ 中的静态资料按 $W^2$ 偏置。令
$$
                  m(Z_t)=\sum_{j\ne i_t} f_j\sigma_j(t) .
$$
则对任意有界 Lipschitz 函数 $\psi$，每个固定 $t>0$，
$$
 \boxed{\qquad
    \mathbb E_*\left|
        P_t(\psi\circ m)(Z_0)-\bar\psi(W)
               \right|^2\longrightarrow0,\qquad
          \bar\psi(w)=\tfrac12\int_{-1}^1\psi(wu)\,du .
                \qquad}                                             \tag{1}
$$
因此连同任意固定有限个有联合极限的静态读数，取互异的固定时刻 $0\le t_1<\cdots<t_k$，则 $m(Z_{t_j})$ 在极限中可表示为 $W U_j$，$U_j$ 彼此独立且与静态资料独立，均在 $[-1,1]$ 均匀。这里 $W$ 服从绝对标准高斯按平方倾斜后的律。确实对有限个测试的乘积，从最末时刻依次用 (1)，再由平稳性和[单端边缘 (2)](mehler.md#两端绝对值)及符号翻转对称性处理最初时刻。若条件中还读其它颜色的开边，可以直接给定那些额外资料。

## 原函数与转移

给定 $\mathcal B$，令
$$
   \Phi(x)=\int_0^x(\psi(y)-\bar\psi(W))\,dy,\qquad
           B(Z)=\psi(m(Z))-\bar\psi(W).
$$
则 $\Phi(W)=\Phi(-W)$，且 $\Phi$ 的 Lipschitz 常数至多 $2\|\psi\|_\infty$。对 $B$ 中的 $m$ 加入[去点插值](mehler.md#单点插值的恒等式)并对插值变量平均，记所得函数为 $B_*$。有 $\|B_*-B\|_\infty\le\operatorname{Lip}(\psi)\max_i F_i\to0$。用该页 (1) 得
$$
 \begin{aligned}
        \langle B_*,(I+A)^{-1}B_*\rangle_\rho
            &=\operatorname{Var}(\Phi(M_X)\mid\mathcal B)\\
            &\le 4\|\psi\|_\infty^2
                  \mathbb E[(|M_X|-W)^2\mid\mathcal B].
 \end{aligned}
$$
平均后右端趋零。由于 $(I+A)^{-1}$ 为正压缩且 $\mathbb E\rho(1)$ 有界，可换回 $B$。再用
$e^{-2t\lambda}\le C_t/(1+\lambda)$ 即得 (1)。同一证明配合[正反向鞅估计 (5)](liftchain.md#指数时刻与最大估计)还给每个固定有限 $T$ 下
$$
       \mathbb E_*\sup_{0\le t\le T}
                 \left|\int_0^t B(Z_s)\,ds\right|^2\to0 .           \tag{2}
$$
虽然该处以位置读数写出，证明对任何实状态读数都只用 $\langle B,(I+A)^{-1}B\rangle_\rho$。

## 位置与异色交量

以下用[同一份秩一增边](../arrival/polemode.md#逼近磁极点)产生 $F_i$ 和一组张量窗 $H_i$。取增边的光滑窗 $p$ 使 $G(p,p)=1$，用其支撑内的格点作 $F$。取固定光滑非负非零张量母窗 $h$，要求 $\operatorname{supp}h\subset\{p>0\}$，用该页规范得到 $H_i$。这一要求只为使 $H_i/F_i$ 在所用点上有定义。取另一实色 $Y$，有
$$
 \boxed{\qquad
   \mathbb E_*\sup_{0\le t\le T}
       \left|\int_0^t \frac{H_{i_s}}{F_{i_s}}s^Y_{i_s}\,ds
                           -tM_Y\right|^2\to0 .
               \qquad}                                              \tag{3}
$$
确实给定 $\mathcal B$，对 $b_i=(H_i/F_i)s_i^Y-M_Y$，
$$
              \sigma(fb)=\sum_i H_i s_i^X s_i^Y-M_XM_Y .
$$
由极点张量式其均方趋零。代回[沿路最大值 (5)](liftchain.md#指数时刻与最大估计)即得 (3)。

给定所有绝对值再对 $Y$ 轴取 FK 边。对其任意块 $C$ 令 $w_C=\sum_{i\in C}F_i|s_i^Y|$。$\mathbb E_*$ 中的链不使用 $Y$ 轴块符号，故还可取
$$
        \mathbb E_*\sum_C\ \sup_{0\le t\le T}
            \left|\int_0^t \frac{H_{i_s}}{F_{i_s}}
                         |s^Y_{i_s}|\mathbf1_{\{i_s\in C\}}\,ds
                          -t w_C\right|^2\to0 .                     \tag{4}
$$
这里是先对每块应用同一最大值估计，再将右端的磁平方和相加，恰等于上面 $\sigma(fb)^2$ 对所有块符号的均值。特别对最大的 $Y$ 块单独成立。有限多份 $h$ 可同时使用，极限次序均按极点图列。

最后，对任意确定的光滑位置函数 $a$，若把 (1) 的 $B$ 换成 $a(i/R)-G(pa,p)$，其转移范数及 (2) 同样趋零。因为 $\sigma(fa)-G(pa,p)M_X$ 的二阶矩按极点磁窗公式趋零。此结论分别处理位置和环境主磁窗，没有说在**同一时刻**二者独立。
