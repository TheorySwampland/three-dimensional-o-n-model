# 确定时间上的加权散度界和必须越过的剂量

**研究推导，待复核。** [公共时钟](clock.md)的前段费用上界可以完全拿掉 W 及极限操作。下文在有限图直接给常数，随后传到可积二荷纪录。不需要 $R g_R$ 或 $b_R/g_R$ 的下界。显式控制只用到有限图的初始二点、一访及它们的矩阵范数。

## 只在当前矩阵上加权

沿用[公共时钟的记号](clock.md#公共时钟和普通腿的负矩)。可取任一有限连通零场铁磁球面图，$N\ge3$。三根轴为 $X,Y,Z$，各带 $\sqrt2$，小写轴 $(x,y,w)=(X,Y,Z)/\sqrt{ng}$，其中 $n,g>0$ 暂为任意常数。只读 $D$ 上的 $y$，大盒是任一包含 $D$ 及 $f$ 支撑的有限点集。$f\ge0$，$\|f\|\le C_0$。固定根 $i$，要求 $I_i(0)>0$。令
$$
 \begin{gathered}
    B=\|\widehat{xx^\top}\|_{\rm HS},\quad z=x+\mathrm i w,\qquad
    h^\top\mathcal K h=\frac{\widehat{z_i^2\bar z_h^2}}
                                   {\mathbb E z_i^2\bar z_f^2},
    \quad\Lambda=\lambda_{\max}(\mathcal K),\\
    U=\widehat{X_i Y_i x_f}/I_i(0),\quad F=(\mathcal K f)|_D .
 \end{gathered}
$$
过程时参为 $s$，即读 $O(s)=s y_D+W(s)$。对所有固定 $1\le p<\infty$，有
$$
 \boxed{\qquad
    \left\|\sup_{0\le s\le T}
     \frac{|U(s)|}{(1+B(s))^2(1+\Lambda(s))}\right\|_p
                        \le C_{p,C_0}(1+T)^2 .\qquad}              \tag{1}
$$
此式没有初始范数假设。它的权是逐时取值，不是时间最大值。

以 $\partial_j$ 表对当前 $y_j$ 实源微分。由[一访矩阵微分 (1)、(3)](../../replica/perron.md)，其中的横向矩阵是本页二点的两倍，
$$
   \|F\|\le C_0\Lambda,\quad
   \sum_j\|\partial_j F\|^2\le C\Lambda^2 B,\quad
   0\le\operatorname{drift}\Lambda\le C B\Lambda,\qquad
                 d[\Lambda]/ds\le C B\Lambda^2 .                   \tag{2}
$$
另由[矩阵元变差 (4)](../../replica/weak.md#控制行和与矩阵元的大值)，令 $K=\widehat{xx^\top}$，有
$$
       \sum_{a,b,j}|\partial_j K_{ab}|^2
               \le2\sum_{a,b,j} K_{ab} K_{aj} K_{jb}
               \le2 B^3 .
$$
因此 $0\le\operatorname{drift} B\le B^2$ 及 $d[B]/ds\le2B^3$，因为范数的 Hessian 算子范数至多为 $1/B$。用 $B>0$ 及正特征值单重即可逐份微分，固定图上也可先局部化。

记 $W_a=(1+B)^{-a}(1+\Lambda)^{-1}$，$a=1,2$，与布朗噪声符号分开。由 Itô，
$$
    |\operatorname{drift}W_a|\le C B W_a,\qquad
      \sum_j|\partial_j W_a|^2=d[W_a]/ds\le C B W_a^2 .              \tag{3}
$$
在每个确定 $s>0$ 对 $O(s)/\sqrt s$ 的真实密度用[散度 (4)](../../replica/finite.md#带权散度的高矩)。这一步是高斯混合的一般估计，与所引稿的红外尺度假设无关。由共同旋转 $U=\sqrt s\,\mathcal D F$，$\nabla=\sqrt s\,\partial$。具体地，转动 $Y,Z$，对 $X_i Z_i x_f$ 乘报告测试函数取无穷小旋转，测试微分处插入 $w_j$，故系数正是 $F_j$。有
$$
  W_1 U=\sqrt s\,\mathcal D(W_1 F)+\sqrt s\,F\cdot\nabla W_1 .
$$
而 $\|W_1 F\|\le C_0$，$\|\nabla(W_1 F)\|_{\rm HS}+\|F\|\|\nabla W_1\|\le C\sqrt s$，由 (2)、(3) 及 $\sqrt B/(1+B)\le1$。于是任意 $1<r<\infty$ 有
$$
                  \|W_1(s) U(s)\|_r\le C_r(\sqrt s+s).               \tag{4}
$$

取偶数 $r>p$，对 $V=W_2^r U^r$ 用 Itô。因 $U$ 是鞅，交叉项用 $d[U]$ 的非负项吸收，余下由 (3) 给漂移下界 $-C_r B V$。故 $V+C_r\int_0^s BV\,du$ 是非负次鞅。固定图时这些量在有界时段有确定界。由 $B W_2^r\le W_1^r$ 和 (4)，该次鞅的末时期望至多 $C_r(1+T)^{r+1}$。用弱一阶极大值估计，积分 $p/r$ 阶尾，即得 (1)。

## 去权及普通桥换律

再要求
$$
  B(0)+J_i(0)+\Lambda(0)\le C_0,\qquad
     c_0\sqrt g\le r_i(0)\le C_0\sqrt g .
$$
$J_i=n\|K_{i,\cdot}\|^2$。用[时钟 (3)](clock.md#公共时钟和普通腿的负矩)，固定 $L>1+C_0$。令 $d_i=I_i(0)/r_i(0)$。在普通桥律 $\pi_i$ 下，预测 $y_i$ 满足
$$
 \boxed{\displaystyle
      \left\|\sup_{s\le v(T)} |y_i(s)|/d_i\right\|_{L^p(\pi_i)}
                                 \le C_p\exp(C_p T^2)\qquad(T\ge1).} \tag{5}
$$
常数也依赖 $C_0,c_0,L$。同一上界适用于原报告律。这里 $v(T)$ 是每个根共用的，时钟本身不看 $I_i$。

确实，按时钟重参数化，(2)、(3) 前的 $B$ 界及行估计给
$$
   \mathbb E\sup_{s\le v(T)}(1+B+J_i+\Lambda)^p
                      \le C_p e^{C_p T}.
$$
也可直接用各对数的累计变差和绝对漂移不超过 $C L T$。故 (1) 立即给 $\sup_{s\le v(T)}|U(s)|$ 的同类上界。按[普通腿负矩证明](clock.md#公共时钟和普通腿的负矩)，$R_i=r_i/r_i(0)$ 满足
$$
 \Pr(\sup_{s\le v(T)}(-\log R_i)>a)
     \le C_p e^{C_pT-2pa}+e^{-c a^{3/2}/T}
                              \qquad(a\ge C(1+T)^2).
$$
对 $a\le C_p(1+T)^2$ 只用概率一，大于此值取 $C_p$ 足够大使第二项也至多 $e^{-2pa}$。积分得 $\|\sup R_i^{-1}\|_p\le C_p e^{C_p T^2}$。由于 $y_i/d_i=U/R_i$，用 Hölder 即得 (5)，换律时只乘 $R_i(v(T))\le C\sqrt{J_i(v(T))}$。

## 越过随四点亏损增长的阈值

在三维[可积二荷纪录](clock.md#公共时钟和普通腿的负矩)上，前述初始界对每个 $i\in D$ 一致，$|D|\asymp n$。带正底的大窗取法同该文。$C_0$ 固定后可从开始就用这里的 $L$。用[时钟费用 (9)](clock.md#可直接代入选档的精度)的 $\mathcal C_i$、$\delta$ 及 $u_j=2^{j-1}$。记第 $j$ 项为 $\mathcal C_i[j]$。由 (5)，
$$
        \sup_i \sum_{j=1}^m \mathcal C_i[j]
                    \le C_* e^{C_* u_m^2}\qquad(m\ge1).              \tag{6}
$$
因为 $0\le e_j\le1$，前 $j$ 档的鞅增量二阶矩之和恰为末次预测二阶矩，条件二阶矩的期望相同。求和的 $2m^3$ 损失可吸入指数。各固定 $R$ 的结论由充分大周期图取限，或直接在全格有限坐标后验上使用前两节。所有常数不随 $R$ 或 $m$ 改变。

令 $0<\delta<1$ 充分小，取 $m$ 为 $u_m\le c_*\sqrt{\log(1/\delta)}$ 的最大档，$c_*>0$ 充分小。对于 $A\ge0$，
$$
 \boxed{\displaystyle
    \frac1{|D|}\#\left\{i\in D:
             \sum_{j>m}\mathcal C_i[j]\le A\right\}
                  \le C\left(\delta^{1/2}+\delta A\right).}           \tag{7}
$$
确实这些根的总费用至多 $C_*\delta^{-1/2}+A$，代入倒数和的上界即可。有限 $R$ 的 $\delta$ 严格正也由单点四次下界得到。因此若沿纪录 $\delta\to0$，对任意 $0<\eta<1$，除去比例趋零的根，越过上述阈值后的尾和还必须大于 $\delta^{-1+\eta}$。没有用 W。阈值是**公共时钟**单位，不保证在原时间达到同一精度。此下界仍需一个独立尾部上界才会产生矛盾。
