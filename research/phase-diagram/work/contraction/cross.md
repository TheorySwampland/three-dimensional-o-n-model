# 两种穿越响应的单参数谱

研究推导，待复核。取有限铁磁球面图，$N\ge2$，两张非负表 $a,b$，场为 $(t a+s b)X$。令 $Y$ 为垂直于 $X$ 的空轴，记
$$
      K=ts\langle Y_aY_b\rangle,\qquad
      H=ts\operatorname{Cov}(X_a,X_b).
$$
这里 $a,b$ 本身不含变量强度，$Y_a=\sum_i a_i Y_i$。以下用[三元矩阵束](pencil.md#三个变量)，但合并的变量改为不同端的两枚荷。

## 两条曲线

对固定 $\rho>0$ 取 $q>0$，
$$
   D_+(q)=\tfrac14(K+H)(\rho/\sqrt q,\sqrt q),\qquad
   D_-(q)=\tfrac14(K-H)(\rho\sqrt q,\sqrt q).
$$
即正号固定两场的积，负号固定两场的比。各自存在有限正测度 $\mu_\pm$ 支在 $0\le y\le x\le1$，使
$$
  \boxed{\quad
        D_\pm(q)=\int\frac{q^2}{[1+(q-1)x]^2[1+(q-1)y]^2}
                                      \,d\mu_\pm(x,y) .
         \quad}                                                     \tag{1}
$$
总质量为 $D_\pm(1)$。两份测度均不给 $x=1$ 质量，$\mu_+$ 还不给 $y=0$ 质量。等价地，正号测度只有两正谱点的贡献，允许两点重合。若两张表支撑不交，则
$$
      \int_{\{y=0\}} x^{-2}\,d\mu_-(x,y)
             \le \tfrac14\lim_{q\to\infty}K(\rho\sqrt q,\sqrt q).    \tag{2}
$$
在实际的两端柱，右边由[柱端角曲率](../../../ising-to-o-n/work/center-plane/tilt-cost.md#结论)控制。

## 逼近时的迹

令 $\mathcal Z(p_a,p_b;u_a,u_b)$ 为两端正负荷的配分，$p$ 乘 $(X+\mathrm iY)/2$，$u$ 乘 $(X-\mathrm iY)/2$。按[两荷逼近与三元表示](pencil.md#三个变量)，两种情形分别取齐次实稳定多项式
$$
 \begin{aligned}
    P_+(l,r,z)&=r^{m_a}z^{m_b}\mathcal Z(z,l;1/r,\rho/z),\\
    P_-(l,r,z)&=z^{m_a+m_b}\mathcal Z(l,r;\rho/z,1/z).
 \end{aligned}
$$
$m_a,m_b$ 支付两端的负荷次数。每种 $P$ 都可写成正常数乘 $\det(l A+r C+z B)$，其中三个矩阵实对称半正定，和正定。在正号取 $(l,r,z)=(s,1/t,t)$，负号取 $(l,r,z)=(t,s,1/s)$。沿逼近序列，$-\partial_{\log l}\partial_{\log r}\log P$ 分别趋于 $D_+,D_-$。这是因为正号在第二端正荷与第一端负荷各求一次导数，反演带来一个负号，负号在两端正荷各求一次导数。在实场点 $Y$ 反号使混合虚部为零。

矩阵束除以 $s$ 后两种情形的矩阵依次为
$$
           A+C/\rho+\rho B/q,\qquad
           \rho A+C+B/q.
$$
吸收常数，把它们统记为 $A+C+B/q$。以合同变换归一到 $A+C+B=I$，写 $R=A+C$。在 $R$ 的正谱空间置 $X_0=R^{-1/2} A R^{-1/2}$，有 $0\le X_0\le I$。在 $R$ 的核上 $A,C$ 均为零。取 $R$ 的对角基，它的正本征值为 $x_i\in(0,1]$。令
$$
          h_q(x)=\frac{q x}{1+(q-1)x},\qquad M=h_q(R).
$$
二阶导数带负号恰为
$$
 \begin{aligned}
     \operatorname{Tr} X_0 M (I-X_0) M
      &=\sum_i(X_0-X_0^2)_{ii}h_q(x_i)^2\\
      &\quad+\sum_{i<j}|(X_0)_{ij}|^2(h_q(x_i)-h_q(x_j))^2 .
 \end{aligned}
$$
第一行可把第二个谱点取零。由
$$
          h_q(x)-h_q(y)
                    =\frac{q(x-y)}{[1+(q-1)x][1+(q-1)y]}
$$
得到 (1) 的离散版，其质量就是 $q=1$ 处的值。质量有界，抽取弱极限即得 (1)。这里允许极限中谱点对靠到对角线上，没有假设存在一份可同时用于各 $\rho$ 的行列式表示。

## 真场两端的限制

由实场 Ward 等式和 $Y$ 两点非负，有
$$
            |H|\le K\le \min\{t\|a\|_1,s\|b\|_1\}.
$$
第一步也来自两种迹非负。故两种 $D$ 都在 $q\downarrow0$ 时趋零，正号在 $q\to\infty$ 时也趋零。对 (1) 用 Fatou 得到所述无质量的边。对于支撑不交的负号，$q\to\infty$ 时 $H\to0$，$K$ 有有限极限，故 Fatou 还给出 (2)。

说明最后的强场极限。把非场点积去，相对于只在场点按 $t a_i X_i$ 或 $s b_i X_i$ 独立倾斜的球面概率，剩余权是正光滑函数。$r=\sqrt q\to\infty$ 时这些点集中在 $e_X$。以 $r(1-X_i)$ 为变量，在各个独立倾斜下均收敛到形状参数 $(N-1)/2$、速率参数 $\rho a_i$ 或 $b_i$ 的 Gamma 变量，且各阶矩收敛。这直接由 $X_i$ 的密度正比于 $(1-X_i^2)^{(N-3)/2}$ 得到，在 $X_i<0$ 的积分只有指数小的尾。光滑权在该极限只给正常数，所以不同场点的这组缩放变量渐近独立，因而 $H\to0$。将第二端场转过角 $\theta$ 等价于转动它们在光滑权中的自旋，角导数可直接取极限。负二阶对数角导数正是 $K$，故其极限有限。

## 单谱点形式

对 (1) 的分母用
$$
        \frac1{A^2B^2}=\int_0^1\frac{6u(1-u)\,du}{(u A+(1-u) B)^4}
                 \qquad(A,B>0).
$$
将 $v=ux+(1-u)y$ 的推前测度记为 $\gamma_\pm$。于是 $q^{-2}D_\pm(q)$ 完全单调，且
$$
        D_\pm(q)=\int_{[0,1]}\frac{q^2}{(1+(q-1)v)^4}\,d\gamma_\pm(v).
$$
因此在对数场曲线上是固定形状 $\cosh^{-4}$ 的正混合。特别正号曲线有
$$
     \int_0^\infty D_+(q)\,\frac{dq}{q}
          =\frac16\int_{(0,1)}
                \frac{d\gamma_+(v)}{v^2(1-v)^2}<\infty ,
$$
有限性也由 Ward 上界。该等式不要求两端是平面。对实际对称柱仍缺随柱宽一致的估计，单靠 (1) 不能排除[两端实源反例](../../../ising-to-o-n/work/longitudinal-zero/resonance.md)中的宽平台。
