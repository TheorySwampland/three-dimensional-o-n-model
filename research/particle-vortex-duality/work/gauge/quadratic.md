# 全实质量轴的二次压强界与平方可和源

**研究推导，待复核。** 取[早停压强法](pressure.md)与[全轴热场](thermal.md)的参数和加法中心，保留[活动区二次型](coercivity.md)用到的局部上界。记 $P_N,P$ 为单位物理体积压强扣除 $t=0$ 仿射切线后的函数及其任一子列极限。

## 二次压强

对固定 $\kappa,d,e$ 存在 $C<\infty$ 使
$$
                      0\le P(t)\le C t^2
                          \qquad(t\in\mathbb R).
\tag{1}
$$
对每个 $T\ge1$，同样的界对 $P_N$ 在 $[-T,T]$ 上成立，要求 $N$ 充分大，门槛可以依赖 $T$。没有断言全部 $t$ 的二阶导数有共同上界。

**证明。** 对 $t\ge1$ 按[共同停止高度](pressure.md#选一个共同的停止高度)令 $T=t$，$i$ 满足所有固定下界，$b=d5^{-i}\asymp_{d,e} t^{-1}$，$r=e\sqrt b$，$V_i=M^35^{3i}$。用[活动区估计 (1)](coercivity.md#结论)替代原来每个未移除粗站的 $2K$ 上界。其余各项的费用都是常数乘 $\sum_{h\ge i}(|R_h|+|H_h|)$，可由[原有价格](../diagonal/history.md#保留区与有符号权重的总量)的一份 $\mathrm{costF}$ 支付，包括 $R_i$，因为该站点数已有 $l_i$ 系数。故对真实有限环面，
$$
              \log[Z(t)/Z(0)]\le D(t)+C r^2V_i+C V_0 ,
\tag{2}
$$
$D$ 如[真空步的常数 (3)](pressure.md#活动积分的商)。在[共同线性项的估计](pressure.md#去掉共同的线性项)中，保留每个几何级比和 $E_b=r$，对 $|u|\le t$ 得
$$
  |D(u)-uD'(0)|
       \le C V_i\left(\frac{u b}{2e^2}\right)^2
                     \big(r^3(1+|\log r|)^{24}+r^4+b^2 r^2\big).
\tag{3}
$$
右边至多 $C r^2 V_i$。

还需保留斜率的精度。沿用[负的固定参照点 $-\tau$](pressure.md#去掉共同的线性项)，有
$$
              \left|\log[Z(-\tau)/Z(0)]-D(-\tau)\right|
                               \le C V_i b^2 .
\tag{4}
$$
原最粗层及真空分量的误差为 $O(V_0)$，可被右端吸收。对高度 $h<i$ 的每一步，真空步密度的差在求和后等于对应带窗对数积分的差，符号按[压强分解](../diagonal/pressure.md#分解配分)。该步输入的相互作用差 $B$ 满足 $\|B\|\le C5^{-h}$。令 $r'=g_{h+1}$、$x=a_{h+1}$、$m=V_{h+1}$。在两输入的线性插值上做一次方向微分，只需估计步作用增量 $\mathcal B(y)$ 的期望。由[真空方向界 (8)](../diagonal/pressure.md#真空上的质量差)、[Hessian 与二次矩界 (4)–(5)](../diagonal/pressure.md#带窗实积分的统一二次界)，
$$
 \begin{aligned}
       \|\nabla\mathcal B(0)\|_2&\le C\sqrt m\, x r' 5^{-h},\\
       \sup_y\|\nabla^2\mathcal B(y)\|&\le C (r')^2 5^{-h},\qquad
                              \mathbb E\|y\|_2^2\le C m .
 \end{aligned}
$$
$\mathcal B(0)=0$，$x/r'=\sqrt{a_{h+1}}/e$ 对固定电荷有界。于是每步差至多 $C V_{h+1}5^{-2h}$，对 $h<i$ 求和得到 (4)。

从凸性、(3) 在 $u=-\tau$ 处及 (4)，
$$
                  V_{\rm phys}p'(0)\ge D'(0)-C V_i b^2 .
$$
用 (2)、(3) 在 $u=t$ 处，得
$$
   V_{\rm phys}[p(t)-p(0)-tp'(0)]
                  \le C V_i(r^2+t b^2)+C V_0.
$$
除以物理体积 $V_{\rm phys}=b^3 V_i$ 即 $O(t^2)$。在给定紧区间 $1\le t\le T$ 只需有限个停止高度，取共同体积门槛再取热力学极限。$t$ 在零点小区间及负半轴已有[原二阶界](../diagonal/segment.md#二阶响应给局部指数矩)，中间的正紧区间用[原有限上界](pressure.md#结论)即可。故同一个 $C$ 适用于全部 $P_N$ 的所述范围及每个 $P$。

## 任意平方可和的背景质量

对任意基线的 $t=0$ 联合聚点，实热窗有
$$
              \log\mathbb E_0 e^{T(f)}
                        \le4e^2 C\|f\|_2^2 .
\tag{5}
$$
由[棋盘压强式](thermal.md#从压强到全部紧支窗)代入 (1) 即得。故 $T$ 和 $Y$ 均在全部实 $L^2$ 上线性连续到任意有限次随机矩空间，联合整函数在有限组 $L^2$ 测试上定义。每个实 $v\in L^2(\mathbb R^3)$ 给出[精确改权](thermal.md#结论)
$$
        L_v=\frac{d\mathbb P_{0;v}}{d\mathbb P_0}
                =\exp[-T(v)/(2e)]/\mathbb E_0\exp[-T(v)/(2e)] .
$$
分子分母严格正，$v$ 可以无界且没有紧支撑。任意 $1\le p<\infty$ 有
$$
        \|L_v\|_{L^p(\mathbb P_0)}
             \le \exp(Cp\|v\|_2^2),\qquad
        \mathbb E_0\log L_v^{-1}\le C\|v\|_2^2 .
$$
因为 $\mathbb E_0 T(v)=0$，分母至少一。近似 $v$ 可用任一保持 $L^2$ 收敛的有界紧支列，指数的一致可积性给 $L_v$ 在每个上述 $L^p$ 中的连续性。若从格点实现一般 $v$，先用这种逼近再按格距对角选择；(1) 对于固定层没有同时控制无穷大的格点幅度。由[联合律唯一性](../diagonal/reconstruct.md)，用指定中心时这里没有进一步的连续子列选择。

现在设 $t$ 是下列任一种点。

* 受控有隙段内的点，该点附近 $P$ 有有界二阶导数。
* $P$ 有有限二阶 Taylor 展开的点，这包括几乎每个实数。

取 $\widetilde T_t(f)=T(f)-q_t\int f$，$q_t=-2eP'(t)$。由 (1) 及该点的二次展开，
$$
               0\le P(t+u)-P(t)-P'(t)u\le C_t u^2
                          \qquad(u\in\mathbb R).
$$
确实小 $u$ 用展开，远离零的 $u$ 用 (1) 及 $|t|,|P'(t)|$ 固定即可。因而以 $\widetilde T_t$ 取代 $T$，该点也有 (5) 及全部 $L^2$ 密度结论。此处在非零均值下先减去常量分布才向所有平方可和窗延拓。若 $t$ 是压强折点，只用 (1) 及凸性仍有
$$
       \log\mathbb E_t e^{T(f)}
                   \le C_t\big(\|f\|_1+\|f\|_2^2\big),
$$
故 $L^1\cap L^2$ 质量变化可作同样的改权。

## 一个不依赖测试幅度的尾结论

在 (5) 的任一基线，令 $v\in L^2$，$v_R=v\mathbf1_{\{|x|\le R\}}$。若基线有联合反射质量隙 $M>0$，则对固定紧支测试生成的 $A\in L^2(\mathbb P_0)$ 及其平移 $\tau_x A$，
$$
   \left|\mathbb E_{0;v}\tau_x A-\mathbb E_0 A\right|
       \le C_{v,M}\|A\|_2\big(\|v-v_{|x|/2}\|_2+e^{-M|x|/4}\big)
$$
当 $|x|$ 足够大，门槛依赖 $A$ 的支撑。事实上由 $|e^u-e^w|\le |u-w|(e^u+e^w)$、(5) 和 Hölder，$v\mapsto L_v$ 在有界 $L^2$ 球上向 $L^2(\mathbb P_0)$ 局部 Lipschitz。先丢掉半径 $|x|/2$ 之外的尾，再用[联合谱隙](../diagonal/local.md#结论)沿 $x$ 方向分开剩下两支撑，反射范数受普通二阶矩控制。特别是任何这种固定背景都不改变远处的局部真空极限。齐次的非零常量不在全空间 $L^2$ 中，仍需单独研究[耗尽极限](exhaustion.md)。
