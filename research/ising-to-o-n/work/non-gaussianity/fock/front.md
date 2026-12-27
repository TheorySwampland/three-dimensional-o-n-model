# 首根上冲与可见续路起点的接近不能同阶

**研究推导，待复核。** 取[首达当前图](spike.md#结论)的三维零场最近邻单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$ 及原温度周期热力学极限。设 W，沿 $3/2<\rho<2$ 宽二荷纪录取共同子列。从开负侧非负非零光滑紧支窗 $w$ 到镜像终窗 $h=\theta w$，在真面首达入步时读当前图 $q$，未读新点的本次停留。用[真首达与可见右点](../overlap/normal.md)的联合极限，记 $\omega$ 为报告，包含实际首达点 $Y$、单窗上冲量 $a=V_q(h,h)-G_R(h,h)$ 的极限和下述可数批响应行。按真实桥质量归一成概率。$Z$ 是[可见续段](../duplicate/visible.md#结论)的初始位置，允许与 $Y$ 不同。关于 $Z$ 的事件与积分均只计非空续段 $\sigma<T$。

## 结论

对真面上任一固定紧区 $K$，几乎处处有
$$
 \boxed{\qquad
  \mathbf1_{\{Y\in K\}}\, a\, E[G(Z-Y)\mid\omega]\le C_K,
       \qquad
     G(r e_1) E[a\,;\ Y\in K,\ |Z-Y|\le r]\longrightarrow0
                                           \quad(r\downarrow0).
        \qquad}                                                     \tag{1}
$$
若 $a=0$，涉及它的乘积都按零读。也可以把 $Y$ 换成给出报告以后任选的真面紧区内球心，第二式中球心先固定为报告的函数再送半径。此处直接保留[两枚正平方的一次比较](../largefield/boost.md#逐点比较)，不要求 $r^3G(r e_1)$ 和 $\Phi(r)=\alpha\widehat G(r^{-1}e_1)$ 一致可比。

若 $G(r e_1)=r^{\beta-3+o(1)}$ 于 $r\downarrow0$，$1<\beta<2$，则对真面上有非空相对内部的任意固定紧区 $K$ 及
$$
          0<\delta<\Delta_\beta
             :=\frac{\beta(3-\beta)}{4-\beta}
$$
有
$$
      \boxed{\qquad
           E[a\mid Y\in K,\ |Z-Y|\le r]=o(r^\delta).
             \qquad}                                                \tag{2}
$$
若有双边常数幂律，$\delta=\Delta_\beta$ 也成立。特别地，在这份接近事件内，$a>r^\delta$ 的条件概率趋零。接近事件本身的概率可趋零，尚未从 (2) 去掉这个条件。

## 条件于真首达报告

用 $p_f=G*f$。给开正侧光滑紧支非负窗 $f$，记 $\ell(f)$ 为[格点行](register.md#格点的行)的共同极限。只需在可数稠密表上读。由[两个普通窗的正平方比较](../largefield/boost.md#用于任意两个固定磁窗)，
$$
                    a\ell(f)\le C G(f,h),
$$
因为 $\ell(h)=1$。这里用同一报告内的两个窗，$C$ 与两窗的尺度无关。只用[双角的三次比较](../returnpath/cube.md#有限图)会将此式换成 $(a\ell(f))^3\le C_h \|f\|_1 G(f,f)$，在窗缩向球心时丢失幂次。

由[续段的条件式 (4)](../duplicate/visible.md#从第一枚时间到条件律)和改变终点时的格点行，
$$
       \ell(f)\ \ge\
            E\left[\frac{p_f(Z)}{p_h(Z)}\,;\,\sigma<T
                                   \,\middle|\,\omega\right].
$$
确实右边对应的未归一质量是以 $f$ 为终窗的非空余段质量，至多为全部质量。后者与报告测试的配对由 $\ell(f)$ 给出，因为[行的二阶界 (1)](register.md#格点的行)保证一致可积性。此处的 $Z$ 是停时后立即可见的右点，未要求已经进入开正侧。

合并可得在 $\{a>0\}$ 上，对任意 $x$ 在闭正侧，
$$
       a\, E\left[\frac{G(Z-x)}{p_h(Z)}\,;\,\sigma<T
                                   \,\middle|\,\omega\right]
                                \le C p_h(x).                       \tag{3}
$$
事实上先同时对上述可数批非负窗取结论，按给定报告的条件概率核积分，取缩向 $x$ 的内侧光滑概率窗，用正核下半连续和 Fatou 即可。因此可以按报告选点。令 $x=Y$，$p_h$ 在全空间有上界。由于 $G(0)=\infty$，$\{a>0\}$ 上条件于报告的 $Z$ 在 $Y$ 没有原子。在 $|Z-Y|\le r$ 时有 $G(r e_1)\le G(Z-Y)$，用可积性和支配收敛得到 (1)。

## 保留接近事件

由[保留真点接近的下界 (1)](../overlap/tether.md#同样的半径条件)及其[半径选择](../overlap/tether.md#回归纪录)，对任意固定 $\epsilon>0$ 有
$$
         \Pr\{Y\in K,\ |Z-Y|\le r\}
                \gtrsim_\epsilon r^{2(3-\beta)(2-\beta)/(4-\beta)+\epsilon}.
$$
双边常数幂律时可取 $\epsilon=0$。将 (1) 的第二式除以此概率和 $G(r e_1)$ 的乘积，两个幂次相减给
$$
                (3-\beta)-\frac{2(3-\beta)(2-\beta)}{4-\beta}
                      =\Delta_\beta.
$$
这证明 (2)。
