# 整盒弱高斯观测与同协方差高斯律的总变差

沿用[消去最近配对](pair.md)的三维临界 XY 自由态、$X_R$ 及单尺度前提
$$
       X_s/X_R\le C_0(s/R)^{3/2}\qquad (1\le s\le R).                 \tag{1}
$$
固定 $K\ge1$，$D=Q_{KR}$。取独立标准圆复高斯 $W_x$，即 $\mathbb E|W_x|^2=1$，与自旋独立。观测为
$$
        Y_x=W_x+\sqrt{\lambda/X_R}\,z_x,\qquad x\in D.               \tag{2}
$$
在每个实分量单位噪声的规范下，精度为 $2\lambda/X_R$。记 $\mu$ 为 $Y$ 的律，$\Gamma_B$ 为中心圆复高斯律，$B=I+(\lambda/X_R)G_D$，这里 $G_D$ 是**全空间二点矩阵的限制**。

## 结论

若沿 (1) 的半径，归一磁场的每个子列极限均为高斯，则有 $\lambda_0=\lambda_0(K,C_0)>0$ 使
$$
 \boxed{\quad
    \sup_{0\le\lambda\le\lambda_0}
       \int\left|\frac{d\mu}{d\Gamma_B}-1\right|^2d\Gamma_B
                         \longrightarrow0 .\quad}                   \tag{3}
$$
因而整盒 $O(R^3)$ 个坐标的总变差也趋零。有限个固定测试的联合收敛本身并不给出 (3)。相对独立白噪声作展开会遇到的首个平方和正是 $\mathcal B_R R^3/X_R^2$，参看[报告紧化](../../ising-iii/compact.md#固定噪声的紧化)所需的矩前提。这里把参考高斯的协方差选到与观测完全相同，允许该平方和无界。

## 正交展开

置 $T=B^{-1/2}Y$。标准复高斯下对 $T,\bar T$ 的 Wick 多项式由
$$
     \exp(u^{\mathsf T} T+v^{\mathsf T}\bar T-u^{\mathsf T}v)
$$
在原点的各次偏导定义。将两个生成函数相乘取高斯平均，直接给出正交关系。实高斯多项式的完备性也适用于这个基，因为同次数最高项恰为复坐标单项式。故对任意平方可积的密度，$(p,q)$ 次系数的范数平方，等于对应 Wick 张量的期望的 Hilbert–Schmidt 范数平方除以 $p!q!$，各指标使用有序表。这里有限 $R$ 时确有平方可积性，条件于自旋是有界平移的高斯混合，白化后的噪声协方差至多为 $I$。

代入 (2) 先积分 $W$。生成函数剩余的二次扣项正是白化后的信号协方差，且共同旋转使 $p\ne q$ 的项均为零。因此 (3) 内的积分恰为
$$
 \sum_{n\ge1}\frac{(\lambda/X_R)^{2n}}{(n!)^2}
       \left\|(B^{-1/2})^{\otimes 2n}H_n\right\|_{\rm HS}^2 ,
                                                                    \tag{4}
$$
其中 $H_n$ 是[配对估计 (2)](pair.md)的 $H(A,B)$ 张量，二点核为实矩阵。因 $B\ge I$，各项由 $(C\lambda^2)^n$ 控制，各固定项一致趋零。取 $C\lambda_0^2<1$ 即证。

## 一个线性插入

用 $Z_R(f)=\sum_x f(x/R) z_x/\sqrt{R^3X_R}$。允许系数随 $R$ 变动，只要求以格点表表示后，$|f|\le C_f$ 且支在 $D$。若 $S\subset D$ 为任意点集，记 $\mathcal L_S$ 为到 $Y_x,\bar Y_x$（$x\in S$）的复线性张成空间的正交投影。缩小 $\lambda_0$ 后有
$$
 \boxed{\quad
       \|\mathbb E[Z_R(f)\mid Y_S]-\mathcal L_S Z_R(f)\|_2=o(1).
       \quad}                                                       \tag{5}
$$
误差一致于 $S$、上述系数和 $0\le\lambda\le\lambda_0$。

事实上在 $D$ 上另取 (2) 的一组独立噪声，同一信号，固定精度参数 $\lambda_0$，记为 $Y'$。两组资料正交混合成参数 $\lambda+\lambda_0$ 的观测和独立纯噪声，故缩小后的范围内联合律也满足 (3)。在两组资料上定义
$$
       J=(\lambda_0 R^3)^{-1/2}\sum_{x\in D} f(x/R)Y'_x .
$$
$J$ 等于 $Z_R(f)$ 加独立高斯噪声，方差一致有界。$V=J-\mathcal L_S J$ 在匹配的联合高斯律下与 $Y_S$ 独立，且在两律下线性投影系数相同。故对任意 $|u(Y_S)|\le1$，
$$
        |\mathbb E[\bar V u]|
         \le \|V\|_{2,\mathrm{Gauss}}\,
          \left\|\frac{d\mu_{\rm joint}}{d\Gamma_{\rm joint}}-1
                                                     \right\|_2=o(1).
$$
这给出 (5) 的 $L^1$ 版。为升到 $L^2$，注意两律下 $V$ 的四阶矩一致有界。高斯律下由方差界即得，真实律下由 (3) 和高斯八阶矩用 Cauchy–Schwarz 得到。用条件 Jensen 和插值完成证明。
