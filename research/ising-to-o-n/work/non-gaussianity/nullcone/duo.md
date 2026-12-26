# 电流谱只需两种颜色都在大簇上

**研究推导，待复核。** 三维零场最近邻球面铁磁，固定有限 $N\ge3$，取 $m_*(\beta)=0$ 的偶周期极限 $\pi$。固定正交实轴 $Y,W$，记
$$
 j(x)=\beta(Y_x W_{x+e_1}-W_xY_{x+e_1}),\qquad
 c=\beta\pi(Y_0Y_{e_1}+W_0W_{e_1}).
$$
按[频率上界](band.md)取 $K$ 与 $F(t)=\widehat K_{11}(0,t,t)$。以下先在零场读**有界的局部量**。利用簇对的正交性，可以把零频剩余量的定义局部化，不必先求无穷平面的绝对和。

## 同时开两种簇

给定全部自旋，分别用 $Y,W$ 两轴的[符号开边](../../uniform-phase-diagram/arm/cluster.md#定理)，两份硬币独立。给定绝对值、其余坐标与开边后，各个簇独立公平给号。该说法可先在偶周期图用，再读全格局部矩。两色簇都几乎处处有限。以下直径用最大范数。

在 $j(x)$ 的第一项中取 $x$ 所在的 $Y$ 簇和 $x+e_1$ 所在的 $W$ 簇。在第二项用对换的两个位置。逐项筛选，只有两簇的直径都大于 $R$ 才留，得 $j_{>R}(x)$。令 $j_{\le R}=j-j_{>R}$。每项的判断只需从其端点查看半径 $R+1$。对任意两边，$j_{>R}$ 与 $j_{\le R}$ 的乘积均值为零。确实非零项须同时选中相同的 $Y$ 簇及相同的 $W$ 簇。该论证也适用于任意两个不交的直径范围。

置
$$
     S_R(k)=\sum_x e^{\mathrm i k\cdot x}
                         \pi(j_{\le R}(0) j_{\le R}(x)),\qquad
                          U_R=c-S_R(0).
$$
右边的和只须保留 $|x|_\infty\le R+1$，因为有一种同簇连接的直径至多 $R$。$U_R$ 因此只用真零场的有限区域。作为对照，$j_{>R}$ 的零频量可由**长波势差**取得，见下文 (3)。

## 结论

$0\le U_R\le c$，随 $R$ 不增。对任意 $0<t\le1$ 有
$$
       \boxed{\qquad
           F(t)\le U_R+C(R+1)^2t^2 .
        \qquad}                                                     \tag{1}
$$
亦可将 $F(t)$ 换成 $\widehat K_{11}(0,t,0)$。特别是若 $U_R\lesssim R^{-\sigma}$，$\sigma>0$，则 $F(t)\lesssim t^{2\sigma/(2+\sigma)}$，从而由[化学势与频率 (1)](../../uniform-phase-diagram/center/frequency.md#结论)得 $g(t)\lesssim t^{2+\eta}$，$\eta>0$。

反过来，在[发散集的角流下界 (2)](../../../../phase-diagram/work/rootwave/phase.md#结论)所及的温度，特别在偶周期磁化率端点，必有
$$
       U_R\ \gtrsim\ R^{-2}\exp(-C\sqrt{\log(2R)}).
                                                                    \tag{2}
$$
这是对局部剩余量的下界，并不要求先证明剩余量趋于零。

事实上由簇对正交与普通角流协方差，
$$
             0\le S_R(k)\le c-\widehat K_{11}(k)\le c .
$$
可先在有限边表上比较三个二次型，再按离原点连续性使用各个非零频率。特别 $S_R$ 为一致有界的非负三角多项式，沿 $(0,t,t)$ 和 $(0,t,0)$ 是次数至多 $2(R+1)$ 的实偶多项式。Bernstein 二阶导数界给出 (1)，非负及单调性同理由不交直径范围的协方差得到。(2) 中取 $t=R^{-2}\exp(-A\sqrt{\log(2R)})$，固定充分大 $A$，使 (1) 的误差不超过角流下界的一半。

另一方面，沿第一轴的非零频率有 $\widehat K_{11}(t,0,0)=0$，由无散度。这给
$$
    \boxed{\qquad
      U_R=\lim_{t\downarrow0}
         \widehat{\operatorname{Cov}}(j_{>R},j_{>R})(t,0,0).
     \qquad}                                                        \tag{3}
$$
这里的谱取 $c-\widehat K_{11}-S_R$ 作为离开原点的代表。不固定在某条无限直线上求和。

## 三轴条件图上的同一余量

在[三轴条件图](field.md#只看三轴剩余图上的稀疏记录)取另外一轴 $X$ 给实场。固定半径表后仍用两根空轴 $Y,W$ 的符号开边，簇和颜色如前。取该文的两份势 $f^\ell$，$\ell=1,2$，定义
$$
       J_{>R}^{\ell}=\sum_i (f^\ell_{i+e_1}-f^\ell_i)j_{>R}(i).
$$
外层零场半径、内层三轴真实场和硬币的联合平均写作 $\mathbb E_h$。则[整盒耦合指数](../../uniform-phase-diagram/center/hamming.md#结论) $\kappa>0$ 给
$$
 \boxed{\quad
   \limsup_{L\to\infty}\left|
       \frac1V\sum_{\ell=1}^2\mathbb E_h(J_{>R}^\ell)^2-U_R
                  \right|\lesssim (R+1)^6 h^\kappa .
 \quad}                                                             \tag{4}
$$
此处取 $R,h$ 固定再送周期边长 $L$ 趋于无穷。

证明时将条件三轴图补回原来的余坐标，外层仍抽原真实零场。在全体自旋上的密度比恰为 $\exp(h\sum X_i) Z_r(0)/Z_r(h)$，相对熵至多 $hV$。由整盒耦合，单位体积的平均不等点数至多 $C(h+L^{-1})^\kappa$。开边硬币共用。任意半径 $R+2$ 的局部筛选及其在距离 $R+1$ 以内的平移乘积，期望的平均变化至多 $C(R+1)^3(h+L^{-1})^\kappa$。对近处位移再求和付出 $C(R+1)^3$。使用 $WY$ 空平面上的势差转动，未作筛选时两份总方差之和除以体积恰等于该图接触项平均。删去 $j_{\le R}$ 时两份势的交叉权合成 $\cos(2\pi x_1/L)$，有限个位移上趋于一。按正交分解扣去此项就给 (4)。这只比较了小簇部分的有限范围矩，没有对大簇的长距离读数直接套局部耦合。

## 为什么可以同时丢掉两色的小簇

直接从[横向实根中的条件矩阵](shear.md#从实根到两个角流)也能回到 (4) 的试验。取 $M(h)\lesssim h^\alpha$，$R,S\ge2$，则
$$
 \boxed{\quad
 Q_3(h)\le U_R+
 C\left[(R+1)^6 h^\kappa+S^3 h^\alpha+
           R^3(S^{-1/2000}+S^3 h^\kappa)\right].
 \quad}                                                             \tag{5}
$$
首先给定半径和全部 $Y$，置
$$
      m_i=\langle X_i\mid Y\rangle,\qquad
      C_{ij}=\langle X_iX_j-W_iW_j\mid Y\rangle,\qquad
      D=mm^\mathsf T-C .
$$
这里省略条件半径。条件只依赖 $|Y|$，$D\succeq0$，$D_{ii}\le m_i^2\le m_i$，且 $D\preceq\langle WW^\mathsf T\mid Y\rangle$。取一份势的矩阵 $A_{ij}=\beta(f_j-f_i)$ 于邻点。由[两角流的式 (4)](shear.md#从实根到两个角流)，除接触差外，$XY$ 平面势差的响应至多为 $\mathbb E_h (AY)^\mathsf T D(AY)$。接触差除以体积至多为 $C h^\alpha+o_L(1)$，由[平均条件磁化 (5)](field.md#只看三轴剩余图上的稀疏记录)。

在 $Y$ 的开边图上写 $Y=\sum_C \epsilon_C y_C$，$y_C$ 是该簇上的绝对值列。$D$ 与各簇符号无关。对直径至多 $S$ 的簇，$Ay_C$ 至多有 $C_0 S^3$ 项，每点至多被六个簇读到。用 $|D_{ij}|\le\sqrt{m_i m_j}$ 及 Cauchy，全部这类簇对期望的贡献至多 $C_1 S^3 \mathbb E_h\sum_i m_i$。

对其余簇将 $D$ 放大到条件 $W$ 二点，再给定 $W$ 的绝对值及簇，所得为
$$
         \mathbb E_h\sum_{C:\,\operatorname{diam} C>S}
                   \sum_D (w_D^\mathsf T A y_C)^2,
$$
此处 $D$ 改记 $W$ 簇，$w_D$ 为相应绝对值列。$W$ 簇直径至多 $R$ 的项每次至多涉及 $C_0 R^3$ 条边，用 Cauchy 后只须数 $Y$ 大簇的访问。每点属于这样一个 $Y$ 大簇的概率，在平移平均后至多 $C(S^{-1/2000}+ S^3(h+L^{-1})^\kappa)$，这里严格说第一项为 $L\to\infty$ 后的上界，使用[零场一臂](../../uniform-phase-diagram/arm/cluster.md#定理)和前一节的局部耦合。剩下的两色均为大簇，若 $S\ge R$ 可放大为 (4) 的左侧。若 $S<R$，(5) 右侧已超过固定正常数，放宽常数即可。两份势相加、除以体积并按[势差的极限](field.md#只看三轴剩余图上的稀疏记录)得到 (5)。

例如取 $S=R^{8000}$，$R=h^{-\epsilon}$ 向上取整，固定足够小的 $\epsilon>0$，便有 $Q_3(h)\le U_R+C h^\delta$，$\delta>0$。尚未由一臂界给出 $U_R$ 的幂次上界。它控制的是簇对的**方向和平方**，单点命中概率小不足以直接排除低频集中。
