# 弱幂的实际单位与固定微观点的二荷比单位

**研究推导，待复核。** 使用[真实三荷跨尺度下界](transport.md#结论)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点原温度周期热力学极限、W、宽二荷纪录 $r\ll s$ 和内端向外正则半径。以下两项使用不同的精度。

## 纯弱远幂

取[弱远腿的标准光滑轴盒](../duplicate/farword.md#结论) $w_s$ 及其中的 $u_0,\lambda_j$。则[纯反号表的相对点界及平方和](../duplicate/farword.md#结论)与[整张回归 (1)](../duplicate/weakpower.md#任意弱远磁幂在自身单位下的整张平方和)均适用于全部固定有限 $N\ge3$。确实两文中分量限制只用于前一文的 (3)。按[实场高荷下界 (1)](dilution.md#有限图结论)取 $f=u_0,\ w=w_s$，两窗分别按概率归一，则 $V_f\lesssim g_r,\ D_{f|w}\le V_w\lesssim g_s,\ L\asymp g_s$。因此
$$
          \boxed{\quad
             \lambda_j\gtrsim_j (g_s/g_r)^{\binom j2}
                              \gtrsim_j (r/s)^{\rho\binom j2}.
              \quad}                                               \tag{1}
$$
最后一步由[外端的普通增长](../twoplane/regular.md#结论)。配对用 $G(0,w_s)$ 或 $G(u_0,w_s)$ 归一只差 $1+o(1)$。这就给出所缺的幂下界，此处没有处理再添真二荷的相对精度。

## 二荷比幂与真实原点

现在取[两层退化](vanishing.md#结论)的 $\theta=d_s/d_r\to0,\ \delta_j=\theta^{(j-1)_+}$，允许外窗 $H$ 为任意支在同侧 $s$ 级轴盒、有界密度、$G(0,H)=1$ 的窗，仍取 $W=g_r H,\ X=-\mathrm iS(W),\ Y=-\mathrm i\bar S_0$。对 $0\le j\le3$，
$$
           X^j/\delta_j,\qquad X^j Y/\delta_j,\qquad
                       X^jY^2/(\alpha d_r\delta_j)
$$
在离根有正距坐标间隙的内侧磁盒上，都有[两层传递](../duplicate/boundary.md#回到微观根)的强回归，取**精确原点**。系数为 $\ell_j=\lim\lambda_j/\delta_j$，允许 $\ell_3=0$。只须修改[轴盒固定原点](fixedroot.md#分离区逐点移动)的两步。

第一步是互离区域共同移动。带真二荷的表按 $d_r$ 作单位，先不除 $\delta_j$。由[两端各保留一份二荷 (1)](fixedroot.md#将两枚反射双荷各自保留一次)，任意坐标三阶格差上界为 $C s^{-3}$，因为空带沿法向或横向均有[转移谱乘子](../../continuity/prediction.md#跨空带的微分)上界。只含一枚 $Y$ 时同样成立，反射平方直接按普通配对抽取，净荷仍强制至少 $j$ 条跨线。此差分估计及以下点值估计均对内团的 $O(r)$ 共同平移一致。

还须在更长平移段上使用点值界。对沿一根坐标的长度 $c s$ 平移，远窗相对移动后的距离仍在 $s$ 级。于互离测试位置，未除 $\delta_j$ 的表有 $O(\delta_j)$ 上界。具体地用[两组同时提取 (4)](../duplicate/doubleweak.md#两个小量可以同时提取)及紧随其后的对数凹，普通正负窗分别取实际测试位置的等权和。正负位置间互离，互配有界；两弱腿对两普通位置、真二荷对两普通位置，即使伙伴重复也适用两团上界。一真根的情形同一论证只选出一次真根。移动普通 Wick 扣除的子表仍同样。原几何所用空带只需将 $c$ 取足够小。

令 $L=\lfloor c' s\delta_j^{1/3}\rfloor$。有 $L/r\to\infty$，因为
$$
       \theta=(b_s/b_r)(g_r/g_s)\gtrsim (r/s)^{\rho-1},
                  \qquad 2(\rho-1)<3.
$$
前式用外端纪录与[轴值比较 (6)](../../continuity/prediction.md#逐点的尺度比较)。沿 $0,L,2L$ 的二次插值给一步格差
$O(\delta_j/L+L^2/s^3)=O(\delta_j/L)$。例如用初点的二阶前向 Newton 多项式在 $L,2L$ 步处求解首差，余项至多 $C L^3/s^3$。于是 $O(r)$ 移动的误差为 $o(\delta_j)$。与典型位置的强回归比较，得互离区的结论。

第二步是近对。对 $j=2,3$ 取稳定插入
$$
       \frac{(\theta t+X)^j}{\theta^{j-1}}
                        (1-\tau Y^2/d_r),\qquad t,\tau>0 .
$$
其期望为 $\theta t^j-\binom j2 \tau t^{j-2}\pi[X^2Y^2]/(\theta d_r)$，有界且绝对值有正底，因为
$\pi[X^2Y^2]\sim 2\alpha d_s$ 由[外尺度的微观根](pairwise.md#两端的系数)给出。取有限个固定参数插值即可。插入后的逐点均值有界，二点修正仍为 $O(1+\sqrt{K(i,k)})$。对于一枚普通腿或两枚同号普通腿，用上节所用的两组同时提取，允许两枚同号位置重合。两枚异号普通腿只需改动[近对估计](fixedroot.md#在近对上保持平方一致可积)中的一项，即那里
$$
         \pi[Z^2 B\bar S_k]\ \pi[B^2 Z S_i]\lesssim\theta d_r
$$
由两团上界，且 $P\lesssim\theta d_r$。故除以这份单位后仍有该页相同的二点修正界。只取一次 $Y$ 时换用 $(\theta t+X)^j(1+\tau Y)/\theta^{j-1}$，期望为 $\theta t^j-j\tau t^{j-1}$，异号修正仅涉及 $X Y$，由空背景四标签三角即得。$j\le1$ 或没有 $Y$ 的表可直接用原有强回归或另取 $(1+tX)(1+uY)$ 直接按未放大的固定原点证明。按新均值协方差下的平方一致可积性，再插值取出所需项，证明固定原点结论。

## 任意轴盒的最低三荷

因此[退化跨尺度结论 (1)](vanishing.md#结论)可将外窗改为轴盒上任意有界密度的物理根势一窗。该页所用普通列乘上 $nP_i$ 后仍只是固定几何下的有界变换。$\lambda_3/\theta^2$ 的极限与这些窗的选取无关，由[三层传递中的核行证明](../duplicate/scaled.md#单侧输入与两个小量)，将其中的最内层和中间层分别取作此处的 $r,s$，不需要更外层。故若 $\lambda_3/\theta^2\to\beta>0$，
$$
                  \boxed{\qquad
             \liminf\frac{m_3(s)}{\lambda_3 m_3(r)}\ge c_*>0 .
                         \qquad}                                    \tag{2}
$$
这是选取外盒极小窗所得的结果。若 $\lambda_3=o(\theta^2)$，本页 (1) 虽保留了纯弱远幂的信号，在带真二荷的表里并未达到同一精度。
