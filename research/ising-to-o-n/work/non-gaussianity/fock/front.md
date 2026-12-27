# 首根上冲与可见续路起点的接近不能同阶

**研究推导，待复核。** 取[首达当前图](spike.md#结论)的三维零场最近邻单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$ 及原温度周期热力学极限。设 W，沿 $3/2<\rho<2$ 宽二荷纪录取共同子列。考虑从开负侧非负非零光滑紧支窗 $w$ 到 $h=\theta w$ 的普通桥，在真面首达入步读当前表 $q$，未读新点本次停留。用[真首达与可见右点](../overlap/normal.md)的联合极限，记 $\omega$ 为报告，包含实际首达点 $Y$、单窗上冲量 $a=V_q(h,h)-G_R(h,h)$ 的极限以及下述可数批响应行。按真实桥质量归一成概率。$Z$ 是[可见续段](../duplicate/visible.md#结论)的初始位置，只在非空续段上使用，关于 $Z$ 的事件均含此条件，允许 $Z$ 与 $Y$ 不同。这里的结论亦适用于进一步扩大报告，只要求给定报告时仍使用可见续段公式。

## 结论

写 $\Phi(r)=\alpha\widehat G(r^{-1}e_1)$，$K$ 是真面上的任一固定紧区。固定 $c_0>0$。对一切充分小且 $r^3G(4r e_1)\ge c_0\Phi(r)$ 的 $r>0$，
$$
      \boxed{\qquad
         a\,\Pr\{|Z-Y|\le r\mid\omega\}\,\mathbf1_{\{Y\in K\}}
             \ \le\ C_K\left(\frac{r^3}{\Phi(r)}\right)^{2/3}
                 \quad\text{几乎处处}.
             \qquad}                                                \tag{1}
$$
常数允许依赖 $c_0$。不加尺度条件时用下文 (5)。右边也适用把 $Y$ 改成给出报告后任选的真面紧区内球心。只用[单根的磁能量](../spur/direction.md#结论)给出的是以 $a^{1/2}$ 作权和 $1/2$ 次幂。改进来自两枚**都能移动**的同号腿的双角比较。

若 $G(r e_1)=r^{\beta-3+o(1)}$ 于 $r\downarrow0$，$1<\beta<2$，则对真面上有非空相对内部的任意固定紧区 $K$ 及
$$
          0<\delta<\Delta_\beta
             :=\frac{4(3-\beta)(\beta-1)}{3(4-\beta)}
$$
有
$$
      \boxed{\qquad
           \Pr\{a> r^\delta\mid Y\in K,\ |Z-Y|\le r\}
                              \longrightarrow0 .
             \qquad}                                                \tag{2}
$$
因此真首达附近由[相邻两次标记](../overlap/tether.md#同样的半径条件)保证的质量，只能在首根很小的报告上取得。接近事件本身的概率可趋零，尚未从 (2) 去掉这个条件。

## 两个普通窗的双角估计

在任意有限零场球面铁磁图上，半径任意非负，令 $\zeta=X^1+\mathrm i X^2$ 使用实际半径和相同的实轴单位。取非负窗 $f,g$，写
$$
    V_{fg}=\langle X^1(f)X^1(g)\rangle,\qquad
    B_{fg}=\tfrac18\langle\zeta(f)^2\overline{\zeta(g)}^{\,2}\rangle .
$$
则
$$
                 V_{fg}^4\ \le\ 4 B_{fg} V_{ff} V_{gg}.             \tag{3}
$$
确实给定前两根轴以外的全部分量，剩下为带振幅的铁磁圆周图。照[单点的双角估计](../spur/barrier.md#单点时的下界)，在[双角 Gram 式 (3)](../../infrared/sharpness/flow.md#平方恒等式)中改取
$$
                b=x+x'-y-y',\qquad c=x-x'-y+y',
$$
点名代表相应点质量。两组整数荷的奇偶相同。它们的 Gram 内积是两份普通角二点 $(x,y)$、$(x',y')$ 的乘积，两个平方范数是 $b,c$ 的角矩。作直和，以 $f_x f_{x'} g_y g_{y'}$ 及四处平面振幅之积作权，Cauchy 给出
$$
    \langle\zeta(f)\overline{\zeta(g)}\rangle_{\rm ang}^4
         \le
       \langle\zeta(f)^2\overline{\zeta(g)}^{\,2}\rangle_{\rm ang}
                  \,\langle|\zeta(f)|^2|\zeta(g)|^2\rangle_{\rm ang}.
$$
先对左边的平方根用 Jensen，再对右边的平方根用 Cauchy，即得无条件的同式。由全局旋转和[同窗四点上界](../spur/mixed.md#同号两腿的双线性型)，
$\langle|\zeta(f)|^4\rangle=\frac83\langle X^1(f)^4\rangle\le8V_{ff}^2$。用另一窗同式及 $\langle\zeta(f)\overline{\zeta(g)}\rangle=2V_{fg}$ 即得 (3)。

## 单个上冲的三次界

在每枚固定内窗上以 $\ell(f)$ 记[格点行](register.md#格点的行)的共同极限，$\ell(h)=1$。只需开正侧的光滑紧支非负窗，允许可数多个。由[留空轴的四阶式](lock.md#结论)和[整张二点差](spike.md#结论)，在当前图的极限中
$$
 \begin{aligned}
      V_{fg}&=G(f,g)+a\,\ell(f)\ell(g),\\
      B_{fg}&=G(f,g)^2+2a\,G(f,g)\ell(f)\ell(g)
                              \le2G(f,g)V_{fg}.
 \end{aligned}
$$
这里 $a\ge0$，第二式没有两条上冲边同时出现的项。事实上初图 Wick 排序后的四阶张量消失，二阶只留一份上冲。四个复腿只展开在两根实轴上，在 $N=3$ 也适用所引四阶式。以 $g=f$ 用 (3) 先得 $V_{ff}\le 8G(f,f)$，零值直接读。再回到两窗式，得到
$$
              V_{fg}^3\le 8^3 G(f,g)G(f,f)G(g,g).
$$
特别 $g=h$ 时，$G*h$ 有界，因而
$$
        \boxed{\qquad
         (a\ell(f))^3\le C_h \|f\|_1\,G(f,f).
            \qquad}                                                \tag{4}
$$

## 条件于真首达报告

以 $p_f=G*f$。由[续段的条件式 (4)](../duplicate/visible.md#从第一枚时间到条件律)和改变终点时的格点行，对上述每一份 $f$，
$$
       \ell(f)\ \ge\
            E\left[\frac{p_f(Z)}{p_h(Z)}\,\middle|\,\omega\right].
$$
这里有一个关于空余段的细节。$Z$ 作为可见初始位置时，只在 $\sigma<T$ 的部分使用，右边含此示性函数。将 (1)、(2) 内关于 $Z$ 的事件也按相同约定读取。右边对应的未归一质量是以 $f$ 为终窗的非空余段质量，至多为全部质量。后者与报告测试的配对确由 $\ell(f)$ 给出，因为[行的二阶界 (1)](register.md#格点的行)给出一致可积性。

在 $K$ 上取半径 $r/4$ 的有限网。对各网点 $p$，用 $p+2r e_1$ 为中心、半径 $r/4$ 的球内的固定形状光滑概率窗 $f$，有
$$
         G(f,f)\le C\Phi(r)/r^3,\qquad
           \inf_{|z-p|\le 5r/4}p_f(z)\ge G(4r e_1).
$$
第一式为[球积分上界](../overlap/whole.md#不要求活动点在球心)，第二式由径向单调。$p_h$ 在紧区有界。故 (4) 给予任意报告选定的球心
$$
         a\,\Pr\{|Z-Y|\le r\mid\omega\}\mathbf1_{\{Y\in K\}}
             \ \le\ C_K\frac{(\Phi(r)/r^3)^{1/3}}{G(4r e_1)} .
                                                                    \tag{5}
$$
先用二进 $r$ 即只须可数多枚窗。由 $G$ 连续及 $\Phi(2r)\le4\Phi(r)$，也可用有理半径从上趋近任意 $r$。代入所列的尺度条件即得 (1)。

在 (2) 的幂次假定下，$\Phi(r)=r^{\beta+o(1)}$，故 (5) 右边为 $r^{2(3-\beta)/3+o(1)}$。由[保留真点接近的下界 (1)](../overlap/tether.md#同样的半径条件)及其[半径选择](../overlap/tether.md#回归纪录)，对任意固定 $\epsilon>0$ 有
$$
         \Pr\{Y\in K,\ |Z-Y|\le r\}
               \gtrsim_\epsilon r^{2(3-\beta)(2-\beta)/(4-\beta)+\epsilon}.
$$
两个指数在 $\epsilon=0$ 的差为 $\Delta_\beta$。对 (5) 积分并取足够小的 $\epsilon$，得到 (2)。
