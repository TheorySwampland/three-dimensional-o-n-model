# 用接线片的谱端矩比较周期能量和真实质量

**条件定理，研究推导待复核。** 假设临界标准柱曲率有界，$\beta_\chi/2\le b\le\beta_\chi$。取任意整数 $R$ 使 $0<a\le M=R m_{\rm ax}(b)\le A$，在横向边长 $nR$ 的方环面上以 $M_n=R E_{\rm per}(nR)$ 记无限时间的一荷能量。则对充分大 $n$，
$$
       \boxed{\qquad
               |M_n-M|\le C_{a,A}\left(\frac{\log n}{n}\right)^2 .
                   \qquad}                                          \tag{1}
$$
$R$ 不必是临界温窗定义的尺度。估计只用正转移、小盒钉扎密度及接线分片。用在 $R\asymp m_{\rm ax}^{-1}$ 时给相对于本温度真实质量的误差。无需磁尺度或一荷粒子极点。

## 一枚共同的荷一向量

空间 $X$ 取全格 $\infty$ 或上述横周期 $n$、时间方向无限的柱。令 $B=Q_R$，$Y$ 取 $\partial Q_{5R}$ 上的角记录，记
$$
         H^\alpha(Y)=\frac{p_{B\mid Y}(\alpha)}{p_B^\infty(\alpha)},
               \qquad
         U(Y)=\int e^{\mathrm i\alpha} H^\alpha(Y)
                                      \frac{d\alpha}{2\pi}.
$$
分子表示给定 $Y$ 后 $B$ 内全体自旋取同一角 $\alpha$ 时的密度。规格在两图相同，分母都用全格。由[局部钉扎密度](strip.md#两个小接线块穿过自由柱)，$0\le H^\alpha\le C$。对全部角记录支在 $Q_{nR/16}$ 的有界函数，两种空间期望之差至多 $C e^{-c n}$ 乘其上确界。确实，在两图中分别切出共同的 $Q_{\lfloor nR/3\rfloor}$，用[自由角删边](collar.md#整块与整壳的总变差)及[标准柱指数界 (2)](strip.md#较远标准柱)，所需曲率在切后内部计算。特别
$$
              c_X:=\mathbb E_X H^\alpha
                         =p_B^X(\alpha)/p_B^\infty(\alpha)
                             =1+O(e^{-cn}).
$$
它与角度无关。后文可取 $1/2\le c_X\le2$。

将 $U$ 投至时间 $5R$ 的整层，所得荷一向量为 $v_X$。$P_X$ 为平稳层 Markov 转移的 $R$ 次幂。也可在全格按平面反射空间解释，把 $Q_{5R}$ 中的读数贴在反射面一侧。$U$ 对时间反射对称。于是对 $k=0,1,\dots$，
$$
       \int x^k\,d\nu_X(x)=\langle v_X,P_X^k v_X\rangle
                =\mathbb E_X\big[\overline{U(0)}
                                      U((k+10)R e_t)\big] .         \tag{2}
$$
这里 $U(x)$ 表整份壳读数的平移，$e_t$ 为时间方向。对横向再位移 $\mathbf w$，同式右端等于 $\langle v_X,P_X^k \mathcal T_{\mathbf w}v_X\rangle$，其模至多 (2) 的左端，因 $P_X$ 正且与横移交换。横周期的正转移给 $\nu_n$ 支在 $[0,e^{-M_n}]$。全格可先在无限时间、自由横截面柱上作 (2)，再令横宽趋于无穷。一荷能量至少 $m_{\rm ax}(b)$，由[自由柱与全格的比较](strip.md#远处侧壁的误差)，故极限 $\nu_\infty$ 支在 $[0,e^{-M}]$。所有质量总量至多 $C$。上述角记录比较给
$$
       \left|\int x^k\,d(\nu_n-\nu_\infty)\right|\le C e^{-c n}
                               \qquad(0\le k\le c_0 n) .            \tag{3}
$$
将图像整体平移到同一盒内即可，$c_0>0$ 可取小常数。

## 两份谱都看得见端点

若 $B'$ 是 $B$ 的位移，两个外壳互离，两个盒各自接为自由角，记根角点积为 $\tau_X(B,B')$。由[钉扎密度式](strip.md#两个小接线块穿过自由柱)，
$$
     \mathbb E_X[\overline{U(B)}U(B')]
                           \ge c_X^2\,\tau_X(B,B').
$$
事实上改用本图分母 $p_B^X$ 后，右边点积的表达式分母是两组增边归一权的乘积期望，由 Ginibre 至少一。恢复全格分母即多出 $c_X^2$。

令 $j=k+10\ge32$。全格中，$Q_R,\partial Q_{jR}$ 各自接线的点积至少为 $e^{-j M}/(8k_j)$，$k_j=6(j+1)^2$，由[齐次图串联下界](../mass/certificate.md#原格不等式)。把外壳按[接线分片](../../../ising-to-o-n/work/lee/series.md#串联与分片)分成 $k_j$ 片，各自放大到一个平移的 $Q_R$，中心仍在相应面上。故有一对接线盒的点积至少为 $e^{-jM}/(64 k_j^2)$。取该面的法向为时间，利用立方对称与 (2) 的横移比较，得到
$$
              \int x^k\,d\nu_\infty(x)
                         \ge c_A (1+k)^{-4}e^{-k M}.               \tag{4}
$$

周期柱的相距 $jR$ 两个完整时间面各自接为一角，其点积至少 $e^{-jM_n}$，由[中间层接线](../../../ising-to-o-n/work/large-charge/bracket.md#下界与中心常数)。每面分成 $C n^2$ 片，分别放大到平移的 $Q_R$，再用 (2)，得
$$
                 \int x^k\,d\nu_n(x)
                          \ge c_A n^{-4} e^{-kM_n}.                \tag{5}
$$
此处 $M_n\le C_A$ 可由在周期截面内嵌入自由横截面及[自由柱上界 (1)](strip.md)得到。只需放大常数 $(j-k)M_n$。令 $k\to\infty$ 可知 $\nu_n$ 在 $e^{-M_n}$ 处还有至少 $c_A n^{-4}$ 的原子。全格 (4) 不断言存在原子。

## Chebyshev 比较

写 $\Lambda_X=\exp(-M_X)$，其中 $M_\infty=M$。两端点在固定区间 $[\lambda_*,1]$ 内，$\lambda_*>0$。取 $k=n^2$ 用于 (4)、(5)，可知
$$
        \nu_X\left([\Lambda_X(1-C_0\log n/n^2),\Lambda_X]\right)
                                 \ge c_A n^{-8}                    \tag{6}
$$
对足够大的固定 $C_0$ 成立。因为将 $x^k$ 除以 $\Lambda_X^k$，区间之外的贡献至多 $C n^{-C_0}$。这一步在每一张图上单独使用长时间矩。两图比较仍然只用 (3) 的短时间矩。

设 $\lambda=\min(\Lambda_n,\Lambda_\infty)$，$\Delta=|\Lambda_n-\Lambda_\infty|$。取第一类 Chebyshev 多项式
$$
             F_l(x)=T_l(2x/\lambda-1)^2,\qquad
                            l=\lfloor c_1 n\rfloor .
$$
它在 $[0,\lambda]$ 上不超过一，非负，系数绝对值和至多 $C_{\lambda_*}^{\,2l+2}$，最后一项由三项递推即得。选 $2c_1<c_0$ 足够小，(3) 给两图的积分之差至多 $C e^{-c n/2}$。因此较大端点一侧的积分至多 $C'$。若 $\Delta\ge2 C_0 \log n/n^2$，则该侧 (6) 所有位置都满足 $x\ge\lambda+\Delta/2$。由 $T_l(1+u)=\cosh(l\,\operatorname{arcosh}(1+u))$，在这些点有 $F_l(x)\ge c e^{c l\sqrt\Delta}$。所以
$$
                   c n^{-8} e^{c l\sqrt\Delta}\le C' .
$$
这给 $\Delta\lesssim(\log n/n)^2$，在另一个情形已自动成立。取对数即证 (1)。

## 自由横截面与化学势

同一论证还给自由横截面 $[-4nR,4nR]^2$ 上
$$
             0\le R[E(nR)-m_{\rm ax}(b)]
                                       \le C_{a,A}(\log n/n)^2 .    \tag{7}
$$
此时只需全格 (4)。自由柱的同一局部谱测度支在 $[0,e^{-R E(nR)}]$，总量有界，与全格在 (3) 的范围有相同上界，因为同样可以切出普通立方体。端点次序预先已知，用全格较大端点的 (6) 即可。横宽若非 $R$ 的倍数可向下取整并用单调性。取 $R=\lceil1/m\rceil$，$m=m_{\rm ax}(b)>0$，与[有限横宽的原界](strip.md)合并得
$$
         0\le E(r)-m\le
                \frac{C}{r}\,\frac{\log^2(2+r m)}{1+r m}
                          \qquad(r\ge1).                          \tag{8}
$$
在给定温区 $m$ 一致有上界，故 $Rm$ 在固定正紧段。若 $m=0$ 直接用原界。

相应地，令 $d=|v|-m>0$，对[化学势压强](chemical.md)有
$$
        g_b(v)\ \ge\
             \frac{c\, d^2 |v|}{\log^2(2+|v|/d)}
                          \qquad(0<|v|\le1).
$$
用自由柱一荷变分，$d\ge m$ 时取 $r\asymp C/d$，$d<m$ 时则取 $r$ 为不小于 $C(md)^{-1/2}\log(2+m/d)$ 的最小整数。(8) 给 $E(r)\le m+d/2$，代入 $g_b(v)\ge(|v|-E(r))/(8r+1)^2$ 即得。这加强了接近非零阈值时的下界。
