# 分量数与体积之比充分大时全温区的磁化率严格递增

研究推导，待复核。本页在有限周期盒中证明，包括零温端附近任意大的耦合。不要求磁化率有先验上界。

## 陈述

取 $\mathbb T_L^3$，$L\ge4$，$n=L^3$，单位球面、零场、各无向最近邻键强度为 $\beta\ge0$。记 $X_{ij}=s_i\cdot s_j$，$g=\mathbb E X$，$\chi=\chi_L=\sum_j g_{0j}$，$B=\sum_j g_{0j}^2$。$\partial_{ij}$ 指额外加一条强度 $t$ 的点积键 $ij$ 在零处的微分，即使它原先不在图中也可用。非平移不变的扰动下将 $\chi$ 延伸为 $n^{-1}\sum_{i,j}\mathbb E X_{ij}$。有绝对 $C<\infty,c>0$，使得
$$
   \boxed{\quad
        N\ge C n
        \quad\Longrightarrow\quad
      \partial_{ij}\chi\ge
           \frac{c\chi^2}{N n B(1+\beta/N)^2}
                       \qquad (i\ne j).
             \quad}                                                   \tag{1}
$$
尤其在此范围 $\chi_L'(\beta)>0$。更精确的公式见 (11)。在 $\beta=0$ 取右导数亦可。不要求 $L$ 为偶数。

可以把原来的最近邻作用换成
$$
             -\frac{N b}2\operatorname{tr}(W X),
               \qquad b=\beta/N ,
$$
其中 $W$ 为平移不变的对称铁磁图 Laplace 阵。在所有频率上要求
$$
          c_0\lambda_k\le W_k\le C_0,\qquad
          \lambda_k=4\sum_{\nu=1}^3\sin^2(\pi k_\nu/L).
                                                                        \tag{2}
$$
$k$ 按整数模 $L$ 取值，矩阵在频率 $k$ 的特征值用下标 $k$ 标出。$W_0=0$，$W$ 非对角非正。此时常数允许依赖 $c_0,C_0$。因而在保持 (2) 的整个平移不变路径上可以逐键比较，包含增加任意距离的铁磁边。以下直接证明此版本，$c,C$ 可变化。

## 球面分部积分

令 $P_0=\mathbf1\mathbf1^{\mathsf T}/n$，$F_0=\operatorname{tr}(P_0 X)$，于是 $\chi=\mathbb E F_0=g_0$。$1\le\chi\le n$ 且 $0<g_k\le\chi$，这是因 $g$ 正定并由实分量展开逐项非负。记
$$
 \begin{gathered}
      c_N=1-1/N,\quad e=\operatorname{tr}(Wg)/n,\quad
      T=c_N I+b(W-eI),\\
      D_i=(XA)_{ii},\quad U_i=D_i-(gA)_{ii},\quad V_i=(XW)_{ii}-e .
 \end{gathered}
$$
先取实对称的平移不变矩阵 $A$。对自旋作切向变分
$$
           v_i=\sum_j A_{ji}s_j-D_i s_i.
$$
其球面散度为 $(N-1)(\operatorname{tr}A-\sum_i D_i)$，因为对自身的项消去，其余每个是一次球谐的梯度。对数密度导数为
$-Nb\operatorname{tr}(W X A)+Nb\sum_i D_i(XW)_{ii}$。因此总得分除以 $N$ 是
$$
           c_N\operatorname{tr}A-\operatorname{tr}(T X A)
                                       +b\sum_i D_i V_i .            \tag{3}
$$
平均等于零，乘任一光滑测试后取平均等于该测试沿 $v$ 的负方向导数均值除以 $N$。

## 同一个平均矩阵的谱比较

设 $w=1+b$。先暂时假设 $\|w Wg\|_{\rm op}\le M$，下文用连续性解除此假设。这里 $M$ 可取依赖于 (2) 的充分大常数，估计先允许依赖 $M$。令
$$
                  d(A)=\operatorname{tr}(g A^2).
$$
用[两列读数之积 (2)](variance.md#两列读数之积)，有
$$
 \begin{gathered}
       \sum_i \mathbb E U_i^2\le Cd(A)/N,\qquad
       \sum_i \mathbb E V_i^2\le Cn/(N w^2),\\
       \operatorname{Var}\left(\sum_i U_i V_i\right)
                                   \le C d(A)/(N^2 w^2).             \tag{4}
 \end{gathered}
$$
事实上给 $U_i$ 的实对称读数为 $(A e_i e_i^{\mathsf T}+e_i e_i^{\mathsf T} A)/2$，此处 $e_i$ 表示单位列。由 $g_{ii}=1$，归一化读数的平方范数和至多 $d(A)$。对 $V_i$ 用
$$
     B_i=\tfrac12\sum_{j\ne i}(-W_{ij})
                           (e_i-e_j)(e_i-e_j)^{\mathsf T},
     \quad B_i^*=g^{1/2}B_i g^{1/2}.
$$
因 $X$ 对角固定，$\operatorname{tr} B_i X=(XW)_{ii}$。各 $B_i^*$ 正半定，和为 $Wg$，迹由平移不变性均为 $e\le M/w$。所以它们的 Hilbert–Schmidt Gram 阵逐项非负，行和至多 $M^2/w^2$。这证明 (4)。

在 (3) 取到 $k,-k$ 实频率空间的正交投影，重数为一或二，$d(A)\le2g_k$。用 (4) 给
$$
          |T_k g_k-c_N|
                \le C (b/w)\sqrt{n g_k}/N\le C n/N .               \tag{5}
$$
特别 $N\ge C n$ 时
$$
            T_0>0,\qquad
               1/2\le T_k g_k\le 2 .
$$
为解除临时假设，取 $b_0$ 充分小到 $b_0 C_0\le1/4$。在 $b\le b_0$ 时 $T_0=c_N-b e\ge1/2$，故 $g_k\le4$。在 $b\ge b_0$ 时 $b W_k g_k\le 2$。两段都给出 $w W_k g_k$ 的界，只依赖 $c_0,C_0$。预先把 $M$ 取得严格更大，再取 $N/n$ 超过 (5) 所需的常数，从 $b=0$ 的 $g=I$ 用连续性即知不可能首次达到 $M$。以下 (4)–(5) 全程有效。还得到
$$
       c/w\le g_k,\qquad
       g_k\le C/(w\lambda_k)\quad(k\ne0).
                                                                        \tag{6}
$$

## 选择使得分只剩零频和二次项的方向

定义
$$
  \lambda=\frac{\chi/T_0}{\sum_k g_k/T_k}
        \asymp\frac{\chi^2}{n B},\qquad
             A=(P_0-\lambda I) T^{-1}.
$$
则 $0<\lambda<1$ 且 $\operatorname{tr}(g A)=0$。由平移不变性 $D_i=U_i$。由于 $\operatorname{tr}X=n$ 恒定，(3) 去掉常数后正是
$$
                         -F_0+b\sum_i U_i V_i.                      \tag{7}
$$
后一个二次项必需控制其方差，只控制绝对均值会损失体积的平方根。

先给所需代价估计
$$
            \boxed{\qquad d(A)\le C\lambda^2 n^2/w^3 .\qquad}      \tag{8}
$$
写 $S_j=\sum_{k\ne0}g_k^j$。由 (6)、$g_k\le\chi$ 及三维格点计数，
$$
          S_2\le C n\sqrt\chi/w^{3/2},\qquad
          S_3\le C n^2/w^3 .
$$
例如第一式用 $\#\{k\ne0:g_k>v\}\le Cn(w v)^{-3/2}$ 从零积到 $\chi$，第二式直接求和 $\lambda_k^{-3}\le C L^6 |k|^{-6}$，$k$ 用最近代表。于是
$$
 \begin{aligned}
   d(A)&\le C\big[(1-\lambda)^2\chi^3+\lambda^2 S_3\big]\\
       &\le C\lambda^2(S_2^2/\chi+S_3).
 \end{aligned}
$$
这里 $(1-\lambda)/\lambda\le C S_2/\chi^2$，得证。

## 每个方向的差分

固定 $z\ne0$，令 $W'$ 为对称平移差算子，乘子 $W'_k=1-\cos(2\pi k\cdot z/L)$。置
$$
          F=\operatorname{tr} W' X=\sum_i(1-X_{i,i+z}),\qquad
               B'=\frac1n\sum_k W'_k g_k^2 .
$$
(6) 给 $B'\ge c/w^2$ 及 $\operatorname{tr}(W'g)/n\le C/w$，后者用 $\sum_{k\ne0}\lambda_k^{-1}\le C n$。方差界给
$$
  \operatorname{Var} F\le C n B'/N,\qquad
       \sum_i\operatorname{Var}((XW')_{ii})\le Cn/(N w^2).            \tag{9}
$$
前者用 $0\le W'_k\le2$，后者用与 $B_i^*$ 相同的正半定读数，迹为 $\operatorname{tr}(W'g)/n$。

对 (7) 用测试 $F$。由 $v$ 对 $F$ 的微分得到
$$
 \begin{aligned}
   n\partial_{0z}\chi
     &=-\operatorname{Cov}(F,F_0)\\
     &=-\frac2N\operatorname{tr}(W'g A)
          +\frac2N\sum_i\mathbb E[(XW')_{ii} U_i]
          - b\,\operatorname{Cov}\left(F,\sum_i U_i V_i\right).
 \end{aligned}                                                       \tag{10}
$$
第一项等于 $2\lambda N^{-1}\sum_k W'_k g_k/T_k\asymp n\lambda B'/N$，用了 $W'_0=0$。后两项由 (4)、(9) 各自至多
$$
     C\frac{\sqrt{n d(A)}}{N^2 w},\qquad
          C\frac{\sqrt{n B' d(A)}}{N^{3/2}} .
$$
除以第一项，用 (8) 及 $B'\ge c/w^2$，误差比之和至多 $C\sqrt{n/(Nw)}$。因此 (5) 还给出
$$
     \boxed{\quad
       \partial_{0z}\chi=
          \frac{2\chi^2}{N n B}
             \left(\frac1n\sum_k W'_k g_k^2\right)
                  \left[1+O\!\left(\sqrt{n/N}\right)\right].
            \quad}                                                  \tag{11}
$$
(11) 中 $g$ 是模型自己的二点，未换成鞍点近似。取足够大的 $N/n$ 下界，(1) 得证。将三个最近邻方向相加再乘 $n$ 就给原模型的严格正导数。

(10) 是有限体积恒等式，只要 (7) 的逆有定义便不受 $N\ge Cn$ 限制。线性体积范围用于方差和谱比较。它覆盖的是任意固定分量数大于相应倍数体积时的整条曲线，不能在固定 $N$ 下送 $L\to\infty$。
