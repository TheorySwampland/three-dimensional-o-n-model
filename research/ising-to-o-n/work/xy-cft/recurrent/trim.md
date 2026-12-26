# 只删去标记簇内的近腿

**研究推导，待复核。** 采用[任意固定阶范数](chaos.md)的三维临界自由 XY、$29/20$ 普通过去界及当前磁单位。使用[有序簇](ordered.md)的上环境 $\xi=(r,\omega)$，其边缘就是原律，$C_\xi(i,j)=r_i r_j\mathbf1_{i\leftrightarrow j}$。以 $\mathbb E_s$ 表给定 $\xi$ 后只取水平簇的独立符号。令 $t\ge0$，$k=t^2 w G w$，$Z_k=\det(1-Gk)^{-1/2}$，其中 $G=G_R$。以 $P(X)$ 表至多两枚固定宽窗的水平磁乘积，允许空积。

取[该文 (3)](chaos.md#结论)的两类表 $V_{ij}$，定义
$$
   \Psi_{ij}=Z_k^{-1}\mathbb E_s[P(X)\Phi_{V_{ij}}(twX)]\ge0 .
$$
给定 $1/R\le\delta\le1$，令 $N=B_\delta(i)\cup B_\delta(j)$。在 $i,j$ 同簇时，将该簇中落在 $N$ 内的水平自旋换成零，余处不改，不同簇时全不改。写 $X^-$ 为这份自旋，$\Psi^-_{ij}$ 是把 $P$ 和 $\Phi$ 中的 $X$ 一起换成 $X^-$ 所得的条件读数。这是读数中的截断，不改变环境的律。

## 结论

固定偶数 $p\ge2$。只要 $t\|\sqrt w G\sqrt w\|$ 小于一枚仅依赖 $p$ 的正常数，就有
$$
 \begin{aligned}
  0&\le \Psi^-_{ij}\le\Psi_{ij},\qquad
                  \|\sup_{ij}\Psi_{ij}\|_p\lesssim_p1,\\
  \|\sup_{ij}(\Psi_{ij}-\Psi^-_{ij})\|_p
            &\lesssim_p \delta^{1/2},                                \tag{1}\\
  \mathbb E[C_\xi(i,j)(\Psi^-_{ij})^p]
            &\lesssim_p (1+G_{ij})\delta^{-2\rho}
                                      N_{4p}(V_{ij})^{p-2},
                      \qquad \rho=31/20 .                           \tag{2}
 \end{aligned}
$$
最后一项的 $N_{4p}$ 在纯高斯输入中计算。特别地，(2) 没有原格同点的 $\sum_x G(i,x)^2$。若只删去 $N$ 中整个场，(1) 的证明不会给同样的结论。

## 每个簇的质量和势

写 $\mu_C(dx)=\mathbf1_{x\in C}r_x\,dx$，其中 $dx$ 含格点体积元。在固定紧盒内，存在对每个固定 $q<\infty$ 有一致 $q$ 次矩界的随机常数 $B\ge1$，使
$$
 \begin{aligned}
   \mu_C(B_l(x))&\le B l^{3-\rho/2-1/20},\qquad 1/R\le l\le1,\\
    \int_{B_\delta(i)\cup B_\delta(j)} G(x,y)\,\mu_C(dy)
             &\lesssim B\delta^{3-3\rho/2-1/20},\qquad
       \|G(wX)\|_\infty+|X_f|\le B .
 \end{aligned}                                                       \tag{3}
$$
对第一式，任一格胞 $D_l$ 上 $\max_C\mu_C(D_l)^2\le\mathbb E_s X_{\mathbf1_{D_l}}^2$。用 Jensen 和 Wick，$q\ge2$ 时该最大质量的 $q$ 范数至多为 $C_q l^{3-\rho/2}$，二点上界为 $C(|x-y|+1/R)^{-\rho}$。对二进网格所有格胞并界，每档损失 $l^{-3/q}$。先取足够大矩阶，再对小于给定半径的各档求和，即得第一式。第二式在 $x$ 的 $O(\delta)$ 近区用第一式分档，远区用总质量和 $\delta^{-\rho}$。

对最后一式，$G(x,\cdot)$ 在紧盒内有一致的 $L^{3/2}$ 界，且当 $x,x'$ 相距 $l$ 时
$$
           \|G(x,\cdot)-G(x',\cdot)\|_{3/2}
                                 \lesssim l^{2-\rho}.
$$
在两中心的 $O(l)$ 近区直接积分，其余用[原格分离差分](../../ward/flux/chart.md#结论)，每个半径 $s$ 的档多付 $l/s$。由 Young，测试窗 $F$ 有 $G(F,F)\lesssim\|F\|_{3/2}^2$。因此 $G(wX)$ 的点值和差值由 Wick 在每个固定矩阶分别付常数和 $C_q l^{2-\rho}$。在二进网格逐层比较相邻点，取高阶矩吸收每档的点数即可。对 $P$ 的每个因子 $X_f$ 都只需 Wick。这里 $B$ 可同时读取簇和符号。

## 删腿之差

因 $P$ 和 $V_{ij}$ 均有非负系数，每次对符号平均后只剩偶簇表，去掉任何指定位置的读数只减小期望。估计差时可以将 $V_{ij}$ 放大到 $W_{ij,F}-G_{ij}W_F$ 或 $W_{ig}$，记为 $V^+_{ij}$。这是逐项放大。$F$ 是固定的宽窗表，$g$ 也是宽窗。

对任意实输入 $h$，$\Phi_{V^+_{ij}}(h)$ 是 $e^{\langle h,G h\rangle/2}$ 乘一个多项式。每枚外腿或按 $G$ 配对，或取 $Gh$ 的窗值。因为 $i,j$ 互配已删，配对常数一致有界。用 $h=twX$、$h^-=twX^-$，(3) 给
$$
  \|G(h-h^-)\|_\infty+|P(X)-P(X^-)|+
           |\langle h,Gh\rangle-\langle h^-,Gh^-\rangle|
                 \lesssim (1+B)^2\delta^{1/2}.
$$
二次型差用 $\|h-h^-\|_1$ 与 $\|G(h+h^-)\|_\infty$。故
$$
 \big|P(X)\Phi_{V^+_{ij}}(h)-P(X^-)\Phi_{V^+_{ij}}(h^-)\big|
   \lesssim \delta^{1/2}(1+B)^m
          \big(e^{\langle h,Gh\rangle/2}+e^{\langle h^-,Gh^-\rangle/2}\big)
$$
对固定 $m$ 成立。对每个 $i,j$ 先在符号条件平均中用 Cauchy。第二个指数的条件二次矩至多为第一个的条件二次矩，仍用非负系数及偶簇。因此可在取完条件平均之后对 $i,j$ 取上确界。第一个指数除 $Z_k$ 后有任意预定固定阶的一致矩，只须减小 (1) 中的算子半径。事实上用水平 Wick 上界后得高斯矩，由[二次迹控制](chaos.md#减去高斯导数)即可。由此证 (1)，无差的上确界同理。

## 近区禁配

固定 $i,j$ 与 $I$，令 $M^-_\xi(I)=\mathbb E_s X^-_I$。有
$$
 \begin{aligned}
   \mathbb E[C_\xi(i,j)M^-_\xi(I)]\le
       G_{ij} W(I)+
       \sum_{\substack{r\ne s\in I\\x_r,x_s\notin N}}
          G(i,x_r)G(j,x_s) W(I\setminus\{r,s\}).                   \tag{4}
 \end{aligned}
$$
事实上非零时 $i,j$ 同簇，添入这两枚标号后每簇仍有偶数枚，而且 $N$ 内的 $I$ 标号均不在此簇。按[偶簇接回有源流](cluster.md#从偶簇接回有源流)，所有实际开迹两端均在各自同一簇中，故 $i,j$ 只能互配或各向 $N$ 外的一枚标号配对。放开其余簇条件，每份指定端点配对的权至多是各 $G$ 的乘积。该证明只使用每簇源数为偶及同簇内的连路，故适用于这里的限制，不产生依赖 $|I|$ 的乘子。

对 $\Psi^-_{ij}$ 的 $p$ 次幂先用符号 Jensen。所得幂级数是
$$
        T(x)=Z_k^{-p} P(x)^p\Phi_{V_{ij}}(twx)^p
$$
在 $X^-$ 上的读数。它的系数非负。写 $q_i(x)=G(i,x)\mathbf1_{N^c}(x)$，$\eta$ 是协方差 $G$ 的中心高斯。逐项用 (4) 得
$$
 \mathbb E[C_\xi(i,j)(\Psi^-_{ij})^p]\le
            G_{ij}\mathbb E T(\eta)+\mathbb E\partial_{q_i}\partial_{q_j}T(\eta).
$$
每个方向导数至多付 $C\delta^{-\rho}$，若作用在 $\Phi$ 上，除去此费用即多一枚宽窗。每个乘积中至少 $p-2$ 份 $\Phi$ 未受影响，余下至多两份用[固定位置的一致界](chaos.md#两枚固定位置的例外体积)。$tw\eta$ 的协方差为 $k$，各项用 Hölder 即得 (2)。
