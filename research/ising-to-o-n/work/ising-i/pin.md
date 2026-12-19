# 一个钉扎点的严格二荷损失

任意有限铁磁 XY 图用单位自旋 $z_i=X_i+\mathrm iY_i$，耦合非负，无外场，$G_{ij}=\langle z_i\bar z_j\rangle$。设 $x$ 的非零邻边有 $d\ge1$ 条，其耦合在 $[j_0,j_1]$，其中 $0<j_0\le j_1<\infty$。平行边可先合并。对其余顶点的任意非负权 $f$ 令 $z_f=\sum f_i z_i$。则

$$
\boxed{\quad 0\le H_{ff}(x):=\langle z_f^2\bar z_x^2\rangle
\le (1-c)G_{fx}^2,\qquad c=c(d,j_0,j_1)>0.\quad} \tag{1}
$$

例如令 $r=I_1(j_0)/I_0(j_0)$、$T=2d/r$，可取

$$
c=\min\{1/2,\,1/[d j_1(T^2-1)^2]\}.
$$

这是对任意宽的同一个测试 $f$ 的估计。把 $f$ 的两份换成不同权重后，严格损失可以完全消失，例如树上从两个不同分支接向 $x$ 的两腿。$f$ 支撑避开钉扎点的假设也不可直接删除。

## 正场二次型

先在一般有限图上加非负外场 $h_i X_i$，记 $M_i=\langle X_i\rangle_h$，$K_h(i,j)=\langle Y_iY_j\rangle_h$，$C_h(i,j)=\operatorname{Cov}_h(X_i,X_j)$。有矩阵不等式

$$
A_h=K_h-C_h\succeq0,\qquad A_h(i,j)=M_iM_j-\langle z_i z_j\rangle_h . \tag{2}
$$

这里的正半定性允许任意实系数，单凭逐项非负并不能得到。为证明它，使用[带荷偏导稳定性](../lee/response.md)中的实系数多项式逼近，把源写为 $\sum_i(q_i z_i+p_i\bar z_i)$。逼近多项式对所有 $\Re q_i,\Re p_i>0$ 不为零，且所有非零单项式总正负次数相等。令 $q=p=h/2$ 暂时处处严格正，固定任意实 $v$，只将 $q$ 改成 $q+\lambda v$。当 $\lambda$ 非实时，可选 $|\zeta|=1$ 使 $\Re\zeta>0$ 且 $\zeta\lambda$ 为纯虚数。全部正荷源乘 $\zeta$、负荷源乘 $\bar\zeta$ 不改变多项式，而这些变量的实部都严格正。故单变量多项式沿任意实 $v$ 的这一限制只有实零点，零点不能在原点。其对数在原点的二阶导数即为负的零点倒数平方和，常数多项式取零。令截断阶数趋于无穷，局部一致收敛给出

$$
\langle z_v^2\rangle_h-\langle z_v\rangle_h^2\le0.
$$

对 $h$ 含零分量的情形取正场极限，利用 $Y$ 反射对称性即得 (2)。同理可将正半定性用于只改变负荷变量的方向。

## 从单方向响应得到严格损失

令 $h$ 在 $d$ 个点上介于 $j_0$ 与 $j_1$，其余为零。记 $m_i(t)=\langle X_i\rangle_{th}$。全局旋转分部积分给 $K_h h=M$，故

$$
(A_h h)_i=m_i(1)-m_i'(1).
$$

[正场响应的单点谱表示及次可加性](../lee/response.md)给出 $m_i(t)/t=\int (1+t^2 y)^{-1}d\rho_i(y)$，其中 $\rho_i$ 有限非负。对 $T>1$，比较两个有理函数，

$$
m_i(1)-m_i(T)/T
=(T^2-1)\int\frac{y}{(1+y)(1+T^2y)}\,d\rho_i(y)
\le\frac{T^2-1}{2}(A_h h)_i . \tag{3}
$$

在仅有一个外场 $sX_j$ 时，对 $z_j$ 条件化和整体旋转给 $m_i=G^0_{ij}I_1(s)/I_0(s)$，$G^0$ 指该图的零场点积。正场均值的单调及次可加性于是给

$$
m_i(1)\ge r\max_{j\in\operatorname{supp}h}G^0_{ij},\qquad
m_i(T)\le\sum_{j\in\operatorname{supp}h}G^0_{ij}\le (d/r)m_i(1).
$$

取前述 $T$，(3) 推出 $A_h h\ge M/(T^2-1)$ 逐项成立。对任意 $f\ge0$ 用 (2) 的 Cauchy–Schwarz 不等式以及 $h^\mathsf T A_hh\le h^\mathsf T K_hh=h^\mathsf T M\le d j_1$，得到

$$
f^\mathsf T A_h f\ge
\frac{(f^\mathsf T M)^2}{d j_1(T^2-1)^2}.
$$

将原图的所有自旋同转使 $z_x=1$，去掉 $x$ 后余图恰有外场 $h_i=J_{ix}$。此时 $M_i=G_{ix}$ 及 $\langle z_i z_j\rangle_h=\langle z_i z_j\bar z_x^2\rangle$。代回得 (1)，非负性由有向流展开。有限体积自由边界沿任何局部弱极限传递此式，再以绝对可和性允许无限支撑的非负权。

## 开迹含义

取[双副本](trace.md)的两端 $a,b$ 按 $f_a f_b$ 求和，在固定端点标签和无向总图以后独立两次配对，仍每圈带权 $2$，称两条开迹为 $P,Q$。首迹访 $x$ 的质量为 $G_{fx}^2$，二者同访 $x$ 的质量由[定向数恒等式](../switch/identity.md)恰为 $H_{ff}(x)$。因此

$$
\Pr(x\notin Q\mid x\in P)\ge c
$$

只要条件事件质量非零。与[单个端点的尖锐比较](harmonic.md)相比，此处允许 $a,b$ 分开。结论的访问集合仍是一个点，不能由此推出第二条开迹避开以 $x$ 为中心的固定物理窗口。

更一般地，(2)–(3) 对非负 $h$ 不要求支撑数有统一上限。若某个 $T>1$ 及 $0<\delta\le1$ 满足 $f^\mathsf T m(T)\le(1-\delta)T f^\mathsf T m(1)$ 且 $h^\mathsf T M>0$，有

$$
f^\mathsf T A_h f\ge
\frac{4\delta^2 (f^\mathsf T M)^2}{(T^2-1)^2 h^\mathsf T M}.
$$

这个版本可用于稀疏软钉扎。要用于宏观屏幕，仍需选出既能阻止开迹穿越、又有适当响应控制的源。
