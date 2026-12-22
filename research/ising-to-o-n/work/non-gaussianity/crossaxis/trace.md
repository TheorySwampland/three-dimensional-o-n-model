# 正权时公共横向矩阵的迹

**研究推导，待复核。** 接[少数公共向量](rank.md)的有限图和记号，增加 $v_i\ge0$。本页把秩亏支付迹的**二阶矩**改成先估迹的**方差**。令
$$
       T=\operatorname{tr}M,\qquad
       a=(m-r-1)/2,\qquad
       H_r=\frac{2r(m-1)(m+2)}{(m-r+3)m(m-r)} .
$$
则
$$
        \boxed{\quad
        \operatorname{Var}T\le\frac1{a+2} E T^2,\qquad
        \operatorname{Var}(A+B)\le
              L+(1-2/m)D+
                 \left(\sqrt{(2/N)L}+\sqrt{H_r D}\right)^2 .
                 \quad}                                            \tag{1}
$$
第二式由第一式和[转动计算](rank.md#只余一个秩亏的横向矩阵)即得。例如 $r=1$ 时 $H_1=2/m$，由二阶矩阵最大特征值，方差比较的常数可取
$$
                1+\frac1N+\sqrt{\frac1{N^2}+\frac4{N(N-1)}} .
$$
若目标只含条件均值的 $M$ 项，即比较 $M_{YY}+M_{ZZ}$ 与 $M_{YY}-M_{ZZ}$，则 $r=1$ 时常数恰可取一。对原自旋读数，还没有同样控制 $F$ 与 $T$ 的交叉项。

## 单点系数的表示

沿用 $f,c$。$c(s)$ 是正权函数 $\lambda/(1+s\lambda)$、$\lambda\ge0$ 的混合极限。这里给出直接构造。在 $f_d=1/(d+s f_{d+2})$ 中截断，最后一项取 $1/(d+2j)$。令 $D_0=\operatorname{diag}(d,d+2,\dots,d+2j)$，$P$ 是这 $j+1$ 个点的路径邻接阵。逐项取 Schur 补，截断值是
$(D_0+\mathrm i\sqrt{s}P)^{-1}$ 的首对角元。对 $D_0^{-1/2}P D_0^{-1/2}$ 作谱分解，因奇偶号共轭将它变成负阵，首基向量的谱测度关于零对称。截断值即为
$$
             \frac1d\int \frac1{1+s\lambda}\,d\pi_j(\lambda),
$$
其中 $\pi_j$ 是谱值平方的概率分布。连分式在有界 $s\ge0$ 上收敛，因为每层对下一层的 Lipschitz 常数至多为 $s/(d+2l)^2$。取 $d=N$ 后由 $c=(1-N f)/s$ 即得所述表示，端点可用 $\lambda$ 一致有界或直接取连续极限。因此 $c$ 对数凸。

## 迹的两个曲率

用[公共向量的 Gram 变量](rank.md#公共向量的-gram-变量)。每个 $i\in I$ 的迹项是
$$
        b_i c(s_i),\qquad
        b_i=L_i W L_i^{\mathsf T}=s_i-z_i^2,\qquad z_i=h_i+L_i x .
$$
这是 $(x,S)$ 的非负凹函数。确实每个混合项可写成
$$
       \frac{\lambda(s_i-z_i^2)}{1+\lambda s_i}
              =1-\frac{1+\lambda z_i^2}{1+\lambda s_i},
$$
最后的分式是凸函数，因为分母为正仿射函数，分子是常数加仿射函数的平方。核心自旋的迹项 $W_{jj}$ 同样凹。于是 $T$ 凹。

另一方面 $T/\det W$ 对数凸。对任意不为零的定行 $\ell$，
$\det W/(\ell W\ell^{\mathsf T})$ 等于常数乘一个 Schur 补的行列式。把 $\ell$ 转到首轴，二次型意义下的 Schur 补是将首个坐标任意补齐后对 $W$ 之二次型取下确界。故它对 $W$ 单调且凹，而 $W=S-xx^{\mathsf T}$ 本身矩阵凹。由 $\log\det$ 凹且单调，$(\ell W\ell^{\mathsf T})/\det W$ 对数凸。再乘 $c(s_i)$ 仍对数凸，求非负和也保留该性质。若 $T$ 恒零则 (1) 首式已明，下文取其在开域上严格正的情形。

## 幂权的二阶矩

把 (4) 的概率密度写成 $T^a\,d\nu$，即
$$
       d\nu\ \propto\ \left(\frac{\det W}T\right)^a
                       e^{\mathcal L(x,S)}\prod_i z_N(s_i)\,dx\,dS .
$$
上节说明 $\nu$ 对数凹。故 $U(y)=\nu\{T>y\}$ 在 $y>0$ 对数凹，由 $T$ 凹及 Prékopa 定理可知。$U(y)$ 在这里有限，因为 $\int T^a d\nu=1$。对 $a>0$，把 $y^{a-1}U(y)$ 归一为概率密度，取与它同均值、形状为 $a$ 的 Gamma 密度比较。两者之比对数凹，所以前者方差不大于后者。具体地，两者若不同，密度差只能在一个区间内为正，区间两端必须都在正半轴内部，否则总量及一阶矩相同不可能同时成立。乘上以两端为零的首一二次式再积分即得比较。

记 $I_j=\int T^{a+j}d\nu=(a+j)\int y^{a+j-1}U(y)\,dy$。上项方差比较给
$$
           I_0 I_2\le\frac{a+2}{a+1}I_1^2 .
$$
这就是 (1) 首式。$a=0$ 时 $\nu$ 为有限测度，可在固定 $\nu$ 下将该比较中的幂从正侧送到零。这里 $T$ 有界，因为 $0\le b_i c(s_i)\le s_i c(s_i)\le1$。
