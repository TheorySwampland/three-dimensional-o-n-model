# 非均匀标量改键下的二点算子

研究推导，待复核。三维偶周期立方图，各向同性单位球面，$N\ge2$，实逆温在正紧区间。$G_{ij}=\langle X_i X_j\rangle_0$ 为单分量零场二点，$s$ 为行和。沿 $X$ 轴加齐次实场 $h$，记
$$
     L=\lim_{h\downarrow0}\frac{\langle(X_i+\mathrm iY_i)^2\rangle_h}
                                {h\langle X_i\rangle_h},\qquad
                         R=L^{11/6}.
$$
$L$ 与[平均开迹步数](duration.md)相当，特别有统一正下界。

## 结论

对 $1<d<\infty$ 且 $|1/d-1/2|<1/24$，$d'=d/(d-1)$，有
$$
    \boxed{\qquad
      \sum_e|\partial_{J_e}(f^{\mathsf T}G g)|
             \le C_d s R\|f\|_d\|g\|_{d'} .
         \qquad}                                                     \tag{1}
$$
各边上的 $J_e$ 为通常标量铁磁键，导数在齐次图取值。即使各边按不同符号改动，$\dot G$ 在二范数及上述邻域内也有体积无关的算子界。这里并未把逐项绝对值搬入二点核内部。[齐次改键的 Fourier 估计](slope.md)只对平移不变改动给出二范数界。

证明的关键是以下不等大小集合的估计。任意 $0<\theta<1/24$，若 $0\le p,q\le1$，$a=\sum p_i\le b=\sum q_i$，则
$$
       \sum_e|\partial_{J_e}(p^{\mathsf T}G q)|
                 \le C_\theta s R\sqrt{a b}(a/b)^\theta .            \tag{2}
$$
两表可有重叠。集合估计特指取两张指示函数的情形。

## 同一方向的频率矩

以下沿用[独立荷源的约定](profile.md)，先令 $p,q$ 严格正。用 $\mathbf1$ 表示全一表。定义
$$
            F_r(p,q)=\sum_{\rho>0}\frac{n_\rho}{\rho^{2+r}},
$$
$n_\rho$ 为 $Z(zp,zq)$ 在 $-\mathrm i\rho$ 的根重数。$F_r$ 关于两张表对称，由 $Y\mapsto-Y$ 得到。对 $0<r<6/5$，有
$$
                   F_r(\mathbf1,\mathbf1)\le C_r V s R^r .           \tag{3}
$$
确实 $V$ 为点数，两表皆一时物理场为 $2z$。在正实场 $h$ 记 $W(h)=\langle X_i\rangle_h/h$。按[场强损失的证明](slope.md#从正场得到高阶导数)，
$$
          0\le s-W(h)\le C s\min(1,(h R)^{6/5}).
$$
具体地，在 $h\le c/R$ 从该文 (4) 二分求和，较大场仅用 Lee–Yang 乘积。在同一乘积下，
$$
       F_r(\mathbf1,\mathbf1)
           =c_r V\int_0^\infty(s-W(h))\frac{dh}{h^{1+r}},
$$
其中 $c_r>0$，逐项代换 $h=2\rho t$ 即得。因此有 (3)。

## 两个方向的矩阵表示

取[两荷稳定多项式逼近](../../../ising-to-o-n/work/continuity/cone-source.md#平面荷的逼近系数) $Z_m$，归一化 $Z_m(0,0)=1$。每个逼近都有正负总荷平衡、系数非负、点的平移对称和两荷交换对称。这可以在所引构造中取每点相同的次数，所有常系数微分算子彼此交换。记 $F_{r,m}$ 和 $H^+_{r,m}$ 为用此多项式取的频率矩，后者如 [两张表的定义](profile.md#结论)。

对固定 $q$，有实对称矩阵 $A,B$，满足
$$
       Z_m(u\mathbf1+v p,q)=\det(I+u A+v B),\qquad
                            0\le B\le A .                            \tag{4}
$$
这里允许每组方向分别选取矩阵，不要求全部方向能同时表示。因 $0\le p\le1$，可先取 $p$ 和 $\mathbf1-p$ 两个非负方向，及第三个方向 $1/q$ 放在倒数变量中。所引构造把 $Z_m(x,1/y)$ 乘 $\prod_i y_i^{k_i}$ 后得到三组方向上的齐次实稳定多项式。沿仅有第三变量的方向取值严格正，故沿该方向双曲，允许先加严格正的小量再由极限得实根。用[三元确定表示](stable.md#实盒到复盒)所引的 Helton–Vinnikov 定理，归一化第三个矩阵为 $I$。另两个矩阵半正定，因为相应的一元多项式在正半轴没有根。两矩阵之和取作 $A$，对应 $p$ 者取作 $B$，即得 (4)。

由总荷平衡，
$$
 \begin{aligned}
     Z_m(z p,z q)&=\det(I+z^2 B),\\
     \sum_i m_{i,m}^+(z)
            &=z\operatorname{tr} A(I+z^2 B)^{-1}.
 \end{aligned}
$$
第二式只需先作 $Z_m(z p+t\mathbf1,zq)=Z_m(z^2p+zt\mathbf1,q)$ 再对 $t$ 微分。于是对 $r>0$，
$$
       F_{r,m}(p,q)=\operatorname{tr} B^{1+r/2},\qquad
       H^+_{r,m}(p,q)=\tfrac12\operatorname{tr} A B^{r/2}.           \tag{5}
$$
$1/2$ 来自两个对称根各取一个。$\operatorname{tr}B$ 趋于 $2p^{\mathsf T}G q$，由零点的二阶系数可见。固定图及正表时各频率矩也收敛。给定频率截断后，由小圆积分可对合并的根传留数，所有单点留数非负。远处的尾部用 $\rho^{-r}$ 乘以二次倒数和，后者由 $\operatorname{tr}B$ 或 $\operatorname{tr}A$ 一致控制。此处也可直接从 (5) 的谱和读取尾界。

## 先压缩一张表

第一个矩阵估计为
$$
     F_r(\mathbf1,q)=F_r(q,\mathbf1)
               \le \frac b V F_r(\mathbf1,\mathbf1) .                \tag{6}
$$
在 (4) 中先把第二张表取为全一，第一张取为 $q$。令 $t=1+r/2>1$，用 $B=A^{1/2}C A^{1/2}$，$0\le C\le I$。在 $A$ 的核上令 $C=0$。由 $x^t$ 的凸性，
$$
       \operatorname{tr} B^t
         =\operatorname{tr}(C^{1/2} A C^{1/2})^t
         \le\operatorname{tr} C A^t=\operatorname{tr} B A^{t-1}.
$$
确实取中间矩阵的本征基，每个本征值是 $A$ 的本征值及零的凸组合，逐项 Jensen 即可。由逼近式的平移对称，
$$
    \operatorname{tr} B(I+uA)^{-1}
          =\frac bV \operatorname{tr} A(I+uA)^{-1}.
$$
这是在齐次 $u\mathbf1$ 处分别沿 $q$ 和全一作对数微分。因两侧每个谱投影上的权也相等，$\operatorname{tr} B A^{t-1}=(b/V)\operatorname{tr}A^t$。传极限证得 (6)。注意这里没有将 $B^2$ 识别为沿逐点平方表的矩阵。

## 再用另一张表的大小

恢复 (4) 的两张原表，取 $1<r_0<6/5$。由 $B\le A$、(5)、(6) 和 (3)，先有
$$
         H_1^+(p,q)\le\tfrac12 F_1(\mathbf1,q)\le C s R b .
$$
首步例如在 $A$ 本征基上用根号的凹性。交换两表即得 $H_1^-(p,q)\le C s R a$。进一步，在 $A$ 的本征基上写本征值 $x_i$ 和 $B$ 的对角元 $y_i$，有
$$
 \begin{aligned}
    \operatorname{tr} A B^{1/2}
       &\le\sum_i x_i\sqrt{y_i}
        \le(\operatorname{tr} A^{3/2})^{1/2}
                             (\operatorname{tr} A^{1/2}B)^{1/2},\\
    \operatorname{tr} A^{1/2} B
       &\le(\operatorname{tr} B)^{1-1/r_0}
                      (\operatorname{tr} A^{r_0/2}B)^{1/r_0}\\
       &\le(\operatorname{tr} B)^{1-1/r_0}
                      (\operatorname{tr} A^{1+r_0/2})^{1/r_0}.
 \end{aligned}
$$
首行分别是 Jensen 及 Cauchy，次行是 Hölder。由 $2p^{\mathsf T}Gq\le 2 s a$，传到原图后
$$
           H_1^+(p,q)
                \le C_{r_0}s R\, b (a/b)^{(1-1/r_0)/2}.             \tag{7}
$$
[逐根比较 (1)](profile.md#结论)中的两项平滑代价都不超过 $C s a$，因为 $K$ 的行列和有统一上界。代入便得 (2)，其中 $\theta=(1-1/r_0)/4$。$r_0$ 可任取小于 $6/5$ 的数，故覆盖声明的整个范围。最后按连续性容许两张表有零值。

## 从集合估计到算子估计

将实表按正负部拆开，只需考虑非负表。取 $\|f\|_d=\|g\|_{d'}=1$。在 $2^k\le f_i<2^{k+1}$ 和 $2^l\le g_i<2^{l+1}$ 的两层上，令点数为 $a_k,b_l$，写
$$
             A_k=2^{kd}a_k,\qquad B_l=2^{ld'}b_l .
$$
两列之和各不超过一。先按 $2^{k+1}$ 和 $2^{l+1}$ 归一化每一层，在 (2) 里各总和与相应的点数相当。因此除去 $C_\theta s R$ 后，这一对层的费用至多为
$$
    A_k^{1/d} B_l^{1/d'}
                  \min(a_k/b_l,b_l/a_k)^{\eta},
       \qquad \eta=\theta-|1/d-1/2|>0 .
$$
忽略空层。固定足够小的 $\delta>0$，$\delta<\min(\eta,1/d,1/d')$。当 $k d\ge l d'$ 时，用 $(a_k/b_l)^\delta$ 放大最小值的幂，得到
$$
           2^{-\delta|k d-l d'|}
                       A_k^{1/d+\delta} B_l^{1/d'-\delta}.
$$
反向区域交换 $\delta$ 的符号。两项幂次之和均为一，用加权算术平均上估后，对 $k,l$ 求和。指数核的行和、列和均有界，因此总费用有统一上界。复表拆实虚两部即可。这证明 (1)。

## 任意矩阵改键

(1) 也控制所有分量的二点对一般矩阵键的一次微分，允许单点二次项。具体地，对固定的四个分量 $r,a,c,d_0$，有
$$
     \sum_{e=(k,l)}
       \left|\sum_{i,j} f_i g_j
          \operatorname{Cov}(s_i^r s_j^a,s_k^c s_l^{d_0})\right|
             \le C_d s R\|f\|_d\|g\|_{d'} .
$$
确实按[三对收缩 (5)](mixed.md#从混合荷读出普通键)，协方差是
$L_{ij;kl}=P_{ij|kl}-G_{ij}G_{kl}$ 和 $P_{ik|jl},P_{il|jk}$ 的线性组合。标量改键恰给 $N L_{ij;kl}+P_{ik|jl}+P_{il|jk}$，$k=l$ 时此和为零。另两项非负，且和不超过
$$
                         (G_{ik}+G_{il})(G_{jk}+G_{jl}).
$$
此式只用两荷稳定性，对 $N=2$ 也适用。对边求和、用 Hölder 及 $G$ 的行列和，代价至多 $C s^2\|f\|_d\|g\|_{d'}$。由 $L\ge c s^{9/14}$，这项可吸收。消去 $L_{ij;kl}$ 即得结论。这里绝对值在两张表求和之后，仍与[保留输出点绝对值](mixed.md#零场下任意矩阵键的一阶响应)的版本不同。
