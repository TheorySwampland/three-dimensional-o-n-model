# 一枚正欧氏时间点与一个截锥的实投影

**研究推导，待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$ 取磁场子列极限。假定磁场实分量的二点为 $C\delta_{ij}|x-y|^{-2\Delta}$ 且无接触项，$C>0$，$1/2<\Delta<1$。不要求高阶尺度律。只测一枚正时间点的两次实投影平方和，右侧只用 $\Delta$。以下没有证明格点上的投影上界。

## 判据

取实时间坐标 $u=t+x_1,\ v=t-x_1,\ y=x_2$，固定单一截锥
$$
               F=\{0<u<1,\ v<-y^2/(1-u)\}.
$$
记 $E(F)$ 为其中全体形式自伴局域磁词真空向量的实闭包，$p_F$ 为实正交投影。取
$$
     \xi=\frac{e^{-H}\phi^1(0)\Omega}{\|e^{-H}\phi^1(0)\Omega\|}.
$$
$H$ 为物理时间平移生成元。由[锥内一次谱](parabola.md#结论)，该向量良定义，分母平方为 $C\,2^{-2\Delta}$。若
$$
 \boxed{\quad
      \frac{\|p_F\xi\|^2+\|p_F(i\xi)\|^2}{2}
        \ \le\ c_\Delta,\qquad
      c_\Delta=\frac12+\frac1{2\pi}\int_0^\infty
          \Im\!\left[\left(\frac{2}{1+\cosh t+i\sinh t}\right)^\Delta\right]
                             \frac{dt}{\sinh(t/2)} ,
     \quad}                                                          \tag{1}
$$
则全部磁矩共形。这里虚部取在幂之后，复幂从 $t=0$ 的值一连续延拓。投影平方也可按 $\sup_{P}(2\Re\langle P\Omega,\xi\rangle-\|P\Omega\|^2)$ 读取，另一项用 $i\xi$，每次仅需一枚自伴多项式词。**无需沿多个格距列或多种尺度分别检验 (1)**，结论指给定的子列极限。

## 一次的基准值

令 $R_F=(1+\delta_F)^{-1}$，$R_F^1$ 为一次空间对应量。由[图投影在等权时的公式](../equality/mean.md#从角均值取出一个固定区间)，(1) 左边等于 $\langle\xi,R_F\xi\rangle$。它至少为一次的值 $\langle\xi,R_F^1\xi\rangle$。

计算后者。按[半侧模平移](order.md#半侧模平移)及[一次微分 (3)](parabola.md#一次生成元)，
$$
       V_t^{1,F}=e^{-iQ_1}V_t e^{iQ_1},\qquad
       Q_1=-p\big(\partial_k^2+\partial_m^2+
                            (\alpha-1)m^{-1}\partial_m\big),
       \qquad \alpha=2\Delta-1.
$$
$V_t$ 在 $p$ 上代入 $e^{-t}p$。用 $q=(k^2+m^2)/(4p)$，归一向量为 $\xi(p,k,m)=c\,e^{-p-q}$。有
$$
           e^{i\theta Q_1}\xi
              =c(1-i\theta)^{-\Delta}
                            \exp\big(-p-q/(1-i\theta)\big).
$$
右边曲线在生成元域中，直接求导满足所需微分方程。域可用[普通动量上的测试范数](parabola.md#一次生成元)，$p,q>0$ 上右边及全部固定阶导数快速下降，均可先在全动量中取光滑延拓再截断。由两个模生成元的共同域上差即正生成元，公式适用。

于是按 $p^{-1}dp\,dk\,m^{\alpha-1}dm$ 先积 $k,m$ 再积 $p$，得
$$
       \langle\xi,V_t^{1,F}\xi\rangle
          =\left[\frac{2}{(1+e^{-t})
                  ((1-i)/2+(1+i)e^t/2)}\right]^\Delta
          =\left[\frac{2}{1+\cosh t+i\sinh t}\right]^\Delta .          \tag{2}
$$
等权图预解式是 $(1+\tanh(\pi K))/2$，其中 $e^{itK}=V_t^{1,F}$。用
$\int_0^\infty\sin(kt)\,dt/\sinh(t/2)=\pi\tanh(\pi k)$，即得 (1) 右边。该积分公式可从 $\sinh(t/2)^{-1}$ 的几何级数及 $\cosh(\pi k)$ 的乘积取对数导数得到。交换谱积分只需 $\xi$ 的绝对一阶矩，近零用 $|\sin(kt)|\le |k|t$。从而 $0<c_\Delta<1/2$，严格正也来自一次图预解式无核。

## 一个点为什么足够

由 (1)–(2) 及图单调性，$\xi$ 在[截锥谱序 (1)](hardy.md#一个固定图参数上的截锥谱序)中取等。在该式的部分 Fourier 变换中，先积 $k$ 得
$$
   \widetilde\xi(r+y^2,y,m)=c'\psi_{1-ir+(1-i)y^2}(m),
   \qquad \psi_z(m)=\int_0^\infty e^{-zp-m^2/(4p)}\,dp ,
                \qquad \Re z>0 .                                     \tag{3}
$$
常数 $c'$ 非零。因为 $\|e^{-m^2/(4p)}\|_{\mathcal K}=C_\alpha p^{\alpha/4}$，(3) 在右半平面为 $\mathcal K$ 值全纯函数。积分也可在 $p$ 的紧截断上先做，按该范数界和 Plancherel 取极限。

由 $D(r)\ge0$，几乎每个固定 $r>0$ 有
$$
                D(r)\psi_{1-ir+(1-i)y^2}=0
                             \qquad\text{对几乎所有实 }y.
$$
全纯唯一性给 $D(r)\psi_z=0$ 对全部 $\Re z>0$ 成立。对任一 $a\in\mathcal K$，与 $a$ 配对，再用 $p$ 的 Laplace 唯一性和连续性，得
$$
                   \langle a,D(r)e^{-m^2/(4p)}\rangle=0
                                  \qquad(p>0).
$$
这些高斯在 $\mathcal K$ 复张成稠密，再用 $m^2$ 的 Laplace 唯一性即可。因此 $D(r)=0$ 几乎处处。这一步用到二维空间中有一根横向坐标 $y$，在同一截锥和同一图参数上让 $y$ 变化便得到完整的质量测试。

## 回到磁场

于是[谱序公式](hardy.md)对**全部**一次复向量给出图等式。由[两图正差 (3)](../equality/mean.md#两层正差)，两个等权图投影在 $(\eta,0)$ 上相同，故
$$
                   R_F\iota=\iota R_F^1 .
$$
由有界函数演算，图参数 $s>0$ 的第一槽预解式也相同。由推进把这个结论送到每个 $F_d$，再将尖端沿 $u$ 平移 $-d$，所得截锥递增穷尽过去锥。图投影强收敛，所以[过去锥质量乘子](multiplier.md)在一次空间上为零。由其全质量下界即得共形。也可直接在等权图上取极限，得全词与一次的实投影在一次复空间上相同，再用[类时相位](../modular/phase.md#一枚外腿)。

另有一种时间读数。只要在 $\xi$ 上有 $\langle\xi,e^{-\lambda Q}\xi\rangle\le(1+\lambda/2)^{-\Delta}$ 对**一个** $\lambda>0$ 成立，也得共形。事实上由 (2) 前的高斯公式或其热延拓，一次的值恰为右边。由[谱序 (2)](hardy.md)，全词 $Q$ 的下半轴谱投影包含一次 $Q_1$ 的对应子空间，因为 $p,Y$ 共同约化，$Q=p(Y^2+Z)$。所以全词的值只会更大，取等使该向量的全部 $Q$ 谱分布相同，特别一阶矩相同。由[质量导数 (1)](parabola.md#结论)，$B$ 湮灭 $m e^{-m^2/(4p)}$ 对几乎每个 $p>0$ 成立，这些向量同样由 Laplace 唯一性张满。故每个截锥的图差积分在稠密一次族上为零，按预解式参数连续性及向量连续性回到上述图等式。
