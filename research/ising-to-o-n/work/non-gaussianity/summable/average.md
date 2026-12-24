# 若四阶亏损的尺度和发散

**研究推导，待复核。** 取[格点 Laplace 插入](laplacian.md)中的三维最近邻零场铁磁单位球面，周期磁化率端点 $\beta_*$ 的平移不变态，固定有限 $N\ge2$。先送热力学极限。以下不使用磁极限为 Wick 的反设、纪录、二荷下界或普通二点下界。目标是证明体积磁窗在红外单位下的四阶亏损**可和**。这里仅使用该文的二点结论，不需要先用[逐点四阶的平方和](four.md)。

## 两对变量的正性

取两个实际正交实色 $X,Y$，用 $G$ 记任一色的协方差。对任意实窗（格点权），用[带号四腿比较](../traceaxis/exchange.md#正交亏损的符号)的形式
$$
 \begin{aligned}
 a(fg;hk)&=G(f,g)G(h,k)-\langle X_f X_gY_hY_k\rangle,\\
 S(f,g;h,k)&=\tfrac12\{a(fh;gk)+a(fk;gh)\},\\
 d(f)&=S(f,f;f,f)=G(f,f)^2-\tfrac13\langle X_f^4\rangle .
 \end{aligned}
$$
$S$ 在每对内对称且交换两对不变，$S(x,x;h,k)\ge0$ 对实 $x$ 和非负 $h,k$ 成立。可见 $d(f)$ 在非负窗上递增。只要 $|x|,|y|,|h|,|k|\le f$，就有
$$
                    |S(x,y;h,k)|\le d(f).                          \tag{1}
$$
确实，对 $h,k$ 的两个坐标逐项取绝对值，先用每个 $S(\cdot,\cdot;i,j)$ 的 Cauchy，再对正权的求和用 Cauchy，得上界 $\sqrt{S(x,x;f,f)S(y,y;f,f)}$。而 $S(f,f;\cdot,\cdot)$ 逐项非负，给出 (1)。

$a$ 可写成三种 $S$ 的加减，例如
$$
          a(fg;hk)=S(f,h;g,k)+S(f,k;g,h)-S(f,g;h,k).
$$
因此任意四个实色的四阶累积量都受 $C_N d(f)$ 控制。这里对同样四根腿，用球面对称性或配对展开，四点矩等于三种指定配对的和，每种的系数都是相应两个颜色内积之积。减去三个二点积后，恰为相同系数乘 $-a$。同轴情形的负累积量也等于三种 $S$ 之和。

## 六阶

若 $G(f,f)\le C$，任意六枚实际实色配以绝对值至多 $f$ 的窗，六阶联合累积量的绝对值至多
$$
                             C_N' d(f)^{3/2}.                       \tag{2}
$$
常数只与分量数及固定阶数有关。先在有限偶周期图上证明。对
$$
       H=X_u+\mathrm i\sum_{\ell=2}^N X^{(\ell)}_{v_\ell},\qquad
           u\ge |v|_2,\qquad |u|\le C_N f
$$
用[实铁磁图锥管](../../continuity/cone-source.md#实铁磁图)。$\langle e^{zH}\rangle$ 为实偶的整函数，在 $\Re z>0$ 无零，用严格内锥逼近及常数项为一处理边界。实性来自全部横色同时反射。写成 $z^2$ 的整函数后增长阶小于一，故
$$
 \langle e^{zH}\rangle=\prod_\nu(1+\lambda_\nu z^2),\quad
 \lambda_\nu>0,\qquad
 -\operatorname{cum}_4(H)=12\sum_\nu\lambda_\nu^2,\quad
 \operatorname{cum}_6(H)=240\sum_\nu\lambda_\nu^3 .
$$
用 (1) 的四阶式及 $\sum\lambda_\nu^3\le(\sum\lambda_\nu^2)^{3/2}$。为得到全部混合项，将六根给定腿按是否为第一色乘 $1$ 或 $\mathrm i$，在 $X_f$ 上加它们的实线性组合，每个参数在 $[-1/16,1/16]$。这整个立方体满足锥条件，固定次数多项式的系数受其上一致界控制，取六参数各一次的系数即得 (2)。最后按固定窗送热力学极限。

## 齐次极限

对连续空间的紧支实测试 $f$，令
$$
      [f]_R(i)=R^{-5/2}f(i/R),\qquad
      d_R(f)=d([f]_R),\qquad
      S_R(f,g;h,k)=S([f]_R,[g]_R;[h]_R,[k]_R).
$$
取非负光滑紧支 $\phi$，在 $[-1,1]^3$ 上至少为一。假设
$$
                        \sum_{j\ge1} d_{2^j}(\phi)=\infty .          \tag{3}
$$
由单调性，
$$
             M(L)=\int_1^L d_R(\phi)\,\frac{dR}R\longrightarrow\infty .
$$
这里可先用 $\phi$ 上控单位立方体指示，再用后者在固定倍数尺度反控 $\phi$。对立方体指示，在相邻二进半径之间只有红外归一导致的常数损失。所有固定支撑的一致有界窗在红外单位下 $G([f]_R,[f]_R)$ 一致有界，由 $G(i,j)\lesssim(1+|i-j|)^{-1}$ 的求和即得，故 $d_R(\phi)$ 一致有界。

置
$$
       \mathcal S_L=\frac1{M(L)}\int_1^L S_R\,\frac{dR}R .
$$
对四个支在 $[-K,K]^3$、模至多一的测试，$K\ge1$，由 (1) 得
$$
       |\mathcal S_L(f,g;h,k)|
        \le K^{10}\frac1{M(L)}\int_K^{KL} d_R(\phi)\,\frac{dR}R
        \le K^{10}\big(1+O_\phi(\log K)/M(L)\big).                 \tag{4}
$$
故存在 $L\to\infty$ 的子列，在全部光滑紧支乘积测试上有极限 $\mathcal S$。可先对可数稠密集取极限。它给出四个位置上的温和分布。一种直接证明是在每个固定盒内取四个变量的 Fourier 级数并乘上各自的光滑截断。固定有限个导数的上界控制系数绝对值之和，因此 (4) 给分布的一致界。对无界支撑用二进分割及 Schwartz 衰减即可。

$\mathcal S$ 保持两对的对称性和上述正性，且
$$
                            \mathcal S(\phi,\phi;\phi,\phi)=1 .      \tag{5}
$$
它平移不变，因为每个固定共同平移可在格点上取整，误差由 (1) 与一致范数的 $O(1/R)$ 界可积。空间立方对称也保持，包括同时反演。将 $R$ 乘任意固定正数，对于乘积测试的尺度平均仅改变长度有界的两段对数积分，故作为位置核，
$$
                            \mathcal S(t\mathbf x)=t^{-2}\mathcal S(\mathbf x),
                                 \qquad t>0 .                        \tag{6}
$$
等价地，将四个测试都换成 $f(\cdot/t)$ 一类的窗，读数乘 $t^{10}$。同一列上任意颜色的四阶累积量也有齐次极限，用上面的代数关系即可。下文将证明这样非零的 $\mathcal S$ 不可能存在。
