# 用一份有限维附加读数控制活跃槽的积分

**研究推导，待复核。** 在[按面递进](../positive/march.md)的最上一级创新中，固定一批用于其余槽的位置。若这些槽都投到同一低维空间，用一份附加高斯读数即可控制整段时间上的平方和。矩阵的维数只付一次，不随槽数乘方。这里的输入是到相应次数的 Appell 算子范数，没有从较低阶的累积量假设直接得到这个输入。

## 有限维条件式

给定初始资料 $\mathcal F_0$，设 $Q$ 是有限维有界实向量。可在 $\mathcal F_s$ 中按任意顺序给出
$$
                dO_i(s)=\sqrt{\lambda_i(s)}Q_i\,ds+dB_i(s),
                       \qquad 0\le s\le T .
$$
速率非负、有界、可预测。$B$ 为独立标准布朗运动，独立于初始资料和 $Q$。令 $E_s$ 表给定 $\mathcal F_s$ 的条件均值。取行正交的确定矩阵 $P$，行数为 $D$，允许在初始资料内选定。置 $U=PQ$，
$$
                     Z=U+\sigma G,\qquad \sigma>0,
$$
$G$ 是独立标准高斯，实际报告不使用 $Z$。在当前条件律下对 $V=U,Z$ 记
$$
        \mathcal A_j(V)=
       \left.\nabla_z^{\otimes j}\frac{e^{z\cdot V}}{E_s e^{z\cdot V}}
                                             \right|_{z=0},
 \quad L_j(V)^2=\|E_s[\mathcal A_j(V)\mathcal A_j(V)^{\mathsf T}]\|_{\rm op},
 \quad L_0(V)=1 .
$$
令 $K_{j+1}(i;U)$ 为一枚 $Q_i$ 及 $j$ 个 $U$ 槽的当前联合累积量，$j\ge1$，按后 $j$ 槽计 Hilbert–Schmidt 范数。

有
$$
 \boxed{\begin{aligned}
   \mathbb E\int_0^T\sum_i\lambda_i
        \sup_{j\ge1}\frac{\|K_{j+1}(i;U)\|_{\rm HS}^2}{L_j(Z)^2}\,ds
          &\le 2 I(Z;\mathcal F_T\mid\mathcal F_0)\\
          &\le D\log\left(1+\frac{\mathbb E|U-E_0 U|^2}
                                               {D\sigma^2}\right),\\
       L_j(Z)^2&\le
         \sum_{r=0}^j\binom jr^2 r!\,\sigma^{2r} L_{j-r}(U)^2 .
 \end{aligned}}                                                     \tag{1}
$$
$L_j(Z)>0$，因为 $Z$ 有处处正的密度。由附加噪声的独立性
$$
     E_s[\mathcal A_j(Z)\mid Q]=\mathcal A_j(U).
$$
具体地，将两份独立变量的 Appell 生成函数相乘。按 $G$ 中的次数 $r$ 分开，零阶得所写的恒等式。对任意单位表取二阶范数平方，利用高斯 Hermite 张量的正交性即得 (1) 末行。与[加噪比较](../arrival/gram.md#与独立高斯的比较)相同，未用最小特征值。

令 $D_i(s)=E_s[Q_i\mid Z]-E_s Q_i$。对 $Q_i$ 的生成函数多取一次导数，得
$$
          K_{j+1}(i;U)= E_s[(Q_i-E_s Q_i)\mathcal A_j(U)]
                       =E_s[D_i(s)\mathcal A_j(Z)] .
$$
对任意单位表作 Cauchy 后的右侧不依赖 $j$，故
$$
          \sup_{j\ge1}\frac{\|K_{j+1}(i;U)\|_{\rm HS}^2}{L_j(Z)^2}
                                          \le E_s D_i(s)^2 .        \tag{2}
$$
如[条件互信息式 (1)](../positive/hidden.md#设定和结论)，给定与不给定 $Z$ 时，报告的条件漂移之差恰为 $\sqrt{\lambda_i}D_i$。以 $p_s(z)$ 表 $Z$ 给定 $\mathcal F_s$ 后的密度，则
$$
         \log\frac{p_T(Z)}{p_0(Z)}=N_T+\tfrac12[N]_T,\qquad
            [N]_T=\int_0^T\sum_i\lambda_i D_i(s)^2\,ds ,
                                                                    \tag{3}
$$
$N$ 是在给定 $Z$ 的报告创新中从零起步的连续鞅。由有界性可直接取期望。又给定 $Q,\mathcal F_0$ 后报告与 $Z$ 独立，故互信息至多为 $I(Q;Z\mid\mathcal F_0)$。给定 $Q$ 后 $Z$ 的熵为高斯噪声本身的熵，未给时按迹固定的高斯熵上界估计，再用对数的凹性即得 (1)。

## 一次付费的高阶矩

设有 $b$ 使 $\||U-E_0 U|\|_{2p}\le b$，$p\ge2$。置
$$
          C_* =1+D\log(1+\sigma^{-2})+
                             (b^2+D\sigma^2)/(1+\sigma^2).
$$
则
$$
 \boxed{\qquad
   \left\|\int_0^T\sum_i\lambda_i
        \sup_{j\ge1}\frac{\|K_{j+1}(i;U)\|_{\rm HS}^2}{L_j(Z)^2}\,ds
          \right\|_p\lesssim_p C_* .
     \qquad}                                                       \tag{4}
$$
确实取 $\pi$ 为均值 $E_0 U$、协方差 $(1+\sigma^2)I$ 的参考密度。给定初始资料，$\Pr(\log(\pi(Z)/p_0(Z))>u)\le e^{-u}$。又 $p_T(z)\le(2\pi\sigma^2)^{-D/2}$，故
$$
      \log\frac{p_T(Z)}{p_0(Z)}
           \le \log\frac{\pi(Z)}{p_0(Z)}
               +\tfrac12 D\log(1+\sigma^{-2})
               +\frac{|Z-E_0 U|^2}{2(1+\sigma^2)} .
$$
由 (3) 及鞅平方函数界吸收 $C_p\|[N]_T\|_p^{1/2}$，得 $\|[N]_T\|_p\lesssim_p C_*$。对任意非负 $\mathcal F_T$ 可测 $W$，由 (2) 及塔式法则，(4) 范数内的积分乘 $W$ 以后的期望至多为
$$
                   \mathbb E\left[(\sup_s E_s W)[N]_T\right].
$$
对 $W$ 用共轭指数及 Doob 即得 (4)。$p$ 若取到一，直接用 (1)。

## 对粗格的同时界

采用[多个高频槽](multiband.md)的格点模型，$Q=q/\sqrt Y$。取某固定格盒内一批预定的未来坐标 $I$，$P$ 的行支在 $I$。对非空格胞与 $I$ 的交取标准化常数向量，每胞一行。以 $P_d=P^{\mathsf T}P$ 记正交投影，边长 $d$，则 $D\le C(1+R/d)^3$。在初始开关先验下，$p$ 为任意固定阶时，
$$
                              \||U-E_0 U|\|_{2p}\lesssim_p\sqrt D .
$$
由[正权矩 (2)](../positive/distant.md#未投影的加权和)，归一化 $Q$ 在整盒内的任意非负单位方向都有一致的任意固定阶矩。确实原协方差核在此盒中行和至多 $C Y$，因 $2\rho<3$。再用开关密度矩和 Jensen 即可。这里 $P$ 的选择在先验以前固定。

若对某 $0<a\le1$，在所取时间上有
$$
                L_j(Q_I)\le j!\,a^j,\qquad 1\le j\le k ,
$$
则取 $\sigma=a$，由 (1) 末行 $L_j(Z)^2\le {\rm e}\,(j!)^2a^{2j}$。于是到该条件首次失效为止的任意共同停时 $\tau$，
$$
  \left\|\int_0^\tau\sum_i\lambda_i
            \sup_{1\le j\le k}
       \frac{\|P_d^{\otimes j} K_{j+1}(i;Q_I)\|_{\rm HS}^2}
                     {(j!)^2 a^{2j}}\,ds\right\|_p
                \lesssim_p (1+R/d)^3(1+|\log a|) .                 \tag{5}
$$
也可只在满足条件的时刻积分。此处即使当前活跃标签本身不在 $I$，其它槽仍可使用 (5)。不需要在活跃标签与 $I$ 之间留空带。

比如 $d\ge R n^{-A},\ a=n^{-\beta}$，其中 $A,\beta>0$ 固定，(5) 的右侧只依赖 $n$ 的一个固定幂，与 $k$ 无关。由于这里全部 $k$ 个未来槽都先作投影，这还不是[顺序报告的顶阶积分](../positive/march.md#依次观察和结论)。即使所有坐标都在当前未来表中，以较低阶的累积量控制 $L_k$ 通常还须用到 $2k$ 阶。
