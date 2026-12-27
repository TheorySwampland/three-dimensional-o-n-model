# 正定槽图上的形式轴反例

研究推导，待复核。[单对检验的多项式 (1)](delete.md)在行列式幂为一、无被动列时，**即使 $C$ 正定、可分解成非负列的平方和，且 $C^{-1}$ 非对角非正、行和严格为正，也可能不稳定**。本页允许给每个槽各自的实表 $k$，并给 $x,y$ 各自的平移。该强断言因而不能用于补[仅有两根空轴](../approach/pair.md)的证明。

## 极限

取固定有限点集 $I$，非负对称权 $J$ 零对角。取 $0<c<1/e$ 固定，在每个 $i\in I$ 放 $n$ 个槽，取同一正多边形
$$
    a_l=\sqrt{cn}\,(\cos(2\pi l/n),\sin(2\pi l/n)),\qquad 1\le l\le n .
$$
记复制矩阵 $U_{il,j}=\mathbf1_{i=j}$。在槽图上取
$$
 \begin{aligned}
    C(\lambda)&=U (1-\lambda^2 J)^{-1}U^{\mathsf T},\\
    x_{il}&=\lambda t_i+a_{l,1},\qquad
    y_{il}=\lambda t_i-a_{l,1},\qquad k_{il}=a_{l,2}.
 \end{aligned}                                                     \tag{1}
$$
用 $P_n(\lambda,t)$ 记代入以上参数的[形式轴多项式](delete.md)。则存在仅依赖 $n,c$ 的正数 $\epsilon_n\le C e^{-cn/2}$ 使得关于所有复 $t_i$ 紧一致有
$$
 \boxed{\qquad
      \frac{P_n(\epsilon_n,t)}{(n!+(cn)^n)^{|I|}}
                    \longrightarrow F_J(t) .
       \qquad}                                                     \tag{2}
$$
这里 $F_J$ 是[只留简单开路](empty.md)的多项式。取该页四点例子，固定 $t_1=1,t_2=-1,t_3=1$，由非实简单根附近的一致收敛，充分大 $n$ 时有非实根。因此原多项式不可能稳定，因稳定时把其余槽变量特化为实数，余下的 $x_{0l},y_{0l}$ 沿同一正方向运动，只能恒零或有实根。

对这样的固定 $n$，再把 $C$ 换为 $C+\delta\,1$，这里 $1$ 为单位阵。充分小的 $\delta>0$ 由连续性仍给出非实根。取 $G=(1-\epsilon_n^2 J)^{-1}$。$G^{1/2}$ 的幂级数逐项非负，故新的 $C$ 有所称的非负列分解。逆阵为
$$
          \delta^{-1}
              \big[1-U(n\,1+\delta G^{-1})^{-1}U^{\mathsf T}\big] .
$$
中间逆阵逐项非负，且作用于全一列严格小于该列的 $1/n$ 倍，因为 $G^{-1}$ 行和严格为正。所以正定、逆阵非对角的符号及行和同时如所要求。

## 一个点的计算

在二维空间取密度 $\pi^{-1}\exp(-|g|^2)$ 的 $g$。另取 $d$ 维同样逐坐标方差为 $1/2$ 的独立中心高斯 $h$。这里先取整数 $d\ge1$。计算
$$
   f_{n,d}(z,w)=E\prod_l\big[(g+a_l+z)^2+(h+w)^2\big],
           \qquad z\in\mathbb R^2,\quad w\in\mathbb R^d .
$$
平方均为双线性。各系数取 $w^2$ 为变量，对 $d$ 是多项式，这用
$$
       E\big[((h+w)^2)^r\big]=
         \sum_{p=0}^r \binom rp (d/2+p)_{r-p}(w^2)^p
$$
即可，此式也可对 $(1-u)^{-d/2}\exp(w^2u/(1-u))$ 取系数。将各系数中的 $d$ 置零，记所得式为 $\sum_p A_{np}(z)(w^2)^p$。由[多边形的消去](circle.md)，
$$
     A_{n0}(z)=E\, |(g+z)^n-(-\sqrt{cn})^n|^2,\qquad
          B_n=A_{n0}(0)=n!+(cn)^n .
$$
这里把二维向量当成复数，暂取实二维 $z$。特别 $B_n\asymp n!$。在 $p=1$ 的系数里，若从 $r$ 个因子中取额外方向，则付 $r!$。其余因子的复多项式平方范数至少为常数项平方。因此
$$
       A_{n1}(0)\ge\sum_{r=1}^n \binom nr r!(cn)^{n-r}
               =n!\sum_{s<n}\frac{(cn)^s}{s!}
               \gtrsim n!e^{cn}.
$$
末步例如用均值 $cn$ 的 Poisson 变量的 Markov 界。取
$\epsilon_n^2=B_n/A_{n1}(0)$。

固定 $p\ge0$ 和固定阶二维多重指标 $\alpha$，有只依赖这些指标与 $c$ 的常数 $K$ 使
$$
  |\partial_z^\alpha A_{np}(0)|
       \le K n^K n!
                 \begin{cases}
                    1,&p=0,\\
                    e^{cn},&p\ge1 .
                 \end{cases}                                      \tag{3}
$$
对 $p=0$ 把平移导数移到高斯密度，乘子是固定阶多项式，用上述两项式即得。对 $p\ge1$，令 $V$ 独立服从密度 $e^{-v}v^{p-1}/(p-1)!$，则
$$
      A_{np}(z)=
       E\,[b^p]\prod_l (|g+a_l+z|^2+V+b).
$$
这就是 $\binom rp(p)_{r-p}$ 的读法。仍把 $z$ 的导数移到高斯上，在零处将 $b^p$ 的系数上估为取 $b=1$，由算术几何平均及 $\sum_l a_l=0$，乘积至多
$(|g|^2+V+cn+1)^n$。$|g|^2+V$ 的密度为 $e^{-v}v^p/p!$，放入固定阶多项式后平移积分即得 (3)。

于是把 $d$ 的系数置零后，关于 $z,w^2$ 的每个固定系数都有
$$
               B_n^{-1} f_{n,0}(\epsilon_n z,\epsilon_n w)
                         \longrightarrow 1+w^2 .                   \tag{4}
$$
右边仍保留形式变量 $w^2$。

## 连起点列

令 $D(\lambda)=(1-\lambda^2 J)^{-1}-1$。在 $f_{n,d}$ 的积上用下式，先按正整数 $d$ 缩并，再把系数中的 $d$ 置零，
$$
 \begin{aligned}
    P_n(\lambda,t)=
      \left.
        \left[
           \exp\Big(\frac14\sum_{i,j}D_{ij}(\lambda)
           (\partial_{z_i}\cdot\partial_{z_j}
                   +\partial_{w_i}\cdot\partial_{w_j})\Big)
                    \prod_i f_{n,d}(z_i,w_i)
        \right]_{z_i=0,\ w_i=\mathrm i\lambda t_i e_1}
      \right|_{d=0}.                                                \tag{5}
 \end{aligned}
$$
的确，加微分指数相当于将每一坐标在各点间的协方差从 $1/2$ 倍单位阵改为 $(1+D)/2$，由高斯矩母函数可知，无需 $D$ 正定。于是取全套槽变量的平方自由满次系数时，高斯积分的行列式幂为 $-1-d/2$，均值的二次型为两列 $a$ 的正项及 $\lambda t$ 的负项，恰为 (1) 的 $k^{\mathsf T}R k-x^{\mathsf T}R y$。对固定 $n$ 的这些系数关于 $d$ 都是多项式，置零就给 (5)。由[逐个缩并](empty.md#形式维数零的计算)，也可以先把每个 $f_{n,d}$ 的系数取在 $d=0$，然后在微分缩并中舍去闭圈。

写 $\lambda=\epsilon_n u$，把 (5) 中的 $z,w$ 也都换为 $\epsilon_n$ 乘新变量。导数指数内的 $D(\epsilon_n u)$ 变成 $\epsilon_n^{-2} D(\epsilon_n u)$，按 $u$ 逐项趋于 $u^2 J$，最低次是二。代入的 $w_i$ 则为 $\mathrm i u t_i e_1$。因此对任何固定的 $u$ 次数，只用有界个微分且只用 (4) 的有限项。除以 $B_n^{|I|}$ 后，按 $u$ 逐系数极限是
$$
     \left.
      \left[\exp\Big(\frac12\sum_{i<j}u^2 J_{ij}
                 \partial_{w_i}\cdot\partial_{w_j}\Big)
                      \prod_i(1+w_i^2)\right]_{w_i=\mathrm i u t_i e_1}
     \right|_{d=0}.
$$
这是一项固定次数的多项式，$u=1$ 时即[四点式 (2)](empty.md#形式维数零的计算)。

## 一次截断足够

固定 $t$ 的复紧集，取与 $n$ 无关的充分小 $\lambda_0>0$。在 $|\lambda|\le\lambda_0$ 有某个常数 $M$ 使
$$
                  |P_n(\lambda,t)|\le M^n B_n^{|I|}.                \tag{6}
$$
确实此时 $C$ 的各元绝对值有界于固定 $K$，每条开路首尾的源双线性因子模至多 $K n$。由行列式对数和指数的开路展开逐项取模，用每个协方差元都为 $K$、只有一列实空间均值 $\sqrt{Kn}$ 的同型系数上估。这个系数就是
$$
             E|\sqrt K g+\sqrt{Kn}|^{2n|I|},
$$
其中 $g$ 为标准圆复高斯。用 $E|g|^{2l}=l!$ 和阶乘估计得 (6)。

由 Cauchy 界，归一后的 $u$ 次数至少为 $m$ 的尾项，在 $u=1$ 总模至多
$2 M^n(\epsilon_n/\lambda_0)^m$，对充分大 $n$ 成立。先固定 $m$ 大于极限多项式的次数且满足 $cm/2>\log M$，此尾项趋零。有限项关于 $t$ 逐系数收敛，证 (2)。

这里的障碍用到了每组很多槽上互异的空间均值。原有的[三角形](../approach/triangle.md)只要求三个特定的光锥方向及非负位置窗，真实定长逼近时同点不同槽还共享均值。上面的反号既未给出这些受限方向上的反号，也没有对真实球面三路上界作否定。
