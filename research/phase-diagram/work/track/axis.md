# 只用应力迹的时间导数作轴窗

研究推导，待复核。取[活动磁聚点](orbit.md) $P$。本页用[迹的判据](trace.md)，把原单元[轴上应力迹检验](../../../ising-to-o-n/work/xy-cft/pairsector/flat.md)的标量局域化条件减弱到只需无迹部分。特别不需证明实时间标量原函数的闭包从属于同一区域。

## 角上界所需的向量

假设 $P$ 的伸缩轨道闭包有一枚磁矩共形场。对 $a,b>0$，用双锥 $|x|<\min(a+t,b-t)$ 上的物理标准实空间 $M_{a,b}$，以 $k_M$ 记[模对数形式](../../../ising-to-o-n/work/xy-cft/modular/strip.md#命题)。对实偶光滑 $f$ 紧支于 $(-r_0,r_0)$，设
$$
      \xi_f=(\partial_0\theta)(f\otimes\delta_0)\Omega,\qquad
                     \mathcal E_f=\langle\xi_f,H\xi_f\rangle .
$$
若对所有 $a,Y>r_0$ 有
$$
 \int_Y^\infty k_{M_{a,b}}(\xi_f)
         \frac{\sqrt{a+Y}\,db}{\pi(a+b)\sqrt{b-Y}}
                         \le\frac{a+Y}2\mathcal E_f                \tag{1}
$$
且双锥内任意实光滑轴窗对应的此类向量都在 $M_{a,b}$ 中，则 **$P$ 本身是共形不动场**。

说明在物理网应用此判据的充分输入。取[原角上界 (2)](../../../ising-to-o-n/work/xy-cft/surplus/rigid.md#一条角上界)所用的物理 Lorentz 网、磁子空间上的正确群作用、局部自伴磁读数的实空间包含、全部半径圆盘四角和射线等式。时间微分只读
$$
                   \partial_0\theta=-3\partial^i F_{i0}
$$
的实时间分量。对实光滑时空窗，右边为有限个实涂抹之和。[无迹场的同区从属](../flat/shear.md#实时间场和标量原函数)给每一项的真空向量在同区磁实空间。确切地，对闭包在绝对值上作有界谱截断，则算子及伴随作用真空都收敛到原向量，可取自伴部。共同域上的对称性即够用。这些向量亦为 Poincaré 光滑，因为在真空二点中可任意微分变换后的窗。于是[全部平移截锥的一阶矩](../../../ising-to-o-n/work/xy-cft/armmotion/moment.md#真实局部向量)可用，原角排序对这些实向量给出 (1) 的时空平滑版。该段先按不同法向取角平均，楔推进项平均为零，余下只读能量，并不要求取导以后仍是 Lorentz 标量。

记真空迹场本身的正频谱推到能量为 $d\sigma$。由[三次缩放](trace.md)及谱正性，$\sigma([0,L])\le C L^6$。由 Lorentz 标量的质量分解，除原点外它有非减的密度，故
$$
       d\sigma(\omega)\le C\omega^5d\omega,\qquad
     d\nu(\omega):=\omega^2d\sigma(\omega)\le C\omega^7d\omega .
                                                                    \tag{2}
$$
以 $d\nu$ 读 $\xi_f$ 的范数平方即积分 $|\widehat f|^2$。空间近似单位核收缩至点时向量及其能量半幂均强收敛，实空间闭性及[模形式的下半连续性](../../../ising-to-o-n/work/xy-cft/recurrent/average.md#结论及所需输入)给全部轴窗包含及 (1)。

## 四次权的解析曲线

取非零实偶紧支光滑窗 $g$，$g_s(t)=e^{-s}g(e^{-s}t)$。置
$$
              B(s)=e^{8s}\int|\widehat g(e^s\omega)|^2 d\nu(\omega).
$$
由 (2)，$B$ 及每个固定阶导数在整轴有界。固定 $s$，令 $f=g_s$，取 $a,Y$ 大于支撑半径。写
$$
 r(u)=\frac{a+u}{b-u},\qquad
 m_z(u)=\frac{bz r(u)-a}{1+z r(u)},\qquad z=e^\zeta .
$$
在 $L^2(d\nu)$ 的谱表示取曲线
$$
        X(\zeta,\omega)=
          \int f(u)\,m_z'(u)^4 e^{i\omega m_z(u)}\,du .             \tag{3}
$$
这里以导数场的轴向测试作等距嵌入，实轴平移群保留这一谱空间。光滑时间测试给出的 Fourier 函数在该空间稠密，可由正频温和分布的唯一性看到。用四次权的好处是底边仍处处为导数场的实测试，不要求任一非零均值的原函数窗属于局部空间。

先取支配测度 $\omega^7 d\omega$。在开带 $0<\Im\zeta<\pi$，两点内积按频率积分给 $7![-i(w-\bar w')]^{-8}$。对 $w\mapsto(bw-a)/(1+w)$，两端的四次导数权完全抵消，故 (3) 的 Gram 等于
$$
             z^4\int h(v)e^{i\omega z v}\,dv
$$
的 Gram，其中 $v=r(u)$，$h$ 实光滑紧支于正半轴。后者在闭带连续，分部积分及伸缩给统一范数。故 (3) 也如此，转至 $d\nu$ 后保留。两边界的范数界可取与 $a,b$ 无关，因在支配空间底边由实分式变换保范，上边按 $h$ 实有同一范数。在底边 (3) 为双锥内实测试。由[模能量带下界 (1)](../../../ising-to-o-n/work/xy-cft/modular/strip.md#命题)，可用整条曲线测试 $k_{M_{a,b}}(\xi_f)$。原点导数满足
$$
       \Im\langle X(0),X'(0)\rangle
              =\frac{ab}{a+b}\mathcal E_f+O_f((a+b)^{-1}) .
$$
因为 $\dot m=(a+u)(b-u)/(a+b)$，其一次项和 $4\dot m'$ 的常数项在实偶窗上无虚部。

## 角平均

按 $c=(a+Y)/(a+b)$，(1) 上的概率变成 $d\gamma=dc/(\pi\sqrt{c(1-c)})$。令 $a\to\infty$，在 $z=\pm e^t$ 除一处上边极点，有
$$
      m_z(u)-m_z(0)=\frac{zu}{C_z(C_z+D_z u)}
                 \longrightarrow \frac{zu}{(1-c+cz)^2},
    \quad C_z=\frac{az+b}{a+b},\quad D_z=\frac{z-1}{a+b}.
$$
去掉平移后的范数平方趋于 $e^{-8s} B(s+v)$，$v=\log(|z|/(1-c+cz)^2)$。在底边 $|t|\le1$ 上该式的前两阶时间微分有一致上界，且位置导数有严格正下界。分部积分并将 $\pm t$ 配对控制二阶余项，远处用两边界的共同范数界。平均主项与 (1) 右端相差 $Y^2\mathcal E_f/(2(a+Y))$。于是得到
$$
            \int[B(s+v)-B(s)-vB'(s)]\,d\rho(v)\ge0 .
$$
$\rho$ 是两边 $d\gamma\,dt/(4\sinh^2(t/2))$ 及 $d\gamma\,dt/(4\cosh^2(t/2))$ 由上式 $v$ 推前的和。它与权次无关，由[同一个角核](../../../ising-to-o-n/work/xy-cft/recurrent/convex.md#一个角平均产生的具体核)给主值零均值、有限二阶矩与非离散支撑。用其正二次原核卷积 $B$ 得有界凸函数，故为常数。原核 Fourier 变换在非零频率实部严格正，因此 $B$ 为常数。

最后令 $S_{s_j}P$ 趋于给定共形场。以 $\sigma_s$ 表 $e^{6s}d\sigma$ 按 $\omega\mapsto e^s\omega$ 的推前，则
$$
 B(s)=\int\omega^2|\widehat g(\omega)|^2d\sigma_s(\omega),\qquad
 \int e^{-\omega}d\sigma_s(\omega)= A(S_sP).
$$
由[两向判据 (1)](trace.md#共形磁矩给出零迹)后者在 $s_j$ 趋零。前者的高频尾由 (2) 一致控制，故 $B\equiv0$。由 Fourier 窗只有孤立零点及 (2) 得 $\sigma=0$。再用[反向判据](trace.md#零迹给出全部磁-ward-式)即得结论。
