# 长波联合密度与高斯尾比值的逐阶修正

**条件定理，研究推导待复核。** 采用[全阶长波展开](series.md)的 $X$，假设统一临界标准柱界及同列原格物理磁质量趋于 $\mu\in(0,\infty)$。给定模梯度线性无关的 $k$ 枚实光滑紧支向量窗 $F_i$。设
$$
    Z_{L,i}=X(F_i(\cdot/L)),\quad B_i=\operatorname{curl}F_i,\quad
    \Sigma_{ij}=a_2\int B_i\cdot B_j,\quad
    M_L(z)=\mathbb E e^{z\cdot Z_L}.
$$
$\Sigma$ 正定。以 $p_L$ 表[联合密度](density-law.md)，$p_L^0$ 表中心高斯 $N(0,L\Sigma)$ 的密度。下文的多项式在复变量上用双线性延拓。

**结论。** 存在 $s_0>0$，使对任意整数 $N\ge1$，一致于 $s\in\mathbb R^k,\ |s|\le s_0$ 有
$$
     \boxed{\quad
       \frac{p_L(L\Sigma s)}{p_L^0(L\Sigma s)}
                    =\sum_{j=0}^N L^{-j}D_j(s)+O_N(L^{-N-1}).
                  \quad}                                             \tag{1}
$$
这里把[定阶局部积分](coefficient.md)在 $F=\sum z_i F_i$ 上求出，写成形式级数
$$
 \begin{aligned}
        \sum_{n\ge1}\frac{\kappa_{2n}(z\cdot Z_L)}{(2n)!}
              -\frac L2 z^{\mathsf T}\Sigma z
               &\ \sim\ \sum_{j\ge1} L^{1-2j} P_j(z),\\
             \exp\left(\sum_{j\ge1} L^{1-2j}P_j(z)\right)
               &\ =\ \sum_{j\ge0} L^{-j} A_j(z).
 \end{aligned}
$$
每个负幂只用有限个累积量。取
$$
        D_j(s)=\sum_{a+b=j}
            \frac{(-1)^b}{2^b b!}
           \left(\sum_{l,m}(\Sigma^{-1})_{lm}\partial_l\partial_m\right)^b
                    A_a(s).
$$
特别 $D_0=1$，置 $B_s=\sum s_i B_i$，有
$$
                  D_1(s)=-\frac{b_2}{2}\int|\nabla B_s|^2
                              +\frac{a_4}{24}\int |B_s|^4 .            \tag{2}
$$
这用的是[实虚指数矩和正谱](series.md)中的相同系数。主项和误差都相对于该点本已可能指数小的高斯密度。

## 在实偏置附近的联合生成函数

固定有限 $C_0$。选 $s_0$ 充分小。对实 $s,u$，$|s|\le s_0$、$|u|\le C_0\sqrt{\log L/L}$、$z=s+\mathrm i u$，有
$$
     e^{-L z^{\mathsf T}\Sigma z/2} M_L(z)
                           =\sum_{j=0}^N L^{-j} A_j(z)+O_{N,C_0}(L^{-N-1}).
                                                                         \tag{3}
$$
这里实部与虚部可以不共线。

为证，仍在[有限配对圈上先算](series.md#一枚圈的任意高次矩)。一圈对全部窗的读数记为向量 $w_\gamma$，$V$ 是原有限图总读数的协方差矩阵。设
$$
           S=\sum_\gamma w_\gamma w_\gamma^{\mathsf T}-V,\qquad
                           T_j=\sum_\gamma |w_\gamma|^j .
$$
对 $S$ 的每一项以 $F_i\pm F_l$ 极化，对 $T_{2j}$ 用有限维范数比较，得[中心矩及高次和 (4)–(5)](series.md#二次圈和的中心矩)
$$
                    \|S\|_p=O_p(L^{-1/2}),\qquad
                    \|T_{2j}\|_p=O_{j,p}(L^{3-2j})\quad(j\ge2)
$$
于每个固定有限 $p$。仍指先自由耗尽再送格距的上极限。对全部实 $|s|\le s_0$，
$$
       W_s=e^{-s^{\mathsf T}V s/2}\prod_\gamma\cosh(s\cdot w_\gamma)
$$
有统一二阶矩，由该文[二阶范数 (7)](series.md#扣除方差后的二阶范数)用于紧集 $\sum v_i F_i,\ |v|=1$。那里的常数只用固定支撑、二阶界和物理隙下界。

取事件 $\|S\|\le1,\ T_4\le1$。补事件概率任意逆幂小，且
$$
                 |W_z|\le e^{u^{\mathsf T}V u/2} W_s .
$$
由于 $V$ 趋于 $L\Sigma+O(1/L)$，在本页的频带上此指数只付 $L$ 的固定次幂。因此补事件即使乘 $W_z$ 仍有任意逆幂小的期望绝对值。好事件内每个 $|w_\gamma|\le1$；取 $s_0<1/4$，充分大 $L$ 后每个 $|z\cdot w_\gamma|<1$。这时普通 $\log\cosh$ 展开给
$$
 \log W_z=\tfrac12 z^{\mathsf T}S z
              +\sum_{j=2}^m c_j\sum_\gamma(z\cdot w_\gamma)^{2j}
              +O_m(T_{2m+2}).
$$
左端在好事件内一致有界，任意固定阶范数为 $O_p(L^{-1/2})$。对其指数采用[有限阶系数证明](series.md#从有限阶系数回到固定剂量)，截到总次数 $2m$ 后的误差为 $O_m(L^{-(m+1)/2})$。把保留系数的期望从好事件换回全图，只须用其余量任意高矩和补事件的概率界。所得正是扣协方差后生成函数的有限阶系数。送原格极限，对每个 $N$ 取 $m$ 充分大，再按[局部积分展开](coefficient.md#动量次数)换入 $L^{-1}$ 的各阶，得到 (3)。此处只用实 $s$ 的二阶圈表密度界；虚部带来的多项式代价由任意逆幂的小概率吸收。

## 频带外控制

对任意固定 $N$，有固定 $u_0>0$ 使
$$
        |M_L(s+\mathrm i u)|/M_L(s)
                 \le e^{-c L |u|^2}+C_N L^{-N}
                                    \qquad(|u|\le u_0) .              \tag{4}
$$
确实在同一好事件上，$\sum (u\cdot w_\gamma)^2\ge c L|u|^2$，而 $|u\cdot w_\gamma|\le1$。由[条件翻向的模比值](mills.md#任意多项式精度的中频抑制)逐圈相乘即得，补集在改权后仍为任意逆幂小。对 $|u|\ge u_0$，按[全频特征界及虚移](density-law.md#高实频上的固定虚移)，
$$
        |M_L(s+\mathrm i u)|/M_L(s)
                      \le \exp\{-c'\min(L|u|^2,(L|u|)^{3/2})\}
                                                                         \tag{5}
$$
在稍缩 $s_0$ 后成立。这里用[虚偏移平方比较](../shell/gram.md#虚偏移的平方比较)时，实相位取 $\sum u_i F_i$，虚偏移取 $\sum s_i F_i$。两个方向分别取单位球面上的紧集，前者所有窗非梯度。由 (3)–(5)，在积分 $M_L(s+\mathrm i u)$ 时，任何指定的相对逆幂精度都可把实频带截在 $C_0\sqrt{\log L/L}$，先取 (4) 中的阶数足够大再取 $C_0$ 足够大。

## 密度反演

对按 $s$ 倾斜后的概率密度作 Fourier 反演，在 $x=L\Sigma s$ 处换回原密度，
$$
             p_L(x)=(2\pi)^{-k}e^{-s\cdot x}
                  \int e^{-\mathrm i u\cdot x}M_L(s+\mathrm i u)\,du .
$$
取带外误差为 $O(L^{-N-1-k/2})M_L(s)$。代入 (3)，二次主项的交叉相位精确消掉 $e^{-\mathrm i u\cdot x}$，余下 $e^{-s\cdot x/2}$ 乘以 $e^{-L u^{\mathsf T}\Sigma u/2}$。带内误差相对高斯积分为 $O_N(L^{-N-1})$。有限多个保留多项式在带外的高斯尾同样可忽略。故所求比值是对 $U\sim N(0,L^{-1}\Sigma^{-1})$ 取
$$
                   \sum_{a=0}^N L^{-a}\mathbb E A_a(s+\mathrm i U)
                                 +O_N(L^{-N-1}).
$$
高斯偶矩给出的有限微分式正是 (1) 的 $D_j$。

## 单窗的尾比值

在 $k=1$ 记 $\Sigma=\sigma^2$，$\overline\Phi$ 为标准高斯上尾。取 $0<v_0<s_0\sigma^2/2$。对所有 $0\le v\le v_0$，
$$
 \boxed{\qquad
       \frac{\Pr(Z_L>vL)}{\overline\Phi(v\sqrt L/\sigma)}
                 =1+\frac{D_1(v/\sigma^2)}L+O_F(L^{-2}).
             \qquad}                                                  \tag{6}
$$
这改进[平滑估计 (1)](mills.md)。完整的相对误差 $O_N(L^{-N-1})$ 近似为
$$
            \sum_{j=0}^N L^{-j}
                    \mathbb E\left[
                    D_j\left(\frac{G}{\sigma\sqrt L}\right)
                        \ \middle|\ G>v\sqrt L/\sigma \right],
                         \qquad G\sim N(0,1).
$$
只需把 (1) 从 $vL$ 积到 $2v_0 L$，其外的真尾用 $s=2v_0/\sigma^2$ 处的实指数上界，高斯多项式尾直接估计。二者相对所除尾概率都指数小。为得 (6)，当 $w\ge0$ 时 $G^2-w^2$ 在 $G>w$ 条件下各固定阶矩一致有界。确实
$\overline\Phi(\sqrt{w^2+t})/\overline\Phi(w)\le e^{-t/2}$，在两积分从各自左端改变量即可。将 (2) 中的二次和四次项代入，条件平均与在 $v/\sigma^2$ 处取值相差 $O(L^{-1})$，即得 (6)。若 $a_4>0$，(6) 让一枚有旋测试的实尾比值同时读出二点的四次动量项和四点首项，两者有不同的剂量次数。
