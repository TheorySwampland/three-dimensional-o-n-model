# 已有任意旁路时改变另一支的内桥

**有限图结论，研究推导待复核。** 取[两端网络](../deficit/terminal.md)中的外图和四枚标号。中间网络由并联的 $B,W$ 组成，两支只共享两个端点 $u,v$。各支内可有任意零场铁磁 XY 图。指定 $B$ 的一条边 $e$，要求删去 $e$ 后 $B$ 中的 $u,v$ 不通。在整个图中 $e$ 可以不再是桥，两个端点也都可以是 $B$ 的内点。

增大 $e$ 的耦合时，三种磁四点亏损 $L_i$、负四阶累积量以及[三种异色负协方差](../../switch/identity.md#四个外腿)均不减。特别地，任意两条长链并联时可单独改变链中一边，允许任意不等边强。这里仍要求四枚标号均在两张外图上，端点也算在相应外图内。

## 单边削弱的附加热时间

在圆周上用归一化 Haar 卷积，令 $K_b(\cos\theta)=e^{b\cos\theta}/I_0(b)$。对 $0<a<b$，存在 $[0,\infty)$ 上的概率律 $\lambda_{a,b}$，使
$$
                    K_a=\int P_t K_b\,d\lambda_{a,b}(t),              \tag{1}
$$
其中 $P_t=e^{t\partial_\theta^2}$。这是[竖向动能 (2)](../../center-time/kinetic.md#竖向动能)在**有限**区间积分的推论。具体地，对 $s\ge0$ 写
$$
          \psi_a(s)=\log I_0(a)-\log I_{\sqrt s}(a).
$$
在所引证明中取 $\nu=0$。由 Dirichlet 算子的谱分解式，$m_y(s)-m_y(0)$ 是 $s/(s+d)$、$d>0$ 的有限非负线性组合的逐点极限，其中 $m_y(s)=\partial_y\log I_{\sqrt s}(e^y)$。沿 $y\in[\log a,\log b]$ 取 Riemann 和，得到同类极限
$$
             \psi_a(s)-\psi_b(s)=
                 \int_{\log a}^{\log b}[m_y(s)-m_y(0)]\,dy .
$$
每个有限和取负后作指数是概率 Laplace 变换，因 $\exp(-w s/(s+d))$ 对应于均值 $w$ 的 Poisson 个独立率 $d$ 指数变量之和。取紧化半轴上的弱极限，$s\downarrow0$ 时变换趋于一，排除无穷远质量。因此
$$
    \frac{I_n(a)/I_0(a)}{I_n(b)/I_0(b)}
            =\int e^{-t n^2}\,d\lambda_{a,b}(t)
                       \qquad(n=0,1,\ldots).
$$
这给出 (1)，使用了两边连续且偶。

## 相对角方差

删去 $e$ 后，$B$ 两侧各由一个固定角权与 $e$ 串联。故 $B$ 的两端角权 $F_b$ 可选为两侧角权与 $K_b$ 的卷积，桥端重合于外端时直接省去相应因子。平滑与卷积交换，得到 $F_a=\int P_t F_b\,d\lambda_{a,b}(t)$。以 $W$ 也表示旁路的角权，$x=\cos(\theta_u-\theta_v)$。由[单支热平滑](heat.md)及全方差公式，
$$
        \operatorname{Var}_{W F_a}(x)\ge
        \operatorname{Var}_{W F_b}(x).
$$
$\,a=0$ 由连续性得到。令 $g=E x,\ k=E(2x^2-1)$。于是 $2g^2-k=1-2\operatorname{Var}(x)$ 不减，$g,k$ 也由 Ginibre 不减。用[两端精确门槛 (2)](../deficit/terminal.md#两个精确门槛)与[异色分量公式](terminal.md#并行路径)即得结论。还可把整个中间网络作为一段，与其它不变网络串联。

若 $e$ 与旁路之间还有额外内接点，(1) 仍给出单边比较的热时间表示，但不再能把平滑直接移到整支的两端角权上。
