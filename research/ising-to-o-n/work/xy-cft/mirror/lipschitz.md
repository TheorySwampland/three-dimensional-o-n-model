# 全能带上的磁时间差与双交换子

**格点推导，待复核。** 取[两个半层](feedback.md#两个半层)的真圆自旋有限横图，最大度四，$|J_{ij}|\le\beta\le12/25$。记 $H=-\log T$，$\alpha_t(B)=T^{it}BT^{-it}$，$N_i=-i\partial_{\theta_i}$，$Z_i=e^{i\theta_i}$，$X_i=Q^* N_i Q$。下列常数可依赖固定 $\beta>0$，不依赖图、边界、耦合布置和角动量。允许张量任意辅助空间。

## 结论

设 $B$ 是算子值角乘子，$\|B\|\le1$，$L=\sup_i\|[N_i,B]\|<\infty$。各点导数可按弱导数理解。则
$$
    \boxed{\begin{aligned}
       \sup_i \|[X_i,B]\|&\le C(1+L),\\
       \sup_i \|[Z_i,\alpha_t(B)]\|&\le C(1+L)|t|,\\
       \sup_i \|[[H,Z_i],B]\|&\le C(1+L).
    \end{aligned}}                                                     \tag{1}
$$
特别 $B=Z_j$ 给任意两点的双交换子上界。$B$ 也可为任意多个不同点上各取一次 $Z^{\pm1}$ 的乘积，常数不随点数增加。最后一式先按 $\operatorname{Dom}H$ 上的型理解。这里并未证明单交换子 $[H,Z_i]$ 有界，也未给出 (1) 随距离的衰减。

以下先引入一个保持无限角动量空间的近似，再去掉。不把有限能量截断当作结论的前提。

## 改去相邻权比的无穷尾

沿用 $s_n=v_n/v_{n+1}$。对整数 $M\ge1$ 把 $s_n$ 换成 $s_{\min(n,M)}$（$n\ge0$），负侧由 $s_{-n-1}=1/s_n$ 补齐，再按 $v_0=1$ 递推。这使 $|n|>M$ 处的 $v_n$ 变为几何尾。除本节外，近似式中的算子仍用原字母。对每个固定 $M$，$T^{-1} Z_i^{\pm1} T$ 有界，因 $U$ 与 $Z_i$ 交换，$V$ 的相邻权比双侧有界。于是 $\alpha_t Z_i$ 在零处按算子范数可微。具体地，对两个有限谱端点先在 $|\Im t|\le1$ 用三线定理得到与端点无关的界，内部作 Cauchy 估计即可。对磁三角多项式同理。

[纯磁闭合式 (1)](feedback.md#两个半层)的 Schur 乘子 $H_i$ 在这些近似中仍有与 $M$ 无关的完全有界范数上界 $C_\beta$。说明如下。

* $0\le n,m\le M$ 及其镜像保留原系数，故用[原 Schur 界](feedback.md#schur-范数的精确值)即可。$n,m>M$ 及其镜像可取零。
* 对 $n>M\ge m\ge0$，系数为
  $$
       \int_0^\infty e^{-(n-M)t}\,
            e^{-(M-m)t}\frac{s_M-s_m}{\sqrt{s_Ms_m}}\,dt .
  $$
  由 Bessel 递推和相邻比单调性，分式至多 $C_\beta(M-m)/\sqrt{M+1}$。故乘子范数至多
  $$
      \frac{C_\beta}{\sqrt{M+1}}
              \int_0^\infty e^{-t}\min(M,1/t)\,dt\le C_\beta' .
  $$
  转置与镜像同理。
* 相对两侧的系数仍为
  $(\sqrt{s_n s_m}-1/\sqrt{s_n s_m})/(n+m+1)$，$n,m\ge0$，用已修改的比值。两项分别是正核，对角有统一界，因 $s_n\le C_\beta(n+1)$ 且 $1/s_n\le1$。

## 半层角动量的真实时间

在任意一份近似中，$D_i=[N_i,A]$ 的范数至多 $2\beta$。极分解给
$$
       X_i=T^{1/2}(N_i+D_i)T^{-1/2}
           =T^{-1/2}(N_i-D_i)T^{1/2} .
$$
在 $T$ 的谱块 $a,b$ 上写 $x=\log(a/b)$。相减相加可得
$$
   (X_i-N_i)_{ab}=\tanh(x/4)(D_i)_{ab},
     \qquad [\log T,X_i]_{ab}
                 =-\frac{x}{\sinh(x/2)}(D_i)_{ab} .                  \tag{2}
$$
在 $x=0$ 时 $(D_i)_{ab}=0$。故
$$
       \|\alpha_t X_i-X_i\|\le 4\beta|t|,\qquad
       X_i-N_i=\int_{\mathbb R}\frac{-2i}{\sinh(2\pi t)}
                              (\alpha_t D_i-D_i)\,dt .              \tag{3}
$$
第一式用 $x/\sinh(x/2)$ 的 Fourier 核 $\pi/\cosh^2(\pi t)$，总质量二。第二式用[分式的 Fourier 公式](rapidity.md#局部反交织)。核公式可分别由对 $\operatorname{sech}^2$ 作留数积分和展开 $1/\sinh$ 得到。在固定 $M$ 时 $\alpha_t D_i$ 范数 Lipschitz，故第二个积分绝对收敛。此时 $\log V$ 图域就是各 $N_i$ 的共同域，由[图域比较](feedback.md#从有界输入到型等式)也等于 $\log T$ 图域，因 $U$ 平滑。故上述计算在共同核心上有效，域外的差由有界延拓解释。

## 从磁交换子到角动量，再返回

先设 $B$ 为三角多项式。置
$$
  x_i(t)=\|[X_i,\alpha_t B]\|,\qquad y_i(t)=\|[Z_i,\alpha_t B]\|,
     \qquad k(t)=1/\cosh(\pi t).
$$
由 (3) 和 $[D_i,B]=0$，
$$
 \begin{aligned}
       x_i(t)&\le x_i(0)+8\beta|t|,\\
       x_i(0)&\le L+\int_{\mathbb R}
             \frac{\sum_{j\sim i}|J_{ij}|(y_i(t)+y_j(t))}
                                  {|\sinh(2\pi t)|}\,dt .            \tag{4}
 \end{aligned}
$$
第二式将每个正弦写成两个相位积，使用 $\|[Z_i^*,Y]\|=\|[Z_i,Y]\|$。

关键的反向估计为
$$
       \frac{y_i(t)}{|\sinh(\pi t)|}
           \le\frac{C_\beta}{2}\int_{\mathbb R}
                     k(t-u) k(u) x_i(u)\,du\qquad(t\ne0).             \tag{5}
$$
事实上[纯磁闭合式](feedback.md#两个半层)中的
$$
    (\operatorname{Ad}_{Z_i}-I)F
                      =\tfrac12 K_p\operatorname{Ad}_{Y_i}H_i[X_i,G]
$$
只用 $[B,Z_i]=0$，不需要 $[B,N_i]=0$。这里 $Y_i=Q^* Z_i Q$。两侧对 $\log p$ 作 Fourier 反演。左侧被积函数为
$-i(\operatorname{Ad}_{Z_i}-I)\alpha_t B/\sinh(\pi t)$。右侧 $G$ 对应 $k(u)\alpha_u B$，外边的 $K_p$ 给卷积和等距共轭，故取范数得到 (5)。这些计算可先在有限谱块间作。固定 $M$ 时左侧在零处有界，因 $\alpha_t Z_i$ 范数可微。右侧内交换子的可积性由 (4) 首式给出。按矩阵元积分并由连续性取所有 $t\ne0$ 即可。

置 $R=\max_i x_i(0)$，在任一固定近似中有限。由 (5) 和 (4) 首式，
$$
         y_i(t)\le\min(2,C_\beta'(1+R)|t|)
                    \qquad (|t|\le1).
$$
把此界代入 (4) 次式，对 $|t|>1$ 只用 $y_i\le2$。在 $1/(1+R)$ 处分开积分得到
$$
                   R\le L+C_\beta''(1+\log(1+R)).
$$
因此 $R\le C_\beta'''(1+L)$，与 $M$ 无关。这就证明近似中的前两式。

## 回到原转移

固定有限图，几何尾近似给 $V_M\to V$ 及 $T_M\to T$ 的范数收敛。因 $T$ 单射，固定 $t$ 时虚次幂及其伴随强收敛。极分解酉也双侧强收敛，可先在 $T^{1/2}$ 的像及 $V^{1/2}U$ 的像上用定义式。故 $y_i(t)$ 的上界传到真转移。对 $x_i(0)$，在 $Q_M$ 一侧读 $[N_i,Q_M B Q_M^*]$，对两端光滑向量取极限，得到真 $[X_i,B]$ 的同一上界。一般 $B$ 用各圆上的非负 Fejér 核卷积，不增大范数及各点导数界，取强极限即得前两式。

最后 $Z_i$ 和伴随保持 $\operatorname{Dom}H$，见[图域比较](feedback.md#从有界输入到型等式)。在该域的两个向量间对第二式在零处取导数，得到有界型 $[Z_i,[H,B]]$。因 $B$ 与 $Z_i$ 交换，这正是 $-[[H,Z_i],B]$。各项只把 $H$ 作用于端点向量或其一次 $Z_i^{\pm1}$ 移位，不要求 $B$ 保持图域。由此证明 (1)。
