# 首个指数时间标记的极限分布

**研究稿，待复核。** 用[成对插入](scalar.md)的临界自由 XY、磁高斯、二荷合格子列及 $3/2<\rho<2$。对非负光滑紧支磁窗 $f,g$ 按[普通桥](chain.md#实际时间的幂)取未归一化测度，先从 $a$ 向 $b$ 读取。取非负有界连续紧支 $w$，从出发起只计
$$
      \text{在点 }x\text{ 的一次计时量}
         =\frac{w(x/R)}{R^3 b(R)}\cdot\text{该次实际停留时间}.
$$
用独立速率 $\lambda>0$ 的指数变量做首标记，位置除以 $R$ 后记为 $X_*$。若这条桥的总计时量不足，就无标记。$A=a/R,\ B=b/R$ 表实际两端。

## 结论

取有界开球 $E$ 包含全部窗口闭包，写 $V=\sqrt w$，$G_E$ 是 $G$ 限在 $E$ 上的积分算子，
$$
  K_w=V G_E V,\qquad
  V u_f^\lambda=(I+\alpha\lambda K_w)^{-1} V Gf,\qquad
  (Gf)(x)=\int G(x-y)f(y)\,dy .
$$
这里 $V$ 作为乘法算子使用，未乘 $V$ 的 $u_f^\lambda$ 可取 $Gf-\alpha\lambda G(w u_f^\lambda)$。$\alpha>0$ 取[磁链 (2)](identity.md)的常数。对任意有界连续 $\psi$，
$$
 \boxed{\quad
   \lim_R\int \mathbf1_{\{\text{有标记}\}}\psi(X_*)\,d\Pi_{fg}
             =\alpha\lambda\int_E w(x)\psi(x)
                                   u_f^\lambda(x)(Gg)(x)\,dx .
       \quad}                                                       \tag{1}
$$
左侧也对指数变量平均。若 $w$ 在 $f$ 的支撑上严格正，则
$$
 \boxed{\quad
   \lim_{\lambda\to\infty}\limsup_R
       \Pi_{fg}\big(\text{无标记，或 }|X_*-A|_2>\delta\big)=0
                                       \qquad(\delta>0).
       \quad}                                                       \tag{2}
$$
先取自由盒穷竭的上极限。不要求 $w$ 覆盖终点窗。可以对终点反读。两式只涉及确定标记强度后送 $R\to\infty$，没有给出随 $R$ 增长的强度速率。

## 第一段与最后一段可以分别读出

取[时空聚点](order.md#时空占据测度)，令
$$
       a_w(t)=\int_{s<t} w(y)d\eta(s,y),\qquad
       b_w(t)=\int_{s>t} w(y)d\eta(s,y).
$$
以 $P_1=(I+B_1)/2,\ P_2=(I-B_1)/2$ 及 $B_2$ 为[标记](scalar.md#在读数中保留相邻)。按[矩阵次序 (2)](order.md#两种标记矩阵)读 $(1,2)$ 项，放 $k$ 枚 $wP_1$、$l$ 枚 $wP_2$ 和唯一一枚 $\phi B_2$。实际轨迹上只有全部 $P_1$ 在 $B_2$ 之前，全部 $P_2$ 在其后，才有贡献，且矩阵系数为一。故读数等于
$$
                 \mathbb M\int\phi(x)a_w(t)^k b_w(t)^l\,d\eta(t,x).
$$
在排列一侧也恰有相同的次序要求，共 $k!\,l!$ 项。由[闭合的链](identity.md)得
$$
 \begin{aligned}
  \frac1{k!\,l!}\mathbb M\int\phi(x)a_w(t)^k b_w(t)^l\,d\eta(t,x)
       =\alpha^{k+l+1}\int_E\!
       \phi(x)\big[(G_E w)^k Gf\big]\!(x)
              \big[(G_E w)^l Gg\big]\!(x)\,dx .                     \tag{3}
 \end{aligned}
$$
先取 $\phi=w\psi$，左右分别乘 $(-\lambda)^k(-\mu)^l$ 并求和，得
$$
 \mathbb M\int w(x)\psi(x)e^{-\lambda a_w(t)-\mu b_w(t)}d\eta(t,x)
       =\alpha\int_E w\psi\,u_f^\lambda u_g^\mu .
                                                                    \tag{4}
$$
先在原点小邻域按有界区的 $G$ 行和及总时间指数矩操作，再用正算子 $K_w$ 的 resolvent 与左侧正时间在右半平面的全纯性，逐个变量延拓。可取任一参数为零。

固定 $\lambda$ 后，上式左端也正是原格点相同时间积分的极限。弱收敛时 $w$ 加权时间边缘弱收敛到一个无原子测度，因 $w$ 有界且原时间边缘是 Lebesgue 测度的一段。故前后累积在有界区间一致收敛，尾部由总时间高阶矩去掉。这对每个聚点都适用。最后取 $\mu=0$，乘 $\lambda$，用指数密度即得 (1)。

## 标记靠近真实起点

设 $f$ 支在 $w>0$ 内，则 $h=f/V\in L^2(E)$，在 $w=0$ 处补零。由 $G_E$ 严格正，$\ker K_w$ 只有支在 $w=0$ 上的函数。故
$$
     \alpha\lambda V u_f^\lambda
           =\alpha\lambda K_w(I+\alpha\lambda K_w)^{-1}h
                                    \longrightarrow h
                            \qquad\text{于 }L^2(E).
$$
于是 (1) 右端趋于 $\int f\psi\,Gg$。取 $\psi=1$ 已知无标记的质量趋零。再将 $f,g$ 各自乘任意非负光滑测试，即可同时读出 $(A,B,X_*)$ 的极限，支在 $X_*=A$ 上，$A,B$ 的联合密度仍为 $f(a)G(a-b)g(b)$。连续乘积测试在相关紧集上一致稠密，故 (2) 成立。

特别取 $w$ 为起点支撑的一个固定小邻域内的窗，$w$ 在其上有正下界。上述结果说明该窗中全程定标时间的极限律没有零点原子。它没有直接给出首次离开起点邻域之前的同一结论，因为标记可能在重返时才出现。
