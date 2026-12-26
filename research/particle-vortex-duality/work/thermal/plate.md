# 有限强度的带荷平面片检出真实缩放质量

**条件推导，待复核。** 三维最近邻自由 XY，$\beta_c=\beta_\chi$。只假设临界标准柱曲率一致有界。令 $R\to\infty$，$b_R\in[\beta_c/2,\beta_c]$，$R m_{\rm ax}(b_R)\to\mu<\infty$。用 $1/R$ 为格距。以下将[有限横宽的一荷能量](strip.md)变成有界空间支撑的带荷读数。要点是允许裸平面片的高能增长，仅在带有能量截断或正传播间隙的场合使用。与[电流交换子上界](commutator.md)合用的结论见[热流阈值](edge.md)。

## 平面片与上界

在时间零层取 $D_R=[-4r,4r]^2$，$r=K R$，$K\ge1$ 为固定整数。定义
$$
       L_R^\alpha=
          \frac{\exp(b_R\sum_{x\in D_R}\cos(\theta_{0,x}-\alpha))}
               {\mathbb E_{b_R}\exp(b_R\sum_{x\in D_R}\cos\theta_{0,x})},
       \qquad V_R=\int e^{i\alpha}L_R^\alpha\frac{d\alpha}{2\pi}.
$$
使用**每点有限强度 $b_R$**。$V_R$ 是带荷一的平面乘子。全格的正时间转移写成 $A_R$，平面用平稳真律的 $L^2$，见[整层 Markov 性](../../../ising-to-o-n/work/ising-ii/plane.md)。记 $H_R=-R\log A_R$，零转移谱取为无穷能量。

对 $1\le l\le R$，有
$$
        \|A_R^l V_R A_R^l\|
                     \le \exp(C_K R^2/l^2).
                                                                    \tag{1}
$$
给时间 $\pm l$ 两整层，中心加场的条件配分比在两层全对齐于 $\alpha$ 时最大。确实从零至现有强度积分[全对齐比较](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)。该处对数比至多为所加场与两层的混合压强，由[正交比较](../../../ising-to-o-n/work/lee/phase/angle.md#定理)及角度增场界，至多为 $2\log(2)$ 乘 $D_R$ 到两层的曲率。用半径 $\lfloor l/16\rfloor$ 小片覆盖 $D_R$，每片只须临界标准柱上界，共 $O_K((R/l)^2)$ 片。有界 $l$ 时可用 $\|V_R\|_\infty\le\exp(C_K R^2)$。上述条件估计先用于有限自由图上两层的任意测试，再传全格、用有限测试的稠密性即可。两侧乘任意单位平面向量，取绝对值后对其乘积用 Cauchy，得到 (1)。

记 $\Pi_{\le N}^{(R)}=\mathbf1_{H_R\le N}$，$N\ge1$。在 (1) 两侧撤去正传播，取 $l\asymp R N^{-1/3}$，若 $N>R^3$ 直接用上确界。于是
$$
    \boxed{\quad
        \|\Pi_{\le N}^{(R)} V_R\Pi_{\le N}^{(R)}\|
                               \le \exp(C_K N^{2/3}) .
    \quad}                                                         \tag{2}
$$
相同结论对伴随成立。给定任意正间隙的欧氏传递串可按此上界绝对求和。

## 荷一角的下界

设 $n\ge1$，在真空两点中一片在时间零，一片在时间 $n$。则
$$
             \boxed{\qquad
           \mathbb E_{b_R}[V_R(0)\overline{V_R(n)}]
                           \ge e^{-(n+2)E_{b_R}(r)} .
             \qquad}                                               \tag{3}
$$
实际上对两片各增加一枚独立角标签，各用强度 $b_R$ 连到本片各点。积分两个标签后，带荷分量的两点是两个标签的点积，乘以两份角平均增权的联合均值。后者至少一，因为各角平均具有非负余弦展开，Ginibre 适用。前者可以删边缩到时间 $[0,n]$、横截面 $D_R$ 的自由柱。两标签就是全固定柱上额外的首、末层，层内边为常数，故该点积恰为固定端角 Fourier 系数比 $b_1(n+2)/b_0(n+2)$。由[中间层接线](../../../ising-to-o-n/work/large-charge/bracket.md#下界与中心常数)此比至少为 $e^{-(n+2)E_{b_R}(r)}$。确实将长度 $a(n+2)$ 的柱每隔 $n+2$ 层分别接成自由角，端点点积只增大，接线后变成原比值的 $a$ 次方，取 $a$ 次根再送 $a\to\infty$。同一双标签表示还给任意相对空间位移下的两点**非负**。

## 共同的有限能量空间

说明一种同时保存任意带间矩阵元的取限。固定一份沿所取格距列的非主超滤，固定各坐标轴作时间时分别构造。对每个 $k\ge0$，取 $\Pi_k^{(R)}=\mathbf1_{[k,k+1)}(H_R)$ 像空间的 Hilbert 超积，再将所有这些像空间作 Hilbert 直和 $\mathcal H$。具体在每个带上取一致有界向量列，内积用原格内积的超极限，除去零范数后完备。带间一致有界的算子给出该直和的块。由[原格联合谱锥](../../../ising-to-o-n/work/xy-cft/modular/vector.md)在每个固定带上，物理支空间动量 $\mathbf P_R$ 一致有界，极限 $H,\mathbf P$ 的联合谱满足 $H\ge|\mathbf P|$。约定 $U(t,\mathbf x)=e^{i(tH-\mathbf x\cdot\mathbf P)}$，格点空间移动的符号取与之相符。每个带上，格点正时间步数除以 $R$、空间位移除以 $R$ 收敛时的传播和平移有对应指数极限。带端点在不同直和项上可给同一极限能量，不作端点谱投影连续性的假设。

记 $V$ 为 (2) 给出的带间矩阵，$\Omega$ 为原格真空列。还保留时空点流 $J_E^\alpha$，由[点流压缩 (1)](band.md#输入和格点结论)中 $R^2 B_\alpha$ 取带间极限，故
$$
       \|\Pi_i V\Pi_j\|\le e^{C_K(1+i+j)^{2/3}},\qquad
       \|\Pi_i J_E^\alpha\Pi_j\|\le C(1+i+j)^2 .                  \tag{4}
$$
$\Pi_k$ 指直和的第 $k$ 项。法向键占据的一步时间已由 $B_t$ 吸收，格距消失后无剩余宽度。反自伴的 $J_E^\tau$ 乘 $-\mathrm i$ 成为实时间 $J^0$，切向用原分量。每一串**严格正间隙**的欧氏矩皆由这些矩阵、$e^{-sH}$、空间平移重现。因为逐带读数有相同的格点式上界，正间隙压倒 (4) 的次指数增长，可先截到有限带再放开。零转移谱对已留一步的间隙无贡献。这里不把 $V$ 自身宣称为温和场。

## 真质量上方任意窄的谱窗

令 $V^*\Omega$ 表各带向量列，作有限能量截断时或乘任意正 $e^{-sH}$ 后为真正的向量。以 $\sigma_K$ 记各带的联合谱测度之和。由 (3)、[有限横宽比较 (1)](strip.md)及 (4)，每个 $u>0$ 和 $\mathbf y\in\mathbb R^2$ 有
$$
   F_K(u,\mathbf y)
       =\int e^{-uE-i\mathbf p\cdot\mathbf y}\,d\sigma_K(E,\mathbf p)
         \ge0,\qquad
   F_K(u,0)\ge e^{-u d_K},\qquad
          d_K=\mu+\frac{C}{K}\log(2+K\mu).
                                                                    \tag{5}
$$
特别 $d_K\to\mu$。任意 $\delta>0$ 有
$$
                \sigma_K\{E\le d_K+\delta,\ |\mathbf p|\le\delta\}>0 .
                                                                    \tag{6}
$$
为证这一较强的说法，$E>d_K+1$ 对 (5) 的贡献为 $O_K(e^{-u(d_K+1)})$，在 $u\ge1$ 用 $F_K(1,0)<\infty$ 即可。余下部分的空间频率至多 $d_K+1$，故其 Fourier 变换的实部在原点一固定小球内至少为该部分总量的一半。大 $u$ 时 $F_K(u,\mathbf y)\ge c e^{-u d_K}$ 在此球内成立。取一枚非负光滑函数 $\varphi(\mathbf p)$ 支于 $|\mathbf p|<\delta$，其逆变换非负且在原点严格正，例如小非负凸起与其反射的卷积。利用 (5) 在整个空间的非负性，得
$$
        \int e^{-uE}\varphi(\mathbf p)\,d\sigma_K
                                            \gtrsim_{\delta,K}e^{-u d_K}.
$$
若 (6) 失败，上式按 $F_K(1,0)$ 至多为 $O(e^{-u(d_K+\delta)})$，矛盾。

这份谱见证既未假定原格磁窗有非退化极限，也未将任意局部角读数纳入原有磁场生成的空间。下一步只用 $J,V,V^*$ 三点沿相邻时间的延拓。
