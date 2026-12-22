# 大半径上的两份点窗响应

**研究推导，待复核。** 以下准备在[平方根半径](window.md)以外计算行方程中两项相反符号的费用。取同样的端点、平滑窗及 $F$。设
$$
       c_0\sqrt N\le R\le N^{3/5},\qquad c_0>0\text{ 固定}.
$$
沿用[局部收缩](contraction.md)的记号，唯独将许可窗改大，要求
$$
             \sigma(u)\le1,\qquad\|u\|_1\le N^{3/10}.               \tag{1}
$$
$u,v,w$ 表任意此类实窗。下文 $X\lesssim_* Y$ 允许右边多乘某个固定次的 $\log(2N)$。$R,N$ 以外的固定参数允许进常数。

取 $T=D(x,u)F^\circ,\ H=D(y,v)(T-\mathbb ET)$。记
$$
       M=\sup_{x,u}|A^F(x,u)|,\qquad
       M_2=\sup_{x,u,y,v}|A^T(y,v)|.
$$
有
$$
 \boxed{\begin{aligned}
      M&\lesssim_* N^{-1/4},\qquad
       \sup_{x\sim y,u}|A^F(x,u)-A^F(y,u)|\lesssim_* N^{-3/4},\\
      M_2&\lesssim_*N^{-3/16},\\
      \|\theta^H-z^H\|_\infty&\lesssim_* N^{-11/16}.
 \end{aligned}}                                                      \tag{2}
$$
特别 $z_j^H=z_j^{xu} A^F(y,v)+O(R^{-2})$，因为 $D(y,v)$ 的系数为零。系数与位置在[行方程](contraction.md#两层估计)里都要保留。以下均用 $L=b_0\mathcal L$。

## 改大许可窗

[局部热核测试](local.md)允许半径 $A\le N^{3/5}$。对于至多三份点窗的乘积读数 $J$，和[前文 (3)](contraction.md#两层估计)相同的证明给
$$
 \begin{aligned}
       \|\theta^J-z^J\|_\infty
           &\lesssim_* N^{-2/5}&&\text{至多三份},\\
       \|\theta^J-z^J\|_\infty
           &\lesssim_* N^{-9/20}&&\text{至多两份}.
 \end{aligned}                                                       \tag{3}
$$
确实在该文 (5) 及下方的 $h$ 表中只须将 $N^{1/4}$ 改为 $N^{3/10}$，与 $\rho$ 乘后是 $N^{-9/20}\log(2N)$。保持原有测试半径 $N^{1/5},N^{1/4}$ 即可。单行矩不变，直接取 $D(f,h)$ 的绝对值上界仍只要 $N$ 的固定次幂。

对 $T$，由 (3) 第二行和[中心化消项](contraction.md#一份点窗乘中心化磁窗)，
$$
       \|\theta^T\|_\infty\lesssim_* N^{-19/25}+\epsilon M.          \tag{4}
$$
具体地，写 $\omega_j=\mathbf1_{j=x}+|u_j|,\ \nu_j=(1+|j-x|)^{-1}$。投影后的行误差可用
$$
 \begin{aligned}
       e_j&\lesssim_* N^{-19/20}+\epsilon M\nu_j,\\
       h_j&\lesssim_* \rho\|\theta^T\|_\infty+
                                   \rho R^{-2}+\epsilon M\omega_j .
 \end{aligned}                                                       \tag{5}
$$
这里 $N^{-19/20}$ 来自 $\epsilon N^{-9/20}$，两份点窗的主项保留 $\nu_j$。半径 $A=N^{19/50}$ 给 $A^{-2}=N^{-19/25}$，$C\rho A$ 可吸收。$z^T$ 只有平滑窗的主项。

## 一行及其一阶差分

用 (4) 代入[单行估计 (2)–(4)](window.md#只加热一行)对 $F$ 的证明。此时
$$
       e\lesssim_* N^{-63/50}+N^{-1}M,\qquad
       h_*\lesssim \rho(\|a\|_\infty+R^{-2}).
$$
那里 (3) 第二行的 $N^{1/4}$ 改为 $N^{3/10}$，此项仍满足 $\rho N^{3/10}\sqrt A=o(1)$。取 $A=\sqrt N/\Lambda^k$，$k$ 取足够大的固定数，先吸收第一行的 $h_*$，于是
$$
       \|a\|_\infty\lesssim A^{-2}+e\sqrt A,\qquad
              M\lesssim A^{-1/2}+A^2 e.
$$
这里 $A\le R$，投影项的行估计仍为 $O(R^{-1/2})$。$A^2/N=\Lambda^{-2k}$ 可吸收上面 $e$ 估计中原有的固定对数幂。故
$$
           M\lesssim_* N^{-1/4},\qquad
           e\lesssim_*N^{-5/4},\qquad
           \|a\|_\infty+\|\theta^F\|_\infty\lesssim_* N^{-1}.
$$

直接在 $A^F$ 的行方程对第一点用两根近邻热核之差。源除了上述误差外，还包括 $K_{ij}$ 乘 $O_*(N^{-1})$ 的系数，以及 $f_i K(h,v)$ 等至多 $O(R^{-5/2})$ 的项。记 $l=\sqrt{1+t}$，两根近邻热核之差的一次范数和 $\sigma$ 范数分别至多 $C/l,C l^{-3/2}$。至时间 $N$，终值付 $O(N^{-3/4})$，积分至多
$$
        C\Lambda^{C'}\int_0^N
                   (N^{-1}l^{-3/2}+N^{-5/4}l^{-1})\,dt
                     \lesssim_* N^{-3/4}.
$$
这就证明 (2) 第一行。也得到
$$
        |A^F(i,j)|\lesssim_* N^{-3/4}\min(|i-j|,\sqrt N)             \tag{6}
$$
因为 $A^F(j,j)=0$。

## 乘第二份点窗

由 (4) 有 $\|\theta^T\|_\infty\lesssim_* N^{-3/4}$。对 $A^T$ 用单行积分至半径 $A=N^{3/8}$。终值及 $K$ 乘数的费用为
$$
             O_*\left(A^{-1/2}+N^{-3/4} A^{3/2}\right)
                          =O_*(N^{-3/16}).
$$
平滑窗源的费用至多 $C A^2 R^{-5/2}$。对 (5) 中一致的误差，费用至多
$$
        C\Lambda^{C'} A^2(N^{-19/20}+N^{-3/2+3/10})
                              \lesssim_* N^{-1/5}.
$$
而 $\nu_j,\omega_j$ 关于任一热核的均值分别至多 $C/l,C l^{-5/2}$，见[局部平均](local.md)。所以其余费用至多
$$
        C\Lambda^{C'}\epsilon M(A+N^{3/10})\lesssim_* N^{-3/8}.
$$
这就得到 $M_2$ 的界。

最后对 $H$ 写行误差表，令 $\omega,\nu$ 对两份点窗求和。非线性项要估
$\theta_j^{D(j,w)(H-\mathbb EH)}$。按 (3) 第一行，主项外至多付 $O_*(N^{-2/5})$。新点窗系数为零，旧点窗系数的绝对值均至多 $M_2$，因为
$$
   |\mathbb E[D(j,w)(T-\mathbb ET)]|\le M_2,\qquad
   |\mathbb E[D(j,w)D(y,v) F^\circ]|\le M_2 .
$$

在梯度误差中，微分某一份点窗后所得 $W$ 是 $T-\mathbb ET$ 或 $D(y,v) F^\circ$。故 $|\mathbb EW|\le M$ 且
$$
       |\mathbb E D(i,d)W|\le M_2
$$
对任意点 $i$ 及许可窗 $d$ 成立。展开 $C=g+\epsilon D$，对于被微分的有序窗对 $(q,d)$，一次项在第 $j$ 行第 $w$ 列的费用至多
$$
            C |q_j|\epsilon M_2\|w\|_1 ,
$$
其中 $\mathbb E D(w,d) W$ 逐行求和，$g(j,w)$ 也可以按一次范数计。二次项用两根点腿的矩，至多付 $C |q_j|\epsilon^2$。把 $g$ 换成 $K$ 的确定误差多出 $M$ 因子。

所以，令 $a=(b_0/b)(\theta^H-z^H)$，行误差可以取
$$
 \begin{aligned}
     e_j&\lesssim_* N^{-9/10}+\epsilon M_2\nu_j,\\
     h_j&\lesssim_* \rho(\|a\|_\infty+R^{-2}+M\nu_j)
          +(\rho M N^{3/10}+\epsilon M_2)\omega_j .
 \end{aligned}
$$
取 $A=N^{11/32}$。终值付 $O_*(N^{-11/16})$，$N^{-9/10}\sqrt A$ 比它小。$\epsilon M_2\lesssim_* N^{-11/16}$ 在 $e$ 表乘 $\nu_j$，在 $h$ 表乘 $\omega_j$，两者都只付常数。$\rho M N^{3/10}\lesssim_*N^{-7/10}$ 也可接受。吸收 $C\rho A\|a\|_\infty$ 后即得 (2)。
