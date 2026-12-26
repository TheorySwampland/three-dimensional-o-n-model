# 固定重图上两种圈色的乘积不等式

**研究推导，待复核。** 以下只在固定的有限编号重图上求和。所有内点为偶度，另允许若干度一外端。若两个外端本在同一位置也分成两点。起初内点配对，外端不配对。无向配对按每闭圈因子二取权，开迹数由外端数确定。给每条闭圈、每条开迹独立取公平的两色，令 $\sigma_e$ 为副本 $e$ 所在轨道的色符号。此测度的配对边缘与只在内点要求平衡的均匀定向再均匀配对一致。对副本集 $A$ 记 $\sigma_A=\prod_{e\in A}\sigma_e$。

## 乘积正性

在上述色测度上再乘
$$
                     \exp\left(\sum_A h_A\sigma_A\right),
                        \qquad h_A\ge0 .
$$
对任意两组副本 $B,C$，有
$$
      \boxed{\quad
       \langle\sigma_B\rangle\ge0,\qquad
       \langle \sigma_B\sigma_C\rangle
          \ge\langle\sigma_B\rangle\langle\sigma_C\rangle .
      \quad}                                                        \tag{1}
$$
特别允许在给定若干外端色为正、或给定若干对外端同色后使用 (1)。

证明取 $u_+(\theta)=\cos\theta,\ u_-(\theta)=\sin\theta$。无场色权正比于各内点的局部权之积，
$$
             w_v(s)=\int\prod_{j\text{ 在 }v}u_{s_j}(\theta)
                                       \frac{d\theta}{2\pi} .
$$
$2d$ 枚半边时该积分是同色配对数除以 $2^d d!$。外端局部权取一。无场任一色乘积的均值非负，因为固定各轨道后，只须检查标记在每条轨道上是否为偶数。场因子展开即得第一式。

在无场取两份独立色表 $\sigma,\sigma'$。固定 $\delta_e=\sigma_e\sigma'_e$，则 $\sigma$ 在每个内点上的局部权变为
$$
                  w_v(s)w_v(\delta s).
$$
它在半边符号 $s$ 上的每个 Walsh 系数都非负。确实，两个角度记为 $\theta,\phi$。逐半边求和，选取或不选取该符号因子时，对应四种因子如下，略去共同的正数。

| $\delta$ | 不选 | 选取 |
| --- | --- | --- |
| $+$ | $\cos(\theta-\phi)$ | $\cos(\theta+\phi)$ |
| $-$ | $\sin(\theta+\phi)$ | $\sin(\phi-\theta)$ |

两和差角为独立 Haar 角，故乘积积分或为零或为正。把半边的符号按副本认同，再把各点局部权相乘，所有 Walsh 系数仍非负。所以固定 $\delta$ 后每个 $\sigma$ 单项式的未归一积分非负。现在协方差的双份表示中两差的乘积为
$$
            \sigma_B\sigma_C(1-\delta_B)(1-\delta_C),
$$
两份场一起给出的因子为 $\exp\sum_A h_A(1+\delta_A)\sigma_A$。后一因子仍有非负 Walsh 系数。这给第二式。取相应场的无穷极限即可钉住色及两色之积。

## 任意外端配对

设 $U$ 是外端表，$\ell(u)$ 是其入射副本。给定 $U$ 的任意完美匹配 $\pi$，把每一对接起来，成为新的二度内点。记原律为 $F$，接好后的律为 $P$。就色变量而言，$P$ 等于 $F$ 条件于每一对同色。设 $p_e$ 为 $F$ 下内部副本 $e$ 处在开迹上的概率。记 $L_e$ 为 $P$ 下经过 $e$ 的圈含有的外端数，经过一对算两个。由 (1)，
$$
  2p_e=\sum_{u\in U}\langle\sigma_e\sigma_{\ell(u)}\rangle_F
      \le\sum_{u\in U}\langle\sigma_e\sigma_{\ell(u)}\rangle_P
      =\mathbb E_P L_e.                                             \tag{2}
$$
等号处用到每条开迹恰有两个外端。

更一般地，在原律或接好后的律给每个外端同加色场 $h\ge0$。有
$$
 \boxed{\qquad
       p_e\tanh(2h)=\langle\sigma_e\rangle_{F,h}
             \le\langle\sigma_e\rangle_{P,h}\le p_e .
 \qquad}                                                           \tag{3}
$$
第一式因为每条开迹的归一因子都是 $\cosh(2h)$，故加场不改变原律的配对分布。中间比较来自 (1)。最后增大场至无穷，给定外端全为正色，两种律完全一样。若固定更大的完整图后只看内区，可以先把外面的无向配对固定，它在外端表上产生一个 $\pi$，所以 (2) 及 (3) 允许再取混合。

[普通单端极限上的问题](release.md)需要的是从 $\Pr_P(L_e>0)$ 小推出 $p_e$ 小。式 (2) 仍含同一圈多次过截面的重数。式 (3) 中接好后的场会按 $\prod_\gamma\cosh(h L_\gamma)$ 重加权各圈，不能直接换成原闭圈的命中概率。
