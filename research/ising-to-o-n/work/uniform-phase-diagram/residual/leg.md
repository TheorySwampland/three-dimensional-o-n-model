# 弱场开链的删除与余下全部坐标的二阶长波

固定三维球面模型有序点、$2\le N<\infty$，用[弱场记号](site.md)，本页要求 $a>0$。每个尺度 $R$ 先在偶环面上加场 $h=a/(\alpha R^2)$，把所有开链作为红图 $\mathcal R$ 揭示，保留端点的场腿。以 $u_x$ 计红图访问数（含两端）。给定它后，另抽以 $N+2u_x$ 维单位球面前 $N$ 坐标为先验、在前 $N$ 坐标作原作用的零场自旋 $\sigma$，见[全部揭示的有限图公式](filtration.md#一有限图的整个揭示过程)。先取体极限，可以沿任意联合聚点。以下为研究证明，待复核。

## 结论

令 $f$ 为光滑紧支实函数，$H$ 为光滑紧支的 $N$ 阶实对称矩阵场，$g$ 为光滑紧支的 $N$ 维实列。键测试在中点放大前采样，即取中点除以 $R$。分别记
$$
 \begin{aligned}
 U_R(f)&=R^{-2}\sum_b f_b(k_b(\mathcal R)-\mathbb E k_b(\mathcal R)),\\
 V_R(H)&=\beta R^{-2}\sum_{b=ij}\big(\sigma_i^{\mathsf T}H_b\sigma_j-
                                   \mathbb E[\sigma_i^{\mathsf T}H_b\sigma_j]\big),\\
 Z_R(g)&=R^{-5/2}\sum_x g(x/R)^{\mathsf T}\sigma_x .
 \end{aligned}
$$
均在联合律下中心化。记 $G_a=(-D\Delta+a)^{-1}$，$C_a=m^2G_a/(2d)$，$(G_a)_S$ 用[盒内预解式](quadratic.md#陈述)，$\Phi$ 为 $N$ 份独立协方差 $C_a$ 的高斯场。则
$$
 \boxed{\quad
 \mathbb E e^{\mathrm i(U_R(f)+V_R(H)+Z_R(g))}
       =\mathbb E e^{\mathrm i(U_R(f)+V_R(H))}
                 \exp\left(-\frac{m^2}{4d}(g,(G_a)_{H-f I} g)\right)+o(1).
       \quad}                                                        \tag{1}
$$
因此 $Z_R$ 的全部坐标联合趋于 $\Phi$。对任何紧的有限组 $U_R,V_R$，与磁窗一起取的任意联合极限有
$$
 \boxed{\quad
       U(f)=-\frac d{m^2}\int f:\!|\Phi|^2\!:+U'(f),\qquad
       V(H)= \frac d{m^2}\int :\!\Phi^{\mathsf T}H\Phi\!:+V'(H),
       \quad}                                                        \tag{2}
$$
余项作为一组独立于整个 $\Phi$。只用一组中的一部分时也如此。相应的[特征函数模上界](quadratic.md#陈述)无条件成立，只把矩阵换成 $H-fI$。注意红图单独的读数就包含**全部 $N$ 份**正规序平方，符号与余图的总能量相反。这里只给出独立分解，没有消去余项。

## 一　精确的整链删除

先取任意有限图和常数场 $h>0$，给定 $N$ 维实列 $v_x$、各键复对称矩阵 $M_b$ 和有界的红图测试 $A$，只需它不读同边编号。以 $Q_{\mathcal R}$ 表示给定红图后的自旋期望。若 $P$ 是原正场图的开链，$x_P,y_P$ 是它的两端，则
$$
 \begin{aligned}
 &\mathbb E A(\mathcal R)\, Q_{\mathcal R}
       \exp\left(\mathrm i\sum_x v_x^{\mathsf T}\sigma_x+
                  \beta\sum_{b=ij}\sigma_i^{\mathsf T}(M_b-I)\sigma_j\right)\\
 &\quad=\mathbb E\left[
     \prod_{L\ {\rm 闭环}}\frac1N\operatorname{tr} M(L)
     \sum_{\mathcal S\subset\mathcal R}
          A(\mathcal R\setminus\mathcal S)
          \prod_{P\in\mathcal S}
               \frac{-v_{x_P}^{\mathsf T}M(P)v_{y_P}}{h^2}\right].
 \end{aligned}                                                       \tag{3}
$$
右侧子集取整条开链，$M(P),M(L)$ 是按路序的矩阵乘积。因矩阵对称，标量因子与选取方向无关。零步链的矩阵为单位阵。

展开左侧条件期望的分子。没有场腿的环全在余图，颜色收缩给所示迹。新场腿互接的每条路全在余图，另有原来揭示的整条红链。合并二者并交错编号，点分母按 $D_N(u)D_{N+2u}(n)=D_N(u+n)$，普通边和两种场腿各自的阶乘用交错数恢复。未改动时每条开链的两个端点总给 $h^2$，现在拿走的链改用新场腿及余图矩阵。未动红链的标号压紧不影响 $A$。条件期望分母已被红图概率抵消。这样恰得到 (3)，没有给旧场腿和新场腿之间任何连接。这一点允许 $v$ 使用全部 $N$ 维，包括原来施场的方向。

## 二　特征函数

略去确定的中心化因子，代入
$$
       A=\exp\left(\mathrm i R^{-2}\sum_b f_b k_b(\mathcal R)\right),
       \qquad M_b=e^{\mathrm i H_b/R^2},\qquad
                    v_x=R^{-5/2}g(x/R).
$$
左侧作用与目标相差一致的 $O(R^{-1})$，右侧子集和可精确分成 $A$ 乘
$$
       \prod_{P\subset\mathcal R}\left(
           1-\frac{\alpha^2}{a^2 R}\,
              g(x_P/R)^{\mathsf T} M_{H-f I}(P)g(y_P/R)\right),
                                                                     \tag{4}
$$
其中下标表示按新矩阵场取指数有序积。减去 $fI$ 正是因为拿走的链不再计入红图。每个固定 $R$ 的等式可传到体极限，先对接触支撑的副本和场腿、各相关连接的长度作截断。用[有限环和开链的识别](../ordering/finite.md#闭环的误判)，绝对值则由接触支撑的场腿数的指数矩控制。

按[场腿平均 (3)](site.md#三弱场用真正的场腿)，(4) 在 $L^1$ 下趋于 (1) 的确定指数因子。该平均只用路径记录和矩阵幺正性，对任何固定大小的矩阵相同。其余闭环因子及 $A$ 模至多一，留下的期望恰为 $g=0$ 的式子。于是得到 (1)。用[有限维复测度的证明](quadratic.md#三去掉自由场)得到 (2) 及模上界。

## 三　给定红图后的磁方差

对非负非零 $f,g_0$，取 $g=g_0 e$，$e$ 任意单位轴，写
$$
     K_R=Q_{\mathcal R}(Z_R(g)^2),\quad C_g=(g,C_a g),
              \qquad \chi_R(t)=\mathbb E e^{\mathrm i t U_R(f)} .
$$
对每个固定实数 $t$ 有
$$
   \mathbb E[e^{\mathrm i t U_R(f)}(K_R-C_g)]
       =\chi_R(t)\frac{m^2}{2d}
          \left(g,\big[(G_a)_{-tf I}-G_a\big]g\right)+o(1).          \tag{5}
$$
确实该单轴磁窗在平均后就是原正场态一根横轴的磁窗，按[正场撤去时的横向极限](../../continuity/crossover.md)有一致四阶矩。也可在 (3) 中改用实场腿，按 (4) 的绝对值界直接得到一致小指数矩。对磁窗参数用对称二阶差分即得 (5)。

括号作为函数在零点的导数为 $-\mathrm i\int f|G_a g|^2\ne0$。故若沿一列 $K_R\to C_g$ 依概率，则所有充分小的非零 $t$ 有 $\chi_R(t)\to0$。由[三角密度的估计](endpoint.md#三从频率回到区间)，对每个固定 $A<\infty$ 有
$$
                   \sup_b\Pr(|U_R(f)-b|\le A)\longrightarrow0 .
$$
这个结论包括两分量。不同于[严格零场](endpoint.md)，这里在每条开链的实际两端都可换场腿。令 $a$ 趋零与先固定严格零场的有限窗是不同的极限顺序。
