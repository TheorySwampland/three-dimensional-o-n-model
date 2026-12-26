# 一枚质量高斯窗的余量与幺正轨道

**研究推导，待复核。** 沿用[复返场的截锥谱窗](bessel.md)和[真实质量谱上的外函数变分](outer.md)。只用两端质量指数 $\alpha\in(0,1)$，不预设二点是纯幂。以下给出与尺度平均无关的取等结论。

## 保留整条边界

令 $g_\beta(m)=e^{-\beta m^2}$，$w(\beta)=\|g_\beta\|_{\mathcal K}^2$。对 $\beta>0$ 记
$$
   L_\beta(a)=\tfrac12\log\frac{w(\beta)}{w(\beta/(1+a^2))},\qquad
   A_\beta(z)=\exp\!\left(\frac{2(z-1)}{\pi}
                   \int_0^\infty\frac{L_\beta(a)}{(z-1)^2+a^2}\,da\right)
                      \quad(\Re z>1).
$$
这是[按真实范数选取的外函数](outer.md#按真实范数选外函数)用偶性合并两端再撤去截断的极限。因 $L_\beta$ 光滑偶对称，在原点为 $O(a^2)$，在无穷远为 $O(\log(2+|a|))$，远端积分在任何有限闭边界片附近局部一致全纯。近处用带光滑截断的公式，故 $A_\beta$ 在有限闭边界光滑，模至多一，满足
$$
   A_\beta(1)=1,\qquad
   |A_\beta(1+ia)|=e^{L_\beta(a)},\qquad
   A_\beta'(1)=\frac2\pi\int_0^\infty L_\beta(a)\frac{da}{a^2}.
$$
记
$$
       f_\beta(a)=A_\beta(1+ia)\exp[-\beta m^2/(1+ia)],\qquad
       \widehat h_\beta(a)=\frac{g_\beta-f_\beta(a)}{ia},
                     \qquad \widehat h(a)=\int e^{-iar}h(r)\,dr .
$$
$\|f_\beta(a)\|^2=w(\beta)$，$h_\beta$ 是实 $\mathcal K$ 值的平方可积函数。可取关于 $\beta,r$ 联合可测的版本，由 Fourier 式在有界 $\beta$ 正紧区间给出的 $L^2$ 连续性即可。由[变分的支撑论证](outer.md#一条可调整的曲线)，
$$
 h_\beta(r)=0\quad(r<0),\qquad
 g_\beta-h_\beta(r)\in\mathcal K_{4\beta r}\quad(r>0)
                     \qquad\text{几乎处处}.                           \tag{1}
$$
第一条用整个 $f_\beta$ 的逆变换支在非负轴和 $h_\beta\in L^2$ 即得。由[Poisson 导数 (4)](outer.md#按真实范数选外函数)，
$$
 \begin{aligned}
 U_\beta:=\int_0^\infty\|h_\beta(r)\|^2dr
     &=\frac{w(\beta)}{\pi}\int_0^\infty
           \log\!\frac{w(\beta/(1+a^2))}{w(\beta)}\,\frac{da}{a^2}
                             -\beta\|mg_\beta\|^2\\
     &\le C_\epsilon
              \big(\beta^{-(\alpha-\epsilon)/2}
                         +\beta^{-(\alpha+\epsilon)/2}\big) .         \tag{2}
 \end{aligned}
$$
取 $0<\epsilon<\min(\alpha,1-\alpha)$。上界用 $\log x\le x-1$，$a\le1$ 时分子两范数平方之差至多 $C a^2 w(\beta/4)$，$a>1$ 时直接用累计谱的两端上界。

## 精确余量

写 $M_r=M([0,r])$。将 $\mathcal K$ 用固定一个 $p,k$ 的归一乘积因子嵌入一次空间，再嵌入全空间，记等距为 $I$。由[共同谱 (5)](order.md#只留下质量方向的压缩测度)，$I^*\mathbf1_{[0,r]}(Z) I=M_r$。有
$$
 \begin{aligned}
   U_\beta-\frac{Z[g_\beta]}{4\beta}
      &=\int_0^\infty \langle h_\beta(r),
                             M_{4\beta r}h_\beta(r)\rangle\,dr\\
      &=\frac1{2\pi}\int_{\mathbb R}
        \|I f_\beta(a)-e^{-ia Z/(4\beta)} I g_\beta\|^2\frac{da}{a^2}.
                                                                         \tag{3}
 \end{aligned}
$$
事实上 (1) 给
$$
     \mathbf1_{(4\beta r,\infty)}(Z) I h_\beta(r)
            =\mathbf1_{(4\beta r,\infty)}(Z) I g_\beta .
$$
因此第一行是正交分解的余项。其被积量也等于
$\|I h_\beta(r)-\mathbf1_{(4\beta r,\infty)}(Z)I g_\beta\|^2$。后一个向量函数在负半轴延零，按谱定理取 Fourier 变换再用 Plancherel，得到第二行。这里 $Z[g_\beta]$ 已由 (2) 及[外函数上盖](outer.md)保证有限。

## 为什么一枚高斯取等就足够

若在一个 $\beta>0$ 上 (3) 为零，由连续性 $I f_\beta(a)=e^{-iaZ/(4\beta)}I g_\beta$ 对全部实 $a$ 成立。对单位向量曲线 $x(a)=f_\beta(a)/\sqrt{w(\beta)}$，这说明
$$
                     \|x'(a)\|^2-|\langle x(a),x'(a)\rangle|^2
$$
与 $a$ 无关，因为任意两个参数的配对只依赖参数差。直接求导，标量系数的导数平行于 $x(a)$，故上式等于
$$
       s^2\operatorname{Var}_{\pi_s}(m^2)
          =\tfrac14 s^2(\log w)''(s),\qquad
         s=\frac{\beta}{1+a^2},\qquad
         d\pi_s=w(s)^{-1} e^{-2s m^2}\,d\rho(m).
$$
因此 $s^2(\log w)''(s)$ 在 $(0,\beta]$ 为常数，由实解析性在整个正半轴亦然。积分得 $w(s)=C s^{-b}e^{c s}$。两端指数给 $c=0,b=\alpha/2$。以 $m^2$ 为变量用 Laplace 唯一性，得 $d\rho=C'm^{\alpha-1}dm$，从而是无接触项的纯幂二点。

此时用一次的 $Z_1$ 重做 (3)，右端也为零。确实 (2) 第一行等于 $\alpha w(\beta)/4$，而一次的 $Z_1[g_\beta]=\|\partial_m g_\beta\|^2=\alpha\beta w(\beta)$，见[质量导数的作用](collar.md#表示两个正量)。该处用的一次微分只需二点纯幂。两次用的是同一条 $f_\beta(a)$，故两群的轨道一致。其复张成在质量空间稠密，因为 $z\mapsto e^{-z m^2}$ 在右半平面全纯，$z=\beta/(1+ia)$ 的轨道含域内聚点，且 $A_\beta$ 的边界模处处严格正。用解析唯一性及 Laplace 唯一性即可。

于是 $M=M_1$，具体地，两份谱测度在任意两个轨道向量间的矩阵元相同，因为它们的 Fourier 变换相同，再用稠密性。由[等权实图的谱序公式](hardy.md)和[从等图到共形](heat.md#回到磁场)，得全词共形。这个结论只要求同一枚高斯在**一个** $\beta$ 上的取等。
