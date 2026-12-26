# 贴边质量窗的全部轮廓

**研究推导，待复核。** 保持[真实截锥的一枚质量窗](edge.md)的 W、$\beta_\chi$ 和全部记号。本页取真实内截锥半径 $R$，也可全篇换成外楔交半径 $\widehat R$，但共形时取等的结论只对内截锥。只需要[质量的有限传播](../action/radial.md)，未用外楔交精确速度。

## 整个半轴的极限

对 $f\in L^2(\mathbb R_+,dx)$，在一次对数半径中置
$$
           D_T f(x)=\sqrt T f(Tx)\mathbf1_{x>0},
              \qquad T>0,\qquad x=\log R_1 .
$$
有一份唯一的有限正偶测度 $\rho$，满足
$$
      \int\cosh(\pi\lambda)\,d\rho(\lambda)\le1,\qquad
                   \rho(\mathbb R)=1-\ell_\infty ,
$$
其中 $\ell_\infty$ 是[指定指数窗的极限](edge.md#一枚窗)。以
$$
       (\mathcal M f)(\tau)=\frac1{\sqrt{2\pi}}
                         \int_0^\infty x^{-1/2-i\tau} f(x)\,dx
$$
表示半轴 Mellin 变换。则对每个 $f$，
$$
 \boxed{\begin{aligned}
   \lim_{T\to\infty}\|\mathbf1_{[1,\infty)}(R)J D_T f\|^2
      &=\int_{\mathbb R} W(\tau)|\mathcal M f(\tau)|^2\,d\tau,\\
   W(\tau)&=\cosh(\pi\tau)
          \int\frac{d\rho(\lambda)}{\cosh(\pi(\tau-\lambda))}.
 \end{aligned}}                                                     \tag{1}
$$
所以在一切趋窄的对数宽度上，**任意指定的非零形状**都有内、外两份极限。非共形时向内的份额均严格为正。具体有
$$
        1-W(\tau)\ge \frac{\ell_\infty}{\cosh^2(\pi\tau)} .         \tag{2}
$$
若同一列中的形状随 $T$ 按二阶范数收敛，这些结论仍成立，直接用各个正交投影的收缩性即可。

## 一个正核

沿用[两步比较](edge.md#两个单位的单向比较)，记 $u_Y=u(iY)$ 是所选半径的正半径嵌入向量，$K(Y,Z)=\langle u_Y,u_Z\rangle$。下列核在 $Y,Z>0$ 上半正定。写 $a=1+Y,\ b=1+Z$，
$$
  \begin{aligned}
       C_*(Y,Z)&=ab\,K(Y,Z)\\
              &\quad+\frac{b}{a+b}(\nu^2-a^2)K(Y+2,Z)
                      +\frac{a}{a+b}(\nu^2-b^2)K(Y,Z+2).
  \end{aligned}                                                     \tag{3}
$$
外楔交时 (3) 就是[虚移多项式 (6)](pencil.md#实边值和图范数)的常数项。对真实内截锥，以下证明保留速度损失的正性。

记 $D=C_r$ 为[径向相位二次项 (5)](../action/radial.md#乘以径向相位)中取 $f(r)=r$ 的系数。它在正半径上与 $R$ 及伸缩对易，因而在 $x=\log R$ 上是重数空间中的常数正收缩。对紧支于正半轴的实 $f$，有 $C_f=f'(R)^2D$。确实[逐点系数的除差](edge.md#两个单位的单向比较)先给截断半径 $\Lambda_L$ 上的对应结果。对支在 $R<L$ 的形式域向量，$\exp(is \Lambda_L)$ 与 $\exp(is R)$ 给同一向量，所以系数在此谱段相同。对开段用光滑谱乘子的图域保持性和稠密性即得。

设 $\psi,\eta\in\operatorname{Dom}\mathsf M^2$，实光滑 $f,g$ 紧支在正半轴，取 $h'=fg'-f'g$，$h(0)=0$。所有乘子均在 $R$ 上取值，记 $\mathcal E(\psi,\eta)=\langle\mathsf M\psi,\mathsf M\eta\rangle$。有
$$
 \begin{aligned}
    \mathcal E(f\psi,g\eta)
      &=\tfrac12\langle\mathsf M^2\psi,(fg+h)\eta\rangle
             +\tfrac12\langle\psi,(fg-h)\mathsf M^2\eta\rangle\\
      &\quad+\langle\psi,f'g'D\eta\rangle .                         \tag{4}
 \end{aligned}
$$
下面说明极化时保存的一阶项。把 $R$ 先截在 $L$，超过所有支撑上端。对复指数 $f=e^{i l r},g=e^{i k r}$，把左边第一槽换为 $\bar f\psi$，各乘子作用在截断半径上。固定 $s=k+l$，左边对 $k$ 是二次多项式，由[径向相位](../action/radial.md#乘以径向相位)极化可知，其二次系数为 $\langle\psi,e^{is \Lambda_L} C_{\Lambda_L}\eta\rangle$。在 $k=0,s$ 的两端直接取值，于是 (4) 成立，其中 $h=(k-l)(fg-1)/s$，$D$ 换成 $C_{\Lambda_L}$，$s=0$ 取连续极限。一般函数在 $[0,L]$ 内先作紧支光滑延伸，再作 Fourier 积分。各指数乘子作用后的图范数仅按频率一次增长，原函数在固定段上的常数可任意选取，因此逐项积分给 (4)。最后在 $f'g'$ 支撑上将 $C_{\Lambda_L}$ 换成 $D$，其余乘子在截断以外本已取常数。

取[实际起始向量 (3)](edge.md#真截锥的解析向量)的 $\psi_Y,\psi_Z$。在 $x>0$ 取非零实光滑紧支 $\chi$，用
$$
                f(e^x)=e^{a x}\chi(x),\qquad
                g(e^x)=e^{b x}\chi(x).
$$
(4) 左边是 $\mathcal E(e^x\chi u_Y,e^x\chi u_Z)$，按 $Y,Z$ 给正核。由于
$$
       \frac{d}{dx}h(e^x)=(b-a)e^{(a+b)x}\chi(x)^2,\qquad
       \int_0^\infty e^{-(a+b)x}h(e^x)\,dx
                    =\frac{b-a}{a+b}\int\chi^2 dx ,
$$
右边除以 $\int\chi^2$ 后为
$$
       C_*(Y,Z)-ab\langle u_Y,(1-D)u_Z\rangle
              +\frac{\int|\chi'|^2}{\int\chi^2}
                                  \langle u_Y,D u_Z\rangle .
$$
将 $\chi$ 的支撑沿正轴放大，最后一项趋零。再加回非负核 $ab\langle u_Y,(1-D)u_Z\rangle$，证得 (3)。特别没有将真实内截锥的速度预设为一。

## 不必选择子列

写 $c(Y)=C_*(Y,Y)\ge0,\ m(Y)=\|u_Y\|^2$。由 (3) 精确地有
$$
           m(Y+2)-m(Y)
               =\frac{2(\nu^2m(Y)-c(Y))}{(Y+1)^2-\nu^2}
                         +\|u_{Y+2}-u_Y\|^2.
$$
末项 $O(Y^{-2})$，故从一至任意上限积分，平移差只剩两头，得
$$
                           \int_1^\infty c(Y)\frac{dY}{Y^2}<\infty .
                                                                    \tag{5}
$$
对固定 $y,z>0$，在 $Y=T y,\ Z=T z$ 上用 (3) 和上半平面 Cauchy 导数界，
$$
 \begin{aligned}
  \left|\frac{d}{d\log T}K(T y,T z)\right|
        &\le \frac{C_{y,z}}T(1+|C_*(T y,T z)|)\\
        &\le \frac{C'_{y,z}}T(1+c(T y)+c(T z)).
 \end{aligned}                                                     \tag{6}
$$
确实把 (3) 除以 $ab/(a+b)$，右边的主项为
$$
            -a[K(Y+2,Z)-K(Y,Z)]-b[K(Y,Z+2)-K(Y,Z)] .
$$
余项至多 $C_{y,z}/T$。每个括号可用相应偏导数乘二代替，因二阶导数为 $O(T^{-2})$。$a,b$ 再换为 $Y,Z$，总误差仍是 $O(T^{-1})$。第二行用正核 Cauchy 不等式。(5) 使 (6) 对 $d\log T$ 绝对可积，所以 $K(T y,T z)$ 有全列极限。

由 $u$ 的全纯有界性，核
$$
              \langle u(iT e^v),u(iT e^w)\rangle
$$
对 $|\Im v|,|\Im w|<\pi/2$ 在第一变量反全纯、第二变量全纯且模至多一。实片上已有极限，故在整个带上紧一致收敛。极限是正核，对同时加实数不变。在由此核生成的 Hilbert 空间中记其向量为 $b(w)$，由核的解析性及局部有界，$b(w)$ 在带内按范数全纯。共同实移生成强连续酉群，由谱定理对实 $v,w$ 有
$$
             \langle b(v),b(w)\rangle
                      =\int e^{i\lambda(w-v)}\,d\rho(\lambda).
$$
对群生成元先作有界谱截断，$b(w)$ 的截断在整个带上由同一群的复时间给出。故 $\int e^{-2\Im w\,\lambda}d\rho\le1$。取两侧极限可得
$$
      \int e^{\pm\pi\lambda}\,d\rho\le1,\qquad
      \langle b(v),b(w)\rangle
             =\int e^{i\lambda(w-\bar v)}\,d\rho(\lambda).            \tag{7}
$$
总质量等于 $m_\infty$。

此测度为偶。实际的楔模共轭 $J_W$ 保持全词的 $R$、一次的 $R_1$ 以及物理伸缩群，这由[半侧模平移的共轭关系](../coboundary/real.md#压缩实投影)及实伸缩保持楔得到。对 $\widehat R$，可用[折线的模共轭](../action/horizon.md#取交与取并)，再由上确界逼近抛物线。在 $p,k$ 上 $J_W$ 按 $k$ 反号加复共轭作用，重数上剩下一份反幺正，因除掉这两对 Weyl 变量后的线性作用在重数空间。在 $\widehat R>0$ 或 $R>0$ 上，此反幺正保持对数半径谱及实移，所以在 $x$ 上逐点用同一份重数共轭。在一次的质量表示，$J_W$ 按[一次楔的共轭](../action/convex.md#一次实空间逐横坐标比较)只需标量实共轭，高斯酉对合也保持实结构。故 $u_Y$ 按 (3) 所用的实际实指数均为实向量。于是 $K(Y,Z)$ 为实数，(7) 中的 $\rho$ 必为偶。

## Mellin 乘子

取 $f_y(x)=\sqrt{2y}\,e^{-yx}$，$y>0$。用[半轴指数的读法](edge.md#真截锥的解析向量)，(1) 所测两个向量的配对极限等于
$$
             \frac{2\sqrt{yz}}{y+z}
                 \int e^{i\lambda\log(z/y)}\,d\rho(\lambda) .
$$
又 $\mathcal M f_y(\tau)=\pi^{-1/2}\Gamma(1/2-i\tau)y^{i\tau}$。由 $\Gamma$ 的反射公式或[半轴变换](../coboundary/hardy.md#楔形的半轴-fourier-变换)，其模平方是 $1/\cosh(\pi\tau)$。所以在 Mellin 端以 (1) 的权计算配对正好得到同一式，平移频率 $\tau\mapsto\tau+\lambda$ 即可。由偶性可写
$$
            W(\tau)=\int\frac{\cosh(\pi\lambda)}
                 {1+\sinh^2(\pi\lambda)/\cosh^2(\pi\tau)}
                                      \,d\rho(\lambda)\le1 .
$$
正指数窗的复线性包稠密，由 Laplace 唯一性即得。因此收缩性将 (1) 从这些窗推广到全部 $f$，并得测度的唯一性。最后
$$
     1-W(\tau)\ \ge\ \frac{1-W(0)}{\cosh^2(\pi\tau)}
                 \ \ge\ \frac{1-\rho(\mathbb R)}{\cosh^2(\pi\tau)}.
$$
第一步先从一中减去 $\int\cosh(\pi\lambda)d\rho$，余下积分用
$\cosh^2(\pi\tau)+\sinh^2(\pi\lambda)\le\cosh^2(\pi\tau)\cosh^2(\pi\lambda)$。这证明 (2)。此结果是任意确定贴边形状的弱算子极限，并没有把它提升为原重数空间上的强极限。
