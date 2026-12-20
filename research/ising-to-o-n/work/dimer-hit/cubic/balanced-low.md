# 等强连接在三、四分量的证明

[等强连接的层次块定理](balanced-block.md#定理)在 $N=3,4$ 时也成立。仍允许任意多个层次块，测试列在各块内部任意取实值，两端还可以有任意额外铁磁网络。以下完全沿用该文[角度函数的记号](balanced-block.md#化为角度函数)，特别是 $d=N-1$，$d\nu$ 为角律，$m=1+g$，$d\rho=x\,d\nu/m$，$\mu=\mathbb E_\rho x$，$L=m(d+2)/(d+m)$。仍以该文 (2) 为目标。

## 两端区间

当 $0<g\le 1/16$ 或 $3/4\le g<1$，仍直接用[整数系数核验](balanced-block.md#整数系数核验)的两个多项式。在该文代码中，函数 `check` 只须将区间指标改为 `for i in [0,12,13,14,15]`，把 `assert min(B)>=0` 换成 `assert B[0]>=0`，因这里固定维数。对 $d_0=2,3$ 各执行一次

```python
for d0 in [2, 3]:
    check(m*T-P, 16, d0)
    check(F, 16, d0)
```

第一个多项式的常数项核验也保留。上述核验给出与高维相同的两个符号。

## 同均值的指数倾斜

以下 $1/16\le g\le3/4$。以 $\nu_*$ 表示将独立端点的角律用 $\exp(J_*x)$ 倾斜到同均值 $m$ 的概率。该参数唯一，因为均值对参数的导数等于严格正的方差，且从一增加到二。记
$$
   v_*=\operatorname{Var}_{\nu_*}x,\quad
   \mu_*=\mathbb E_{\nu_*}x^2/m,\qquad
             J_*=\frac{dg}{m(2-m)-v_*} .
$$
实际角权 $K$ 对数凹，因此 $\nu$ 在凸序下不超过 $\nu_*$。事实上两密度之比的上水平集是区间，取比值至少一的区间，在两端以一条割线减去凸函数的线性部分，再用同均值即得。因此 $v\le v_*,\ \mu\le\mu_*$，且[辅助数 $J$](balanced-block.md) 不超过 $J_*$。用 $0<v_*\le(1-g^2)/N$ 得
$$
              1/8\le J_*\le7 .
$$
后面的有理数计算覆盖这个稍大的区间。


## 斜率常数的改进

置
$$
                      d_0=d+\frac{2d}{d+8J_*}.
$$
[角权斜率 (5)](balanced-block.md#角权斜率)在 $0\le x\le2$ 上允许改成
$$
                        -h'(x)\le\frac{2h(x)^2}{d_0+4xh(x)} .         \tag{1}
$$
证明仍先取固定长度，记 $y=a\sqrt{2x}$，$u=y M'(y)/M(y)$，$w=2y M(y)=4xh_a(x)$。已知 $0<u<1$ 且
$$
          y u'=(1-u)(d+u)-wu,\qquad y w'=w(1+u).
$$
于是 $C=w u/(1-u)$ 满足 $C>d+2u$。事实上当 $y\downarrow0$ 时 $C\to d+3$。若有首次等号，此处
$yu'=-u(1-u)$，$y C'=Cu$，故 $y(C-2u)'>0$，矛盾。由此 $u>d/(d+w)$。对随机长度，在每个 $x$ 仍用与 $h(x)$ 等值的固定长度作比较，即
$h'(x)\ge h_{a_*}'(x)$ 且 $h_{a_*}(x)=h(x)$。此时 $w=4xh(x)\le 8J_*$，因为 $xh(x)$ 不减且 $h(2)\le J_*$。从
$w u/(1-u)\ge d_0$ 结合 $-2x h_{a_*}'/h_{a_*}=1-u$ 即得 (1)。

## 保留压缩的谱参数

记 $\Pi$ 为 $L^2(\rho)$ 中到常数正交补的投影。以下算子都在这个正交补上作用，$\delta=x-\mu$，置
$$
   A=\Pi x\Pi,\qquad
   T=A-\delta\delta^\mathsf T/\mu,\qquad
   S(t)=\sum_j p_j\,\frac{t}{t+r_j},
           \qquad p_j=\mathbb E_\rho\frac{x}{x+r_j}.
$$
$\delta\delta^\mathsf T$ 表示实 Hilbert 空间的秩一算子。由
$\langle u,Tu\rangle=\inf_b\mathbb E_\rho[x(u+b)^2]$，$T$ 的谱在 $[0,2]$ 上且零核平凡。$S(2)$ 是高维证明中的 $S_*$。

将[外积压缩 (1)](angular-matrix.md#一个外积压缩)用于[高维证明中的差商](balanced-block.md#差商比较)，得到
$$
        \int_0^2 W\frac{f'^2}{-h'}\ge
                    m^2\langle f, S(T)^{-1} f\rangle_\rho
                       \qquad (\mathbb E_\rho f=0).                  \tag{2}
$$
确实，此时压缩的乘法算子是
$\sum_j w_j(a)w_j(b)$，其中 $w_j(x)=x/(x+r_j)$，单项在差函数上的二次型为 $p_j$ 乘
$$
 \begin{aligned}
 \inf_c\mathbb E_\rho[w_j(u+c)^2]
    &=\inf_{g\perp1}\big[r_j^{-1}
                   \langle u-g,T(u-g)\rangle+\|g\|^2\big]\\
    &=\langle u,T(T+r_j)^{-1}u\rangle .
 \end{aligned}
$$
第一式只须先逐点对 $v$ 最小化
$x(u+c-v)^2/r_j+v^2$，然后把 $v$ 分成常数和均值零的函数。合并就是 $S(T)$。即使逆无界，(2) 右端仍按正二次型读作相应的上确界，或先在谱有正下界的子空间取测试再趋于全空间。


对于 $0<t\le2$，有
$$
     \frac{d m}{2S(t)}\ge a+\frac b t,\qquad
      a=\frac{dm(1+\sqrt{\mu_*/2})}{2\mu_*J_*},\qquad
      b=\frac{dm d_0}{4\mu_*J_*^2}.
                                                                         \tag{3}
$$
首先由 (1) 照搬 $S(2)$ 估计，只需把其中的斜率常数换成 $d_0$，
$$
       \frac1{S(2)}\ge
       \frac{1+\sqrt{\mu/2}}{\mu J}+\frac{d_0}{4\mu J^2}.
$$
其次
$$
       C_0=\sum_j\frac{p_j}{r_j}
           =h(0)-\mathbb E_\rho h
            \le h(0)-h(\mu)\le\frac{2\mu J^2}{d_0}.
$$
最后一步用 $xh^2+d_0 h/2$ 不减及 $h(\mu)\le J$。由 Cauchy 不等式，
$S(t)^2\le C_0 t^2 S'(t)$。从 $t$ 到二积分，
$$
        \frac1{S(t)}\ge\frac1{S(2)}
                         +\frac1{C_0}\left(\frac1t-\frac12\right).
$$
再用 $\mu\le\mu_*, J\le J_*$，得到 (3)。

## 两个预解式

令
$$
        Q=\frac{m+a+\sqrt{(m+a)^2+4b}}2,\qquad
                  \eta=b/Q .
$$
先设 $Q>2$，以下的区间证书也将验证这一点。由 (2)、(3) 和高维证明中的 $D(f,f)$ 表达式，为证[所需的角度不等式 (2)](balanced-block.md#化为角度函数)，只需
$$
        \left\langle\delta,
         (m+a+b/T-T)^{-1}\delta\right\rangle_\rho\le
                    \frac{\mu(L-\mu)}{L} .                            \tag{4}
$$
这是因为
$D(f,f)=\langle f,(T-m)f\rangle_\rho+
              L\langle\delta,f\rangle_\rho^2/[\mu(L-\mu)]$。
(4) 中的逆是有界谱函数，在谱值为零时取零。

对实数 $z\notin[0,2]$ 置
$$
       X(z)=\frac{\mathbb E_\nu[x^2/(z-x)]}
                         {\mathbb E_\nu[x/(z-x)]} .
$$
则
$$
        \langle\delta,(z-T)^{-1}\delta\rangle_\rho
                       =\mu-\frac{\mu^2}{X(z)} .
$$
事实上对应 $A$ 的左侧按常数方向的 Schur 补为
$z-\mu-1/\mathbb E_\rho[1/(z-x)]=X(z)-\mu$，再作秩一更新即得。由
$$
    \frac1{m+a+b/t-t}
        =\frac1{Q+\eta}
               \left(\frac Q{Q-t}+\frac{\eta}{-\eta-t}\right)
$$
可知 (4) 等价于
$$
         \frac Q{Q+\eta}\frac1{X(Q)}
           +\frac{\eta}{Q+\eta}\frac1{X(-\eta)}
                       \ge\frac1L .                                   \tag{5}
$$
而 $X(z)=z-m/\mathbb E_\nu[x/(z-x)]$。被平均函数的二阶导数是 $2z/(z-x)^3$，在两个区间都正。故按前面的凸序将 $\nu$ 换成 $\nu_*$ 后，两处的 $X$ 均不减。于是只须在 (5) 中用 $\nu_*$ 的两个积分验证。


## 有理区间证书

[核验脚本](angular-check.py)只用整数和有理数。此节说明其逐区间判据及误差界。待测的参数仅为 $J_*\in[1/8,7]$，输入 $d=2,3$。以下均在同均值指数倾斜上。

取子区间 $[l,u]$。$m,\mu_*$ 都是对 $J_*$ 递增的均值，分别由两个端点的有理区间给出上下界。代入 (3) 及 $Q,\eta$ 的公式，用普通区间运算得到上下界。其中 $a$ 随 $\mu_*$ 递减，对下界取 $\mu_*$ 上界，反向同理。平方根先乘 $10^{42}$ 向下或向上取整，用整数平方根即可。记 $Q$ 的下界为 $Q_0$，上界为 $Q_1$，$\eta$ 的上界为 $\eta_1$，并以 $b_0$ 为 (3) 中 $b$ 的下界。只接受 $Q_0>2$ 的区间。

两个 $X$ 都是重权均值，故随 $J_*$ 不减。$X(Q)$ 随 $Q$ 不增，$X(-\eta)$ 随 $\eta$ 不减，两条都直接比较重权密度之比。因此取参数 $u$ 和 $Q_0,\eta_1$ 分别给出两处的上界 $X_+,X_-$。令 $w_1=Q_1^2/(Q_1^2+b_0)$，则 (5) 左侧至少为
$$
          \min\left(\frac{w_1}{X_+}+\frac{1-w_1}{X_-},
                                                \frac1{X_-}\right).
$$
脚本要求这个数严格大于由 $m$ 下界得到的 $1/L$ 上界。

具体积分取 $y=x/2$，独立两端时 $y$ 服从参数同为 $d/2$ 的 Beta 律。记该律下的未归一化重权积分为 $I(f)=\mathbb E[f(y)e^{2J_* y}]$。则
$$
                 m=2I(y)/I(1),\qquad
                 \mu_*=2I(y^2)/I(y).
$$
指数只留零至八十次，正余项至多为下一项的两倍，因为 $2J_*\le14$。计算
$M_{k,j}=\mathbb E[y^k(1-y)^j]$ 用
$$
       M_{k+1,0}=\frac{d+2k}{2(d+k)}M_{k,0},\qquad
       M_{k,j+1}=\frac{d+2j}{2(d+k+j)}M_{k,j}.
$$
各矩与指数系数分别以 $10^{-42}$ 为单位向外取整，再以 $10^{-84}$ 为积分单位相乘、求和。


在 $J_*=u$ 处，用
$$
 \begin{aligned}
    X(Q_0)&=Q_0\left(1-\frac{I(y)}
                 {I(y/(1-z_+y))}\right),\qquad z_+=2/Q_0,\\
    X(-\eta_1)&=(2+\eta_1)\frac{I(y)}
                       {I(y/(1-z_-(1-y)))}-\eta_1,\qquad
                         z_-=2/(2+\eta_1).
 \end{aligned}
$$
第一行分母只需上界，几何级数留零至 $179$ 次，余项用
$z_+^{180} I(y)/(1-z_+)$。每个保留项的指数截断都加上前述统一余项。第二行分母只需下界，几何级数与指数都只保留非负项的一段。脚本对几何级数用逆序求值，每步同样按所需方向取整。

若某个区间不能按以上方式接受，就二等分再检查两侧。脚本要求深度小于 $22$，否则断言失败。在 $d=2,3$ 分别得到 $131,81$ 个覆盖子区间，两者最大深度都是 $9$。这就完成了中间区间的 (5)，从而证明所述低维结论。
