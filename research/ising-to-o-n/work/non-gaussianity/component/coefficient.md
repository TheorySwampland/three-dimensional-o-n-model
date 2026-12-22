# 三维大分量临界磁窗与高斯律的距离首项

**研究推导，待复核。** 取[全格临界 Gram 涨落](radial.md)的态，可取 $\beta_*(N)$，也可取 $\beta_{\rm ord}(N)$。先取每个 $N$ 的体积极限。固定非零实窗 $f\in C_c^\infty(\mathbb R^3)$，允许变号。令
$$
     f_{R,i}=R^{-5/2} f(i/R),\qquad
     M=\sum_i f_{R,i}s_i,\quad V=\mathbb E|M|^2,\qquad
     X=\sqrt{N/V}\ M^1,\qquad d=1-\mathbb EX^4/3 .
$$
$R$ 是观察半径，取 $N,R\to\infty$，满足
$$
                               R=o(N^{3/16}).
$$

[同时加热两行](diagonal.md)及[再取一次响应](second.md)给出 $R=o(N^{9/25}/\sqrt{\log(2N)})$ 的范围。再用[局部收缩](contraction.md)和[单行积分](window.md)，下述结论先到 $R=o(\sqrt N)$。[局部项消去](contact.md#结果)和[两次消项](twice.md)将范围扩大到 $R\le N^\alpha$，其中 $\alpha<2/3$ 固定。

## 结论

记 $\gamma$ 为标准实高斯概率，$H_4(x)=x^4-6x^2+3$。存在只由 $f$ 决定的数 $0<c_f<2$ 使
$$
 \boxed{\qquad
       N d\longrightarrow c_f,\qquad
       N\big(\mathcal L(X)-\gamma\big)
            \longrightarrow -\frac{c_f}8 H_4\,\gamma
                  \quad\text{按有限有号测度的变差范数}.
           \qquad}                                                  \tag{1}
$$
故以事件差的上确界计，
$$
   d_{\rm TV}(\mathcal L(X),\gamma)
        =\frac{c_f}{16N}\int |H_4|\,d\gamma+o(1/N).
$$
这个速度与[任意共同极限的上界](field.md)相合。还可以先固定每个充分大的 $R$ 令 $N\to\infty$，再令 $R\to\infty$。两种次序都留出了对角约束的严格首项。**不包含先固定 $N$ 令 $R\to\infty$**，未据此判定任何固定分量数的标度场非高斯。

## 系数的两条动量腿

用 $dk/(2\pi)^3$ 积分，$\widehat f(k)=\int f(x)e^{-\mathrm i k\cdot x}dx$，写 $a(k)=1/(b_0|k|^2)$，其中 $b_0$ 为[归一格林值](radial.md)。定义
$$
  V_*=\int a|\widehat f|^2,\quad J(k)=(a*a)(k),\qquad
  U(k)=((a\widehat f)*(a\widehat f))(k).
$$
则
$$
        c_f=\frac{2}{V_*^2}\int\frac{|U(k)|^2}{J(k)}
                                               \frac{dk}{(2\pi)^3}.   \tag{2}
$$
这里 $J(k)=C/(b_0^2 |k|)$，$k\ne0$，由缩放、转动及局部可积性即可，不必求常数。积分是将 $\widehat f(p)\widehat f(q)$ 在权 $a(p)a(q)$ 下向只依赖 $k=p+q$ 的函数投影所剩的平方范数。特别它至多为 $V_*^2$，取等将要求几乎每条总动量纤维上的函数为常数。其在无穷远趋零，取等即只能是零，与非零窗矛盾。另一方面 $a\widehat f$ 可积，$U$ 是其逆变换的平方再作 Fourier 变换。该平方不恒零，故 (2) 严格正。$b_0$ 在 (2) 中最终约去。

## 格点投影趋于 (2)

在[涨落公式 (1)](radial.md#结论)取 $f_R$ 的同窗二张量 $B$，则
$$
    N\operatorname{Var}(|M|^2)
             =2(\|B\|^2-\|\mathcal P B\|^2)+o(1),\qquad
        \|B\|\to V_*,\quad V\to V_* .                               \tag{3}
$$
后两项用[格林核定标 (6)](../../continuity/many-field.md#二随机内积)，$g-K$ 也只付 $O(R N^{-3/4}\log(2N))$。同时 $\sqrt N(|M|^2-V)$ 的极限分布是相应方差的中心高斯，一旦右方投影收敛。这里用 (1) 的特征函数版本即可。

在格点对偶环面上，以 $e^{-\mathrm i k\cdot j}$ 表示 $k_j$，权为 $\widehat K=1/(b_0\lambda)$。投影到对角的张量积即投到只依赖两变量模环面之和的函数。因为该和的边缘测度有限，三角多项式在二阶空间中稠密，故此前的条件投影公式原样成立。实空间可先复化，实窗所得投影仍有共轭对称性。

给出取限细节。把动量乘 $R$，新环面为 $[-\pi R,\pi R)^3$，记
$$
   a_R(k)=R^{-2}\widehat K(k/R),\qquad
   F_R(k)=R^{-1/2}\widehat{f_R}(k/R).
$$
于是
$$
       \|\mathcal P B\|^2
            =\int\frac{|(a_R F_R)*(a_R F_R)|^2}{a_R*a_R}
                                               \frac{dk}{(2\pi)^3},
$$
卷积仍用 $dk/(2\pi)^3$，减法在新环面。$a_R\lesssim |k|^{-2}$ 且在非零固定点趋于 $a$。$F_R$ 为 $\widehat f$ 的 $2\pi R$ 周期和，由 Fourier 级数可验，故在新环面上有任意固定次一致快降。对于固定 $k\ne0$，两份卷积都收敛，因为远离 $0,k$ 的尾部由 $C|p|^{-4}$ 控制，距离可先按环面取。由 Cauchy，被积比值至多为 $(a_R|F_R|^2)*(a_R|F_R|^2)$。后者趋于相应的全空间卷积且积分趋于 $V_*^2$，把环面外补零即有一次范数收敛。故可过积分，得 $\|\mathcal P B\|^2\to c_f V_*^2/2$。

于是由旋转的[精确四点公式 (2)](gram.md#结论)知 $(N+2)d=2-N\operatorname{Var}(|M|^2)/V^2\to c_f$。该恒等式本身对有号窗同样成立。若固定 $R$ 先取极限，(3) 的右边用格点格林核原值替代连续量，以上投影收敛则用于第二个极限。

## 概率律的一阶项

令 $A=|M|^2/V$。由 (3) 及其高斯极限，
$$
       \sqrt N(A-1)\ \Longrightarrow\ \mathcal N(0,2-c_f),
                        \qquad N\mathbb E(A-1)^2\to2-c_f .
$$
故 $N(A-1)^2$ 一致可积。按共同旋转，可以取 $X=\sqrt A\,W$，$W$ 与 $A$ 独立，服从均匀单位球第一坐标乘 $\sqrt N$ 的律。

先有按变差范数的展开
$$
        \mathcal L(W)=\gamma-\frac1{4N}H_4\gamma+o(1/N).
$$
直接将 $(1-x^2/N)_+^{(N-3)/2}$ 归一。$|x|\le N^{1/16}$ 时，取对数再展开得
$e^{-x^2/2}[1+(3x^2/2-x^4/4)/N+O((1+|x|^8)/N^2)]$。
域外用 $e^{-x^2/4}$ 控制。首项多项式按高斯积分为 $3/4$，归一即给上式。

平均伸缩时误差不增，$H_4\gamma$ 在伸缩因子趋一时按变差连续，故在它的系数 $1/N$ 前可直接取原值。对高斯主项，写 $\gamma_s$ 为方差 $s$ 的律。它在 $s=1$ 附近可按变差作二阶 Taylor，二阶系数为 $H_4\gamma/8$，一次项按 $\mathbb E(A-1)=0$ 消失。二阶余项的范数除以 $(s-1)^2$ 在 $s\ge0$ 有界且在一处趋零，区间外只需概率质量和两阶展开系数的范数界。因此一致可积性给
$$
           \mathbb E\gamma_A
               =\gamma+\frac{2-c_f}{8N}H_4\gamma+o(1/N).
$$
合并二式即得 (1)。这一步把随机长度的正修正和有限维球面方向的负修正分别算出。
