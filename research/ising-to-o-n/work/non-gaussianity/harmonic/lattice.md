# 偶周期端点的全格删步

**研究推导，待复核。** 取三维最近邻、单位球面、固定整数 $N\ge3$，零场，$\beta=\beta_*$ 为[偶周期磁化率端点](../../continuity/endpoint.md)。使用趋于无穷的偶周期立方体，记
$$
 \alpha=N/2,\quad b=3\beta,\quad J=\beta\,\mathrm{Adj},\quad
 C_{ij}=\langle s_i\cdot s_j\rangle,\quad V=C/\alpha,\quad
 \lambda=b C_{0e_1},\quad d=\alpha+\lambda-b .
$$
有 $b\ge\alpha$。取
$$
 \rho=\begin{cases}
     1/2,& N=3,4,\\[2pt]
     (24\beta/N)^2/(1+(24\beta/N)^2),& N\ge5 .
       \end{cases}
$$
于是 $1/2\le\rho<1$。也可用与 $N$ 无关的一个常数上控 $\rho$，因为周期红外界给 $\beta_*/N\le C$。

## 结论

有
$$
 \boxed{\quad
   \limsup d\le\rho,\qquad
   V^{-1}+J/2-(\alpha-1+\lambda)I
                  \succeq (1-\rho-o(1))I .
       \quad}                                                       \tag{1}
$$
第一行的严格余量亦由[径向响应 (4)](../fock/mass.md#周期图上的严格余量)和[整颗星 (1)](../schur/dose.md#结论)给出。这里对单自旋特征函数另取随 $N$ 线性增长的正区间，使 $1-\rho$ 有绝对正下界。此式给[重复槽的极限 (7)](../nullcone/diagonal.md#至多扣去一半对角)中保留全部共同对角时的严格余量。因而在足够大的每张周期图上，再取充分多的重复槽，[共同报告 (1)](../onset/score.md#单个矩阵)成立。确实在槽均值空间直接用所引极限，在同点槽差空间 $G=0$ 而 $H=(1-1/\alpha)D$，由同一点的实色平方平均即得。这里没有要求槽数阈值对体积一致。

还有一个直接的[同时删步 (1)](../onset/mode.md#有限图)。令
$$
              a\ge b\,\rho/(1-\rho),\qquad A=J/2+aI .
$$
在开路上删去全部边步和这些自步，闭圈仍用全图。剩下的核 $K$ 只有对角元。在一切充分大的偶周期图上，
$$
    \boxed{\quad
             K\succeq (V^{-1}+A)^{-1}.
           \quad}                                                   \tag{2}
$$
对于每个固定的有限 $a$，两边之差有与体积无关的严格正下界。特别是 $N=3,4$ 时能取 $a=b$，这是使 $A\succeq0$ 所需的最小自步。与所引两页的全图强剂量不同，(2) 不保留原有非自步。以上均不用 W。这里只处理整个图一起删至空底图，还未控制保留两侧半格、只在中间薄带删步的开路。

## 单点场的根

写 $L$ 为正格点 Laplace 算子。由[周期高斯支配](../../continuity/endpoint.md#周期盒的穿越)按 Fourier 模式有
$$
                 V^{-1}\succeq \beta L/2=b I-J/2 ;
$$
零模式的右边为零。故只须上控 $d$。

在删去原点的图上记 $h=\beta\sum_{z\sim0}s_z^1$，期望 $\mathbb E_0$ 用删点后的零场。设
$$
       P(q)=\mathbb E_0 e^{\sqrt q\,h}
                =\prod_j(1+\ell_j q),\qquad
       \theta_j=\ell_j/(1+\ell_j).
$$
根参数非负，和有限，见[球面交错 (3)](../traceaxis/tilt.md#与普通源相同的交错)。此处用 $q$ 作场强平方，且 $P(q)\le e^{6\beta\sqrt q}$ 排除指数因子。将原点自旋固定成第一轴，正是给删点图加场 $h$。因此
$$
      \frac{P'(1)}{P(1)}=\lambda=\sum_j\theta_j,\qquad
      \operatorname{Var}_{h}(h)
                   =2\lambda-4\sum_j\theta_j^2>0 .                  \tag{3}
$$
最后的方差有正的体积一致下界，只须固定除某一个邻点以外的全部自旋，该点条件密度相对球面概率一致离开零。

当 $N\ge5$ 时有 $\theta_j\le\rho$。确实，单自旋的特征函数 $f(x)=\mathbb E\exp(\mathrm i x s^1)$ 由球面分部有
$$
       f''+(N-1)f'/x+f=0,\qquad f(0)=1,\quad f'(0)=0 .
$$
对 $u=x^{(N-1)/2}f$ 得 $u''=[(N-1)(N-3)/(4x^2)-1]u$。正括号区间里 $u$ 从原点右侧开始正且递增，故 $f$ 在 $[0,N/4]$ 上严格正。按删点图的整体转动，
$$
        P(-v^2)=\mathbb E_0 f(v\beta|\textstyle\sum_{z\sim0}s_z|)
                              >0\qquad(0\le v\le N/(24\beta)).
$$
故 $\ell_j\le(24\beta/N)^2$。

记 $p_y(t)=\mathbb E_{t h}s_y^1$，$y\ne0$，则 $p_y(1)=g(y)=C_{0y}$。同一[弱腿交错](../arrival/linear.md#一根弱腿的两场亲和度)给
$$
               p_y(t)= t\int\frac{d\pi_y(x)}{1+x t^2},
               \qquad \operatorname{supp}\pi_y\subset\{0,\ell_j\},
$$
其中 $\pi_y$ 为有限正测度。于是 $g(y)-p_y'(1)\le2\rho g(y)$。对于 $N=3,4$ 直接用[固定原点的同向场比较](../../phase-diagram/window.md#固定原点)得 $p_y'(1)\ge0$，同样成立。由该页 (4)，
$$
    (\beta L+2d)g(y)=
    \begin{cases}
        N,&y=0,\\
        g(y)-p_y'(1),&y\ne0 .
    \end{cases}
$$
求和得 $d\le\rho+(\alpha-\rho)/\chi$，其中 $\chi=\sum_y g(y)$。由[固定端点温度](../../os/vector/fixed.md#固定端点温度)有 $\chi\to\infty$，得 (1)。

## 一段不含步的实际时间

由[普通链 (4)](../traceaxis/active.md#普通链的绝对时间)和自步在实际时间 $t$ 贡献的配分比 $e^{-a t}$，
$$
              K_{ii}=k(a)=\int_0^1 e^{-a t}(1-t)^{\alpha-1}
                            \prod_j(1-\theta_j t)\,dt .
$$
因为余半径是 $\sqrt{1-t}$，在原点先旋转再积分给 $P(1-t)/P(1)$。令 $a_*=b\rho/(1-\rho)$。下面证明
$$
                \liminf k(a_*)>1/(a_*+b).                          \tag{4}
$$
在任意一条子列上再取收敛子列，使 $\lambda$ 和所有 $p_n=\sum_j\theta_j^n$ 收敛，仍以原符号指其极限。由 (1)、(3)，
$$
     \lambda\le b-\alpha+\rho,\qquad p_2<\lambda/2,\qquad
                         p_n\le\min\{p_2,p_2^{n/2}\}\quad(n\ge2).
$$
于是
$$
                p_n\le b-\alpha+\rho^n\qquad(n\ge1),                \tag{5}
$$
且 $n=2$ 时严格。确实若 $\lambda\le\rho$，用
$(\lambda/2)^{n/2}\le\rho^n$ 即可。若 $\rho\le\lambda\le2$，凹函数 $x-(x/2)^{n/2}$ 在 $[\rho,2]$ 的两端都不小于 $\rho-\rho^n$，从而 $\lambda-p_n\ge\rho-\rho^n$。若 $\lambda\ge2$，则 $\lambda-p_n\ge1$。

对 $0<t<1$，沿此子列可在 $\sum_n t^n p_n/n$ 中逐项取限，因为各 $p_n\le b$。由 (5)，$k(a_*)$ 的被积函数极限严格大于
$$
        e^{-a_* t}(1-t)^{b-1}(1-\rho t)
              =-\frac1{a_*+b}\frac{d}{dt}
                      \big[e^{-a_*t}(1-t)^b\big] .
$$
故得 (4)，其中可以从实现下极限的子列起步。

最后，有限图上 $w(t)=(1-t)^{\alpha-1}\prod_j(1-\theta_j t)$ 在 $[0,1)$ 对数凹，在 $1$ 及其右侧填零。因此 $w(t)-e^{-b t}$ 在正半轴上至多从正到负变号一次。由 (4)，在充分大体积上它乘 $e^{-a_* t}$ 的积分严格为正。再乘 $e^{-(a-a_*)t}$，积分仍为正，且至少为原值乘 $e^{-(a-a_*)}$。这就给 $k(a)>1/(a+b)$。由红外界知 $V^{-1}+A\succeq(a+b)I$，证毕。
