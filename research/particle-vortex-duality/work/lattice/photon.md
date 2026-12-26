# 有序点单极投到一枚磁通的精确读数

**研究定理，推导待复核。** 取[任意齐次质量的扇区等价](invariant.md#结论)及其输入，包括给定的单侧真空。磁荷 $b\ne0$，真单极分离二点 $S_b$，平台 $a_b^2>0$。令 $w=\rho(\{0\})>0$ 为[动能单位的 Maxwell 留数](../match/phase.md#点荷的有序判据)，$c_e=e/(2\pi)$。这里在同一连续真空内先投影再作长波极限，无须关于 $t$ 的几乎处处假设。

## 结论

在正间隔 $r$ 有
$$
 \boxed{\quad
     S_b(r)=a_b^2+\frac{b^2 a_b^2}{4\pi c_e^2 w\, r}
                   +\int_{[0,\infty)}\frac{e^{-Mr}}{4\pi r}
                                           d\sigma_b^\perp(M),
                   \qquad \sigma_b^\perp\ge0 .\quad}              \tag{1}
$$
正测度对任意 $r>0$ 都有有限 Laplace 积分。特别
$$
     \Lambda_b=\lim_{r\to\infty}
             \frac{4\pi r}{b^2 a_b^2}(S_b(r)-a_b^2)
        =\frac1{c_e^2 w}
                +\frac{\sigma_b^\perp(\{0\})}{b^2 a_b^2}.           \tag{2}
$$
右端余量精确地测量真单极的零质量正能部分中，正交于全部一枚磁通真空向量的分量。

若 $\mathcal H_0$ 中 $H=|P|>0$ 的平移谱重数为一，则同时对全部有平台的 $b$ 有 $\Lambda_b=1/(c_e^2 w)$。反之任一 $\Lambda_b$ 严格较大，便在中性空间给出至少两份正交、覆盖整个非零光锥的零质量谱。这里只认定一份新的平移谱方向，未反推额外局部对称。对[单一角方向](../diagonal/longitudinal.md#结论)适用的参数，$\Lambda_b$ 就是该处的 $\lambda_t$，故在上述重数一条件下也给出[两种留数交换](../diagonal/longitudinal.md#留数交换的范围)。

## 一枚磁通与远处的反荷

取 $\xi_{b,s}=B_b(s,0)\Omega$，即在正时间 $s$ 位置放欧氏荷 $-b$ 的向量。令 $P_*=\mathbf1_{\{0\}}(H)$，由[零能量可见性](invariant.md#零能量的可见性)
$$
      \psi_b=P_*\xi_{b,s}/a_b
$$
是扇区 $b$ 的唯一零能单位向量（差一相位），与 $s$ 无关。取该页的中心升荷酉元 $Z_b$，用常数相位调整到 $Z_b\Omega=\psi_b$。它交织平移及全部线性热磁场的酉群。记
$$
             v_{b,s}= Z_b^*\xi_{b,s}-a_b\Omega\in\mathcal H_0 .
$$
对真空的一枚法向磁通点腿 $q_{\tau,y}$，取正时间 $\tau>0$，空间位置 $y$。带间公式给 $Z_b q_{\tau,y}$ 为同一枚磁通作用在 $\psi_b$ 上的正时间点腿。具体 $Z_b$ 与实时间窗的所有场生成元强交换，再在有限能带上去掉时间及空间涂抹，最后用[带间点值界](fullmass.md#两种线性场)及 $\tau$ 的正余量。

于是
$$
    (q_{\tau,y},v_{b,s})
      =\frac{b a_b(s+\tau)}
                   {4\pi ((s+\tau)^2+|y|^2)^{3/2}}
      =\frac{b a_b}2\int e^{-(s+\tau)|k|-ik\cdot y}
                                   \frac{d^2k}{(2\pi)^2}.          \tag{3}
$$
确实在该配对左端将 $\psi_b$ 写成 $a_b^{-1}\lim_{L\to\infty}\xi_{b,L}$，即将外荷 $+b$ 沿负时间轴送到无穷。使用有界板时，可先把空带切出一部分给磁通点插入，余下制备仍以 $L\to\infty$ 强收敛。点对的未插入配分趋于 $a_b^2$。其归一插入是[单荷的反荷极限](../radial/multipole.md#单荷的反荷极限)。由[带点探针的全旋转](../radial/rotation.md#结论)及反荷远移方向无关，单荷 $d$ 在原点的归一均值在 $X\ne0$ 必为径向。由分布 Ward 式，散度为 $d\delta_0$，故每个半径的通量都是 $d$，场恰为 $d X/(4\pi |X|^3)$。取 $d=-b$ 和 $X=(-\tau-s,y)$，反射时法向磁通分量不改号，得 (3)。本式也给出其它磁通分量，只须在同一径向式中取分量并使用原反射号。

## 质量零的精确投影

取法向点腿的复闭张成 $\mathcal L_0$，其谱表示按[一枚磁通的正谱](../mass/flux.md#两种单场的能量界)，写作
$$
 \begin{aligned}
      \mathcal L_0&\simeq L^2\left(d\rho(M)
                            \frac{d^2 k}{(2\pi)^2 2 E_M(k)}\right),\\
      q_{\tau,y}&\longleftrightarrow
                         c_e |k|e^{-\tau E_M(k)+ik\cdot y},
                  \qquad E_M(k)=\sqrt{M^2+|k|^2}.
 \end{aligned}                                                       \tag{4}
$$
这些向量复张成稠密，因为 Fourier 和 Laplace 变换唯一，$k=0$ 的纤维测度为零。由 (3) 得
$$
         P_{\mathcal L_0}v_{b,s}\ \longleftrightarrow\
            \frac{b a_b}{c_e w}\mathbf1_{M=0}\,e^{-s|k|}.
                                                                    \tag{5}
$$
这个投影也是在全部分量点腿的闭张成 $\mathcal L_J$ 中的投影。

为此注意任一分量的上述混合读数是调和核的一阶导数。按固定 $\tau$ 以后再增加任意正空带，傅里叶变换只有 $E=|k|$，故由联合变换唯一性，只需检验质量零的正谱片。对于磁通各分量，质量零片在 $k\ne0$ 有秩一。确实按[协方差公式 (1)](../gauge/spectrum.md#从法向读数取零横动量)，其时间 Fourier 逆在正间隔上取 $\omega=i|k|$ 的极点，分子 $p^2I-pp^{\mathsf T}$ 在该点为 $-pp^{\mathsf T}$。镜像的符号只改一端。法向分量的模平方为 $|k|^2$ 乘公共正权，因而已张满此片。其它质量的配对在 $v_{b,s}$ 及 (5) 上同为零，得所称结论。

写
$$
       v^\perp_{b,s}=v_{b,s}-P_{\mathcal L_J}v_{b,s}.
$$
由 $w>0$，(5) 的模平方为 $b^2 a_b^2/(8\pi c_e^2 w s)$。相同的计算对两端保留任意正时间及横移，投影部分正好为 (1) 中显示的第二项。

## 从严格投影到余项

中心酉与平移交换，故 $v_{b,s}$ 的空间平移谱与删掉零能量后的原点腿相同。按[单极腿的逐质量公式 (6)](../radial/helmholtz.md#单极腿在复动量上的半阶界)及[点核旋转](../radial/rotation.md#结论)，存在正测度 $\sigma_b$ 使
$$
          d\mu_{v_{b,s}}=
           e^{-2s E_M(k)}
                     \frac{d^2 k}{(2\pi)^2 2 E_M(k)}\,d\sigma_b(M).
$$
规范化按 $\int e^{-rE_M(k)}d^2 k/((2\pi)^2 2E_M(k))=e^{-Mr}/(4\pi r)$。$\mathcal L_J$ 约化平移，故 (5) 直接给
$$
      \sigma_b^\perp=\sigma_b-
                    \frac{b^2a_b^2}{c_e^2w}\,\delta_0\ge0,\qquad
       \sigma_b^\perp(\{0\})
          =8\pi s\,\|\mathbf1_{\{H=|P|>0\}}v^\perp_{b,s}\|^2 .       \tag{6}
$$
这证明 (1)–(2)。若余原子非零，$v^\perp_{b,s}$ 的非零光锥投影的平移循环空间与 $\mathcal L_J$ 正交，其谱在锥面上处处有正密度，因而给出第二份重数。若中性空间的质量零正谱只有一重，(6) 的右端必为零。

在[正平台的一角方向公式](../diagonal/longitudinal.md#结论)的假设下，纵向部分的 $1/r$ 系数为零，横向部分为 $\lambda_t b^2 a_b^2$（核按 $1/(4\pi r)$）。恢复该处省略的每点定标常数时，二点及平台同乘常数平方，故 $\Lambda_b=\lambda_t$。因此 (6) 给这一步刚度等号的充要条件。若只问某一实际理论，检验一份正高度 $s$ 就够。

(1) 的正余测度不可能全为零，且支撑无上界，由[点荷的短距奇性](../current/puncture.md#为什么还不能当作普通磁场)即得。因而每个固定 $r>0$ 时都有
$$
         S_b(r)> a_b^2\left(1+\frac{b^2}{4\pi c_e^2 w r}\right),
$$
并且 $4\pi r(S_b(r)-a_b^2)$ 严格递减。即使余原子消失，仍有全部正质量部分。此处未证明中性非零光锥总谱重数为一，已知 $\mathcal H_0$ 由磁通的多项式生成不足以直接把它换成一枚磁通的循环空间。
