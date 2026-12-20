# 一个固定场点与均匀小场的比值梯度

取[整片边观测](observation.md)及[单源等价性](equivalence.md)的温带假设和通道。任意有限组普通边记录记为 $\omega$，以 $\mu$ 表示在原零场下的分布。写 $F^\omega(i,y)$ 为观测后零场点积，$m_i^\omega(h)$ 为同一观测图上的均匀正场磁化。只有原点位接场。这里的均匀场可以在给出记录之后用于同一改图；记录本身仍按原零场抽取。

## 结论

令 $R\ge2$，$h=R^{-5}$，$e=ij$ 为任一原近邻键，$R/2\le |i-y|_\infty\le2R$。则
$$
 \boxed{\quad
 \int_a^b\mathbb E_\mu
  \frac{\min(m_i^\omega(h),m_j^\omega(h))}{M_\beta(h)}
  \left|\log\frac{F^\omega(i,y)}{F^\omega(j,y)}
           -\log\frac{m_i^\omega(h)}{m_j^\omega(h)}\right|\,d\beta
                       \le C R^{-1/10}.
 \quad}                                                            \tag{1}
$$
$M_\beta(h)$ 是未观测时的均匀磁化。常数与给出记录的边数及位置无关，允许靠近两个端点的边都被观测。此处给出研究推导，待复核。

## 齐次图上的尖点场预算

记 $M=M_\beta(h)$，$X_i=\cos\theta_i$，$C_e=s_i\cdot s_j$，在未观测的齐次正场图上置
$$
   B_\beta(e,y)=\operatorname{Cov}_{\beta,h}(C_e,\exp(X_y)),
   \qquad L_\beta=\langle\exp(X_0)\rangle_{\beta,h}.
$$
有
$$
              \int_a^b\sum_y \frac{B_\beta(e,y)}M\,d\beta
                                    \le C\log R .                    \tag{2}
$$
确实，$\exp(X_y)$ 的 Fourier 展开各余弦系数非负，故 $B_\beta\ge0$。由平移对称把对 $y$ 的和移成固定场点下同方向各边的和。有限图对 $\beta$ 微分再保留任意有限组非负项，取极限并用 Lebesgue 微分，几乎处处此和至多为 $L_\beta'$。有 $L_\beta-I_0(1)\asymp M$。下界取一次谐波，上界将每个 $\ell$ 次谐波接到共同鬼点，按[单次跨组配对](../separation.md#固定局部更改下的短程项)估以 $\ell^2 M$。所以积分不超过 $C$ 倍 $\log(L_\beta-I_0(1))$ 的总增量，(2) 由 $M\ge c h^{1/3}$ 得证。

对 (1) 所给出的距离范围有
$$
              \int_a^b \frac{B_\beta(e,y)}M\,d\beta
                       \le C R^{-72/25}\log R.                       \tag{3}
$$
下面补足将求和估计换成逐点估计的步骤。按[反射差分的整格基](../../continuity/maximal.md#从大盒方差到两块)，取 $d_1$ 为沿 $y-i$ 最大分量指向的带符号单位向量，另取 $d_2,d_3$ 各为 $d_1$ 加上另一坐标轴的一个带符号单位向量，使其在 $y-i$ 上的投影不小于 $|y-i|_\infty$。在 $y$ 的 $o(R)$ 邻域，沿任一 $d_l$ 的 $k$ 阶前差分满足
$$
                  |\nabla_{d_l}^k B_\beta|\le C_k R^{-k}.
$$
这是因为沿该法向的单步正自伴压缩 $T$ 在两侧读数之间留有至少 $cR$ 次转移，$\|(1-T)^kT^{\lfloor cR\rfloor}\|\le C_k R^{-k}$。外场单点权保持所用的坐标和面对角反射正性，两侧读数一致有界即可。对面对角方向半步平移把反射面方程中的整数常数改一，仍为格反射。

取 $k=128$，$n=\lfloor R^{24/25}\rfloor$。在 $0,\ldots,n$ 上取和为一、前 $k-1$ 个正阶矩为零且绝对值不超过 $C_k/n$ 的有符号权。可取为 $n^{-1}$ 乘 $j/n$ 的次数小于 $k$ 的多项式，矩阵趋向 $[0,1]$ 上单项式的正定 Gram 矩阵。沿三根基依次用这组权平均，离散 Taylor 余项给原值与平均值之差至多 $C_k(n/R)^k$。因 $B_\beta\ge0$，平均项用 (2) 及 $n^{-3}$ 控制，误差除以 $M$ 后至多 $C R^{5/3-128/25}$，即得 (3)。

## 改图上混合两组场

设 $\delta_y$ 为在点 $y$ 处的单位场，令 $H=h+\delta_y$，$K=\delta_y$。改图上写
$$
       D^\omega=\langle C_e\rangle^\omega_H
                             -\langle C_e\rangle^\omega_K .
$$
只在一个点加场不改变任何零荷读数，故第二项就是零场期望。由[真空记录律下的场增量比较](equivalence.md#在真空记录律下平均场增量)，
$$
             \mathbb E_\mu D^\omega
                  \le \Delta_\beta(h)+ B_\beta(e,y)/L_\beta ,
                                                                    \tag{4}
$$
其中 $\Delta_\beta(h)$ 是未观测图这一键从零到均匀 $h$ 的增量。该比较只要求较大的场逐点非负，故可直接用于 $H$。由[增压预算](../../lee/pressure.md#压强预算)，$\int_a^b \Delta_\beta(h)/M\,d\beta\le C h\log R$，于是
$$
          \int_a^b\mathbb E_\mu\, D^\omega/M\,d\beta
                                     \le C R^{-72/25}\log R .        \tag{5}
$$

记 $f_i=F^\omega(i,y)$，$m_i=m_i^\omega(h)$，$c=I_1(1)/I_0(1)>0$。在所有给定记录的图上
$$
   c_1 R^{-3/2}\le f_i\le C/R,\qquad
   c_1 R^{-5/3}\le m_i\le C/R ,
$$
对 $j$ 同样。这里用删旁路和缩并的齐次夹逼、[倒数和下界](../../infrared/inverse.md#结论)、[横向场下界](../../lee/transverse.md#结果)与[五次方上界](../field.md#结论)。一处固定场的磁化满足
$$
    m_i^\omega(K)=c f_i,\qquad
    m_i^\omega(H)=m_i+c f_i+O(R^{-2}).                               \tag{6}
$$
第一式由零场共同旋转。对第二式，把 $\exp(X_y)/I_0(1)$ 乘到场 $h$ 下，分母为 $1+O(R^{-1})$。分子按 $z_i=e^{\mathrm i\theta_i}$ 展开，常数项给 $m_i$，一次项给 $c F^\omega_h(i,y)$ 和 $c\langle z_i z_y\rangle_h^\omega$。前者与 $c f_i$ 之差至多 $c m_i m_y$，后者至多 $2c m_i m_y$，分别用[两分量响应](../../lee/response.md#正场与分离源)及鬼点同号配对。对 $\ell\ge2$，在同一图按[逐腿交换](../../large-charge/dipole.md)有
$$
 |\langle z_i z_y^\ell\rangle_h^\omega|
    \le (\ell+1)!\,m_i m_y^\ell,\qquad
 |\langle z_i\bar z_y^\ell\rangle_h^\omega|
    \le \ell!\,F^\omega_h(i,y)m_y^{\ell-1}.
$$
第二式中 $\ell$ 枚负腿均在 $y$，其余正腿除 $i$ 外全在鬼点。对固定正腿逐次枚举相反标签得到上述阶乘，详见[同址多腿](../quadrupole.md#归一化与各荷扇区)。由 $I_\ell(1)\le C 2^{-\ell}/\ell!$，高次部分为 $O(R^{-2})$。这证明了 (6)。

由[两场 Gram 行列式](../donor.md#保留供体差的-gram-矩阵)，
$$
 |m_i^\omega(H)m_j^\omega(K)-m_i^\omega(K)m_j^\omega(H)|^2
     \le D^\omega\,\langle z_i z_j\rangle_H^\omega
     \le C D^\omega/R^2 .
$$
最后仍用鬼点配对及 (6)。插回 (6)，用 $\min(f_i,f_j)\ge c_1R^{-3/2}$，有
$$
 \left|\log(f_i/f_j)-\log(m_i/m_j)\right|
 \le C\,\frac{R^{1/2}\sqrt{D^\omega}+R^{-2}}{\min(m_i,m_j)}.
$$
为说明第二项，误差原为 $C R^{-2}\max(f_i,f_j)$，而 $f_i/f_j$ 双向有界，因为有正强度直接边。

乘上 (1) 的权，利用 (5)、Cauchy–Schwarz 和 $M\ge cR^{-5/3}$，(1) 左侧至多
$$
        C R^{1/2+5/6-36/25}\sqrt{\log R}+C R^{-1/3}
                                \le C'R^{-1/10}.
$$
保留磁化之比的权可以允许任意多条记录。若要把一条增长路径上的无权对数比直接求和，还需对沿路的磁化给出相对下界。
