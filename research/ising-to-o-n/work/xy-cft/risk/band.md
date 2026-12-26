# 三次预测的额外信息占据每个物理频带

采用[局部三次预测](cubic.md)的三维 $\beta_\chi$ 零场自由 XY、非高斯实现列、$\lambda=t/X_L$ 和全格高斯报告 $Y$。本页不加柱曲率假设。$t$ 在任一固定正紧区间内。以下为研究推导，待复核。

## 逐频率的结论

令 $m^{(3)}$ 为第一分量自旋对所有报告的至多三次多项式闭线性空间的正交投影，$m^{\rm lin}$ 为最佳线性预测。定义平稳残量
$$
             D_x=\sqrt\lambda\,(m_x^{(3)}-m_x^{\rm lin}).
$$
它的协方差谱相对于 $dk/(2\pi)^3$ 有密度 $\rho_L(k)$，满足
$$
                0\le \rho_L(k)\le \lambda\widehat G(k)/2 ,
$$
由嵌套投影对任意有号线性组合的二阶收缩即得，$G$ 是点积二点。

存在一组在 $(0,\infty)$ 内局部有限的半径 $\mathcal R$。对每个紧集
$K\subset\{\xi\in\mathbb R^3:0<|\xi|\notin\mathcal R\}$，有
$$
        \boxed{\qquad
               c_K\le\rho_L(\xi/L)\le C_K
                \quad\text{对几乎每个 }\xi\in K ,
             \qquad}                                               \tag{1}
$$
其中 $c_K>0$，沿所选列对充分大的 $L$ 成立。若该非高斯极限另有连续伸缩律，可取 $\mathcal R=\varnothing$。上界只用[滑动红外](../../infrared/scale.md#频率比较)。下界也适用于真实后验均值减去最佳线性预测。特别在有连续伸缩律时，在任一离零的有界物理频带内，三次预测的严格增益对**全部带限线性滤波**成立，而非只在整个频带积分后出现。

## 一枚径向窗

固定非零非负径向实光滑紧支 $f$，置 $f_L(x)=L^{-3/2}f(x/L)$，
$$
        Z_x=\sum_y f_L(y)Y_{x+y}^1,\qquad
        U_x=Z_x^3-3\mathbb E[Z_0^2]Z_x .
$$
$Z,U$ 均中心化，定义两份核
$$
           A_L(x)=\mathbb E Z_x U_0,\qquad
           B_L(x)=\mathbb E U_x U_0 .
$$
$A_L$ 正是把 $Z_x$ 及三枚 $Z_0$ 插入的四次累积量。设 $\Phi$ 为 $b_L$ 单位的极限第一分量，$\mathcal Z(z)$ 为 $\sqrt t\,\Phi(f(\cdot-z))$ 加同窗的独立白噪声，$\mathcal U(z)$ 作相同三次扣除。对 $x/L\to z$，磁矩与白噪声的收敛给
$$
        A_L(x)\to A(z)=\mathbb E\mathcal Z(z)\mathcal U(0),\qquad
        B_L(x)\to B(z)=\mathbb E\mathcal U(z)\mathcal U(0).
$$
极限连续，收敛在紧集一致。所用固定阶矩在全部位置一致有界。[非高斯四点亏损](../../os/gaussian.md)给 $A(0)<0$。聚簇给 $A(z)\to0$ 于无穷远，亦可由同色 Wick 展开，每一项必有长腿，使用 $G(x)\lesssim X_L/(L^2|x|)$。由内部及欧氏对称，$A$ 是径向函数，且 $A/t^2$ 不随 $t$ 变。

## 两核的远端解析性

对 $F_L=A_L,B_L$，有固定 $C>0$，当 $|x|_\infty\ge C L$ 时，任一组 $n$ 枚单位格方向差分满足
$$
            |\nabla^n F_L(x)|
                 \le C^{n+1} n!\, |x|_\infty^{-n},
                          \qquad 0\le n\le |x|_\infty/C.             \tag{2}
$$
证明此式只需原格的[低能谱锥](../modular/vector.md)。取 $|x_j|=|x|_\infty$ 为时间轴，朝正向取时间。两窗的噪声独立，先分别积分掉，余下是两个局部磁多项式的配对。对给定 $L$ 它们有界，二阶范数由 Wick 一致控制。把两边移至各自半空间边缘，在反射 Hilbert 空间上读成
$$
                 \langle u,e^{-dH+\mathrm i y\cdot P}v\rangle ,
$$
其中 $d\ge |x|_\infty/2$ 是两窗之间剩下的整步时间，$P$ 是两枚主支切向动量。两向量的范数不超过原始二阶范数。在附近固定同一读法。每个时间差分给 $1-e^{-H}$ 或其相反数，必要时将 $d$ 减一；切向差分给 $1-e^{\pm\mathrm i P_j}$ 的相应倍数。联合谱上 $|P|\le C'H$，低能部分用谱锥，高能部分用主支有界。故所需乘子至多 $(C'H)^n e^{-|x|_\infty H/4}$，给 (2)。

于是除零点外，作为 Fourier 分布有局部一致收敛
$$
       L^{-3}\widehat F_L(\xi/L)\longrightarrow \widehat F(\xi).
                                                                    \tag{3}
$$
具体取 $\xi$ 的最大坐标作分部求和方向。对 $|x|\asymp R L$ 的光滑二进切片，(2) 取 $n=5$，作用在五次差分上的乘子模至少 $c(|\xi|/L)^5$。连同切片的差分估计，这部分对左侧贡献至多 $C R^{-2}|\xi|^{-5}$。故可统一舍去大 $R$，剩下只用紧集 Riemann 和。这也表明在这些非零频率上原格谱均由连续函数给出。各步可以在 $t$ 的紧区间一致应用。

此外 $\widehat A$ 在 $\mathbb R^3\setminus\{0\}$ 实解析。详述此步。由 (2) 过到分布导数，得充分大 $|x|$ 上
$$
                 |\partial^\gamma A(x)|
                     \le C^{|\gamma|+1} |\gamma|!\, |x|^{-|\gamma|}.
$$
用局部卷积后传回可取光滑版本，Taylor 级数在半径 $c|x|$ 内给一致有界的全纯延拓。对任一 $\xi_0\ne0$，在 Fourier 积分外部令
$$
               z=x-\mathrm i\epsilon\,\chi(x)|x|\,\xi_0/|\xi_0| ,
$$
其中 $\chi$ 在足够大的球外才开始从零光滑增到一，$\epsilon>0$ 为固定小常数。实频率附近，此曲面上的 $e^{-\mathrm i \xi\cdot z}$ 在无穷远按指数衰减，对足够小复邻域仍成立。严谨地先在原积分中乘 $e^{-\delta x\cdot x}$，$\delta>0$，在 $\chi$ 的外部变形积分链，内边界不动，外边界因高斯衰减消失。变形后 $|e^{-\delta z\cdot z}|\le1$，送 $\delta\downarrow0$ 在复邻域局部一致收敛。原实频率的分布极限就是 $\widehat A$，故有该解析性。

若 $\widehat A$ 在非零频率恒零，则 $A$ 为多项式，与 $A(0)<0$ 及远端趋零矛盾。故其径向零点半径在正半轴局部有限，这就给出 $\mathcal R$。

## 交叉谱

按[线性投影乘子](wiener.md#投影与额外增益)，
$$
       \sqrt\lambda\, (m^{\rm lin})^1
             =\frac{\lambda\widehat G/2}{1+\lambda\widehat G/2}\,Y^1
$$
在谱乘子意义下，左侧仅取第一分量。因为 $U_0$ 已是三次多项式，与 $m^{(3)}$ 配对可换成真自旋。对各点噪声分部积分，有
$$
            \mathbb E W_x^1 U_0
               =3 f_L(x)(\mathbb E Z_0^2-\mathbb E Z_0^2)=0 .
$$
因而 $D$ 与 $U$ 的交叉谱是 $Y^1$ 与 $U$ 的交叉谱乘以 $(1+\lambda\widehat G/2)^{-1}$。再由 $Z$ 是 $Y^1$ 的卷积和交叉谱的正半定性，对非零频率几乎处处
$$
       |\widehat A_L(k)|^2\le
          |\widehat f_L(k)|^2(1+\lambda\widehat G(k)/2)^2
                       \rho_L(k)\widehat B_L(k).                    \tag{4}
$$
这些公式可先对三角多项式滤波写出，再按平稳线性预测的二阶极限传递。

在 $k=\xi/L$、$\xi\in K$ 上，(3) 给出 $|\widehat A_L(k)|\ge c L^3$，$\widehat B_L(k)\le C L^3$，而 $|\widehat f_L(k)|\le C L^{3/2}$，$\lambda\widehat G(k)$ 一致有界。这就证明 (1)。若 $\Phi$ 有伸缩律，改取 $f^{(a)}(x)=a^{-3/2}f(x/a)$，则 $\widehat A^{(a)}(\xi)=a^{2(3-2\Delta)+3}\widehat A(a\xi)$，因为独立高斯对四次累积量没有贡献。对每个 $\xi\ne0$ 有某个 $a$ 使右侧非零。对紧集取有限子覆盖，分别应用 (4)，则无须保留例外半径。
