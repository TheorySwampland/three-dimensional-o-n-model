# 平面最低部分的首窗与低扭度上界

**研究推导，待复核。** 取[平面单轴逆](plane.md)的 $\mathfrak u_m$，$m\to+\infty$，按奇偶性取相应单位矩阵 $X$。记 $d\nu_m=m^{-9/2}d\mathfrak u_m$。存在 $\gamma>0$ 使下式对任意固定 $0<a<1$、$I=(6-a,6+a)$ 成立，
$$
 \boxed{\begin{aligned}
        \nu_m(I)&=128\sqrt\pi+O(m^{-1/2}),\\
        \int_I(\tau-6)d\nu_m
            &=-\frac{24576}{\pi^{7/2} C_T}\frac1m
                                       +O(m^{-1-\gamma}),\\
        \int_I(\tau-6)^2d\nu_m+\nu_m([1,6-a])
            &=O_a(m^{-1-\gamma}).
 \end{aligned}}                                                      \tag{1}
$$
误差在本场对单位 $X$ 一致。这里仍是平面一条复降轴的核，下一步才改为[真正的三维初级](primary.md)。

## 双零测试下可以解冻

沿用[双零多项式](shift.md#随-l-缓慢增加的双零多项式)中 $n=0$ 的 $P_N,Q_N$ 及 $y=e^{-\tau},\ y_j=e^{-6-2j}$。取 $N=\lceil M\sqrt{\log m}\rceil$，$M$ 固定充分大。令 $R=P_N,Q_N,(y-y_0)Q_N$，$g(\tau)=r_0^\tau R(e^{-\tau})$。取固定 $r_0<r_1<1$ 皆足够小，保证[扭度变换](transform.md)各级数在 $r_1$ 仍绝对收敛并留有余量。

先对冻结测度 $\widehat\mu_m$ 用[冻结式 (5)](plane.md#冻结后在圆上先相消)。与[双零测试 (4)](shift.md#随-l-缓慢增加的双零多项式)相同，逐项用 $r=r_0e^{-j}$ 取有限线性组合，得到
$$
     \int g\,d\widehat\mu_m
       =\{P_{m,0}+K_4\alpha_0/m\} g(6)
             -K_4\beta_0 g'(6)/m+O(m^{-1-\kappa+o(1)}).
                                                                    \tag{2}
$$
$P_{m,0}$ 是冻结式的断开系数，$\alpha_0,\beta_0$ 为[应力变换](transform.md)的首项系数。对于 $P_N$，两项本来为零。这里 $N$ 项之外的根分别有 $e^{-cN^2}$ 的上盖，已取足够大 $M$ 吸收。

接着给未作逆运算的平面频率 $0\le k\le m$ 上盖，
$$
 \begin{aligned}
    \int r_1^\tau d\mathfrak a_k&\le C(1+k)^5,\\
    \int r_1^\tau P_N(e^{-\tau})\,d\mathfrak a_k
                  &\le e^{C N} (1+k)^{4-\kappa}.
 \end{aligned}                                                       \tag{3}
$$
$k\ge1$ 直接用[平面粗式](plane.md#冻结后在圆上先相消)及同一个双零消减，有界 $k$ 包括零时直接用 $P_N$ 上确界及正距配对。第二行的尾上界中有 $(1+k)^5e^{-cN^2}$，因 $k\le m$ 仍可统一吸收。负频率由 (1) 定义中的 $w\leftrightarrow w^{-1}$，$\int r_1^\tau d\mathfrak a_{-k}=r_1^{2k}\int r_1^\tau d\mathfrak a_k$。

在[三角逆 (2)](plane.md#三角逆)中先处理 $2n\le m$ 的项。对 $n\ge1$，[导数界 (3)](plane.md#冻结权与半幂抵消)给
$$
     |d_n(m+\tau/2)-d_n(m+3)|\le C n^{-1/2} m^{-2}|\tau-6|.
$$
$2n=m,\ \tau=0$ 时应将真空的系数当成零，这与显式公式一致。又对 $\tau\ge0$，
$$
     |\tau-6|\,|g(\tau)|
            \le e^{CN} r_1^\tau \sqrt{P_N(e^{-\tau})}.
$$
确实 $|\tau-6|\le C(1+\tau)|y-y_0|$，$Q_N$ 的其它根以及归一化分母的总上盖为 $e^{CN}$，余下的线性因子用 $(r_0/r_1)^\tau$ 吸收。由 (3) 和 Cauchy，解冻的误差至多
$$
    C m^{-9/2}\sum_{1\le n\le m/2}
       \frac{e^{CN}(1+m-2n)^{(9-\kappa)/2}}{\sqrt n\,m^2}
                   =O(m^{-3/2-\kappa/2+o(1)}).
$$
而 $2n>m$ 的额外项按 $|d_n(b)|\le Cn^{-3/2}$ 及负频率的指数上盖，总共至多 $e^{CN}O(m^{-6})$。因此式 (2) 对正测度 $\nu_m$ 本身也成立，必要时把 $\kappa$ 降到小于 $1/2$。

## 局部化到六

对 $P_N$ 用 (2) 的零主项及 $\nu_m\ge0$，如[谱窗截断](shift.md#由正测度回到截断窗)得到
$$
     \int_{[1,7]}(\tau-6)^2\,d\nu_m
                            \le m^{-1-\kappa+o(1)} .
$$
因为这个区间只有一个根，其余根的代价至多 $e^{CN}$。另两项在 $I$ 之外以 $e^{CN}P_N$ 上盖，在 $I$ 内按 $g(6)+(\tau-6)g'(6)$ 展开，余量由该二次矩吸收。同样的两阶三角消元得到 (1) 的头两式，所用常数为
$$
       P_{m,0}=128\sqrt\pi+O(m^{-1/2}),\qquad
       K_4\beta_0=\frac{16}{3\sqrt\pi}\frac{4608}{\pi^3 C_T}
                                  =\frac{24576}{\pi^{7/2} C_T}.
$$
整个论证只在解冻后使用非负性，冻结的有限符号组合本身无需非负。
