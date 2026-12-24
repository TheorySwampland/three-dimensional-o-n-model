# 各分量的两端响应与两标记比较

**研究推导，待复核。** 任意有限零场单位球面铁磁图，$N\ge2$ 有限。沿用[真二荷矩阵](compound.md)中的 $G,K,A$。固定两点 $x\ne y$，记 $g=G_{xy},\ k=K_{xy}$。对非负实窗 $f$，有
$$
 \boxed{\begin{gathered}
     G_{fx}\ge g G_{fy},\qquad G_{fy}\ge g G_{fx},\\
     g(1-k)G_{fx}\ \ge\
            (g^2-k) G_{fy}+(1-g^2) A_{x,fy}.
 \end{gathered}}                                                      \tag{1}
$$
钉住 $s_x$ 在第一轴，记前两实轴为 $X,Y$。末式等价于
$$
 \operatorname{Cov}(X_f,X_y)\langle Y_y^2\rangle
               \le \operatorname{Var}(X_y)\langle Y_fY_y\rangle
$$
在该钉住律下成立。事实上 $G_{fx}=\langle X_f\rangle$，$G_{fy}=\langle X_fX_y\rangle+(N-1)\langle Y_fY_y\rangle$，$A_{x,fy}=\langle X_f X_y\rangle-\langle Y_fY_y\rangle$。

这将 [XY 的三端比较](minor.md#三端比较)推广到各分量。证明直接使用[球面双荷源逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)和一维球面矩计算，没有假定球面点积的第二 Griffiths 不等式。

## 固定两端的平面角

设 $s_x$ 为第一基向量，$s_y=(\cos\theta,\sin\theta,0,\ldots,0)$，记 $w=e^{\mathrm i\theta},\,t=\cos\theta$。去掉这两个点，在其余图用 $z_j=X_j+\mathrm iY_j$，取双荷源
$$
          p_i=\frac{J_{ix}+w^{-1}J_{iy}}2,\qquad
          q_i=\frac{J_{ix}+wJ_{iy}}2
$$
分别乘 $z_i,\bar z_i$。先设每个剩余点到两点都有正耦合，最后用连续性去掉。令 $B(w)$ 为该图带源配分，$C(w)$ 为再插入 $z_f$ 后的积分，$f$ 在 $x,y$ 的部分分别按 $1,w$ 计入。两点之间的直接作用 $e^{J_{xy}t}$ 单独保留。

取上述球面双荷源配分的多项式逼近，记对应的 $B,C$ 为 $B_M,C_M$，其中插入用方向导数。此逼近实系数，正负源次数平衡，零场各向同性时交换两类源不变。末一点也直接来自单点多项式只依赖 $p_i q_i$ 及边作用对称。于是在代入 $p,q$ 后，$B_M$ 是倒数对称的 Laurent 多项式。它只有负实根，且
$$
 \begin{aligned}
 B_M(w)&=\mathrm{const}\prod_j(c_j+t),
             &c_j&\ge1,\qquad t=(w+w^{-1})/2,\\
 \frac{C_M(w)}{B_M(w)}
        &=a+bw+\sum_{r>0} u_r\frac{w}{w+r},
             &a,b,u_r&\ge0.                                        \tag{2}
 \end{aligned}
$$
第一行常数为正。确实对 $0<\arg w<\pi$，任取
$$
                   -\pi/2<\phi<\pi/2-\arg w .
$$
将两端平面坐标同时乘 $e^{\mathrm i\phi}$，即让 $p_i,q_i$ 分别乘 $e^{-\mathrm i\phi},e^{\mathrm i\phi}$，所有源实部皆正。因此逼近式无零，而平衡性使配分不变。共轭和正实轴也给无零。两类源的平衡次数还使插入项正好乘 $e^{\mathrm i\phi}$。沿非负方向改变第一个荷源，单变量多项式在闭右半平面无零，对数导数在零处的实部非负。故
$$
              \operatorname{Re}
                \left(e^{\mathrm i\phi} C_M(w)/B_M(w)\right)\ge0.
$$
将 $\phi$ 送到左端点即知 $C_M/B_M$ 在上半平面虚部非负。它在正实轴也非负，于是有和[三端子式 (3)](minor.md#实稳定逼近)相同的部分分式。第一行由倒数对称性配对负根得到，$-1$ 处的根若有则为偶重。

令 $P(t)=e^{J_{xy}t}\prod_j(c_j+t)$。取球面坐标基本律 $d\omega_N\propto (1-t^2)^{(N-3)/2}\,dt$，下式记均值为对 $P\,d\omega_N$ 归一。以 $F=C_M/B_M$ 计算
$$
 \begin{aligned}
    g&=\mathbb E t,\qquad k=\mathbb E\frac{Nt^2-1}{N-1},\\
    G_{fx}&=\mathbb E \operatorname{Re} F,\qquad
    G_{fy}=\mathbb E \operatorname{Re}(w^{-1}F),\\
    A_{x,fy}&=
        \frac{N\mathbb E(t\operatorname{Re} F)-G_{fy}}{N-1}.
 \end{aligned}                                                       \tag{3}
$$
这几项暂指逼近读数。因 $B$ 在单位圆严格正，$B_M,C_M$ 在该圆上一致收敛，(3) 的极限就是原始读数。这也可从固定 $s_x$ 后对 $s_y$ 的均匀横向旋转直接看出。

## 一维矩

下述结论对 $P$ 和删去其中任意因子 $c_j+t$ 后的权都成立。把当前权记为 $P_0$，按 $P_0\,d\omega_N$ 归一，记
$$
       m=\mathbb E t,\qquad u=\mathbb E t^2,\qquad v=\mathbb E t^3,
       \qquad k_0=\frac{Nu-1}{N-1},\quad D=u-m^2,\quad E=v-mu .
$$
有
$$
 \boxed{\quad
    0\le m,\qquad D\le (1-m^2)/N,\qquad
    m(1-u)D/(1-m^2)\le E\le 2m(1-u)/(N+1).
       \quad}                                                        \tag{4}
$$
事实上 $\psi=P_0'/P_0$ 非负递减，$(1+t)\psi$ 递增。$P_0$ 递增给 $m\ge0$。给定 $|t|=r$ 的 $t$ 均值为 $r(P_0(r)-P_0(-r))/(P_0(r)+P_0(-r))$，随 $r$ 不减，故 $E\ge0$。对 $1,t,t^2$ 分别分部积分得
$$
   \mathbb E\left[(1-t^2)\psi(t)\,(1,t,t^2)\right]
        =\big((N-1)m,\ (N-1) k_0,\ (N+1)v-2m\big).
$$
在 $(1-t^2)$ 加权下用 $\psi$ 递减，在 $(1-t)$ 加权下用 $(1+t)\psi$ 递增，得
$$
      m\frac{m-u}{1-m}\le k_0\le
                     m\frac{m-v}{1-u}\le m^2 .
$$
右端给 $D$ 的界，左端改写成 $N(m^2-k_0)\le m(1-k_0)$。若 $m>0$，用分部式中三个矩的 Cauchy 不等式，
$$
                  (N+1)v\ge 2m+(N-1)k_0^2/m .
$$
于是
$$
   (1-m^2)E-m(1-u)D\ge
    \frac{N-1}{N^2m(N+1)}
       \left[m^2(1-k_0)^2-N^2(m^2-k_0)^2\right]\ge0.
$$
$m=0$ 时下界直接用 $E\ge0$。为证上界，给定 $|t|=r$，写 $d(r)=(P_0(r)-P_0(-r))/(P_0(r)+P_0(-r))$。那么 $(1-t^2)\psi(t)$ 的条件均值随 $r$ 不增。的确常数对数导数的贡献正比于 $1-r^2$，每个一次因子的贡献为
$$
             \frac{1-r^2}{c_j^2-r^2}\big(c_j-r d(r)\big),
$$
两因子都非负不增。因此该量与 $t^2$ 的协方差非正，即 $(N+1)v-2m\le(N-1)mu$。这证明 (4)。

## 单个极点

(1) 对 $F$ 线性。$F=1,w$ 时直接成立。对 (2) 的单个极点，取
$$
        F=\frac{w}{w+r}=\frac{1+r w}{1+2rt+r^2},
        \qquad P_0=\frac{P}{1+2rt+r^2}.
$$
该分母正好来自被约去的一个 $c_j+t$ 因子，允许相差正常数。用 (4) 中的记号，令 $d=1+2rm+r^2,\ \lambda=2r/d$。则
$$
 \begin{aligned}
    g&=m+\lambda D, & k&=k_0+\frac N{N-1}\lambda E,\\
    dG_{fx}&=1+rm, & dG_{fy}&=m+r,\qquad
              d A_{x,fy}=m+r k_0 .
 \end{aligned}
$$
因此
$$
    d(G_{fx}-gG_{fy})=1-m^2-\lambda(m+r)D\ge0,\qquad
    d(G_{fy}-gG_{fx})=r(1-m^2)-\lambda(1+rm)D\ge0,
$$
用到 $\lambda(m+r)\le2$、$\lambda(1+rm)\le2r$。将 (1) 末行左减右乘 $d$，恰为
$$
      (1-k)(g-m)(1-rg)+r(1-g^2)(k-k_0).
$$
再除以 $N\lambda/(N-1)$ 并合并 $E$ 项，得到
$$
   (1-u)(1-rg)D
     +\big[r(1-m^2)-\lambda(1+rm)D\big]E .
$$
方括号非负，可将 (4) 的 $E$ 下界代入。所得为
$$
       (1-u)D\left[1-\frac{\lambda(r+m)D}{1-m^2}\right]\ge0 .
$$
这完成有限逼近上的证明，因此取极限给出 (1)。

同一分解还给出
$$
        \boxed{\qquad
        0\le A_{y,xf}-kG_{xf}\le
                          g\big(G_{yf}-A_{x,yf}\big).
                    \qquad}                                        \tag{5}
$$
的确 $d A_{y,xf}=k_0+r m$，故右减左乘 $d$ 等于
$$
               (k-k_0)(1+r m)+r(1-k_0)(g-m)\ge0 .
$$
这里 $k-k_0\ge0,\ g-m\ge0$ 分别由 $E,D$ 的符号得到。另一方面
$$
         d(A_{y,xf}-kG_{xf})
            =\frac N{N-1}\big[r m(1-u)-\lambda(1+rm)E\big]\ge0
$$
由 (4) 和 $\lambda(1+rm)\le 2r$ 得到，最后一步取 $N\ge3$。常数和 $w$ 两项直接核对。$N=2$ 的下界用[两次插入 (2)](minor.md#三端比较)。右边也可写成钉住 $x$ 后的 $N g\langle Y_fY_y\rangle$。

## 两标记

对任意 $f\ge0$，任意带号实权 $h$ 支持在 $\{x,y\}$，有
$$
            (h^{\mathsf T} A_{ff})^2
                         \le G_{ff}^2\, h^{\mathsf T}K h .           \tag{6}
$$
先取 $h\ge0$。对 $N\ge3$，在固定 $s_x=e_1$ 的余图中各点多出平行外场 $J_{ix}$。由[单侧荷源的对数凹性](../../phase-diagram/charge.md)，在 $p_i=q_i=J_{ix}/2$ 处对 $p$ 的任意实方向取对数二阶导非正。边界用连续性，方向中 $x$ 本身只给常数。于是 $G_{\cdot x}\otimes G_{\cdot x}-A_x$ 半正定。按[两标记的正交投影](minor.md#两标记的秩一式)逐式应用 (1)，可将 $f$ 换成支在 $x,y$ 的非负窗，同时提高两处 $A$ 且不增 $G_{ff}$。再用[树上任意有限分量的比较](tree.md#任意有限分量)，其中单边证明只需基本矩条件 $0\le g,k<1$ 及 Jensen 不等式。$k\ge0$ 可用[完全正性](compound.md#真空表)。

在 $N=3,4$ 时还可允许 $h$ 带号。把轴分为维数都至多二的两块，记第一块平方振幅为 $r$。给定 $r$ 后，第一块中 $s_f,s_l$ 的点积的条件均值 $H(r)$ 对非负 $f,l$ 递增，$r$ 的分布及固定 $r_x$ 以后的条件分布满足 [FKG 格条件](../../os/vector/cluster.md#振幅单调差与正链权)。由固定单点自旋后的旋转对称性，
$$
    \mathbb E[H(r)\mid r_i]-\mathbb E H(r)
                      = A_{i,fl}(r_i-\mathbb E r_i).
$$
特别 $\mathbb E[r_y\mid r_x]-\mathbb E r_y=K_{xy}(r_x-\mathbb E r_x)$。于是
$$
  0\le \mathbb E\operatorname{Cov}(H(r),r_y\mid r_x)
                   =(A_{y,fl}-K_{xy}A_{x,fl})\operatorname{Var}(r_y).
$$
交换两点得到另一式，故最优 $h$ 仍可取非负。$N=2$ 可直接用[三端子式](minor.md)。

## 五分量以上的带号标记

令 $N\ge5$，归一 $G_{ff}=1$。由 $A_x,A_y$ 非负，若最优系数不能同取非负，交换 $x,y$ 后必有
$$
        s=1-A_{x,ff}\in[0,1),\qquad
        D_*= k A_{x,ff}-A_{y,ff}>0.
$$
设 $\epsilon=1-k$。按二阶矩阵逆的显式公式，只须证明
$$
          D_*^2\le(1-k^2)(1-A_{x,ff}^2)
                         =\epsilon(2-\epsilon)s(2-s).                \tag{7}
$$
取 $m=G_{xf}$，$\xi=s_f-m s_x$，其中 $s_f=\sum_i f_i s_i$。用 $A_{i,\xi\xi}$ 表测试 $f-m\delta_x$。由 (5) 左端及 $A_{x,x\xi}=0$，
$$
        D_*\le k A_{x,\xi\xi}-A_{y,\xi\xi}.
$$
因 $A_{x,\xi\xi}\le0$，$A_{y,\xi\xi}\ge-\langle|\xi|^2\rangle/(N-1)$，且 $\langle|\xi|^2\rangle=1-m^2\le s$，有
$$
                      D_*\le\min\big(s/(N-1),1-s\big).              \tag{8}
$$

钉住 $s_x=e_1$，写 $\xi=(a,v),\ s_y=(b,w)$。由 $A_x$ 和 $k$ 的定义，
$$
       \langle |v|^2\rangle=\frac{N-1}N s,\qquad
       \langle a^2\rangle\le s/N,\qquad
       \langle |w|^2\rangle=\frac{N-1}N\epsilon.
$$
另有
$$
 \begin{gathered}
   \langle |z|^4\rangle\le\frac{N+1}{N-1}\langle |z|^2\rangle^2
                   \qquad(z=v,w),\\
   \langle a^4\rangle\le4+2/N .
 \end{gathered}                                                       \tag{9}
$$
确实横向任意一根单位方向的 $v,w$ 四阶矩至多为相应二阶矩平方的三倍。以该方向为时间轴，原钉住后的一次场全在另一根轴，实且固定。[球面稳定逼近](../../continuity/cone-source.md#实铁磁图)沿非负磁窗给虚场实根多项式，在虚场参数为零处的对数四阶导非正，故有此界。方向中若有零权可先加严格正权再取极限。由横向旋转平均即得 (9) 首行。回到零场用同样的界及全体旋转得 $\langle |s_f|^4\rangle\le 1+2/N$，钉住 $s_x$ 不改该标量矩。因 $\langle(a+m)^3\rangle\ge0$，展开 $a^4$ 后上界为 $1+2/N+6m^2-3m^4\le4+2/N$。三次矩非负由条件第一轴的正场 Ising 展开，或将 $a+m$ 展成平行分量的非负组合再用球面配对。

由 $(a b+v\cdot w)^2\ge a^2 b^2-2|a|\,|v|\,|w|$，再用 (9) 和 Cauchy，
$$
 \begin{aligned}
   D_*&\le \frac{N}{N-1}\left\langle
                a^2|w|^2+2|a|\,|v|\,|w|\right\rangle
                                +\frac{\epsilon s}{N-1}\\
       &\le\sqrt{\frac{(4+2/N)(N+1)}{N-1}}\,\epsilon
          +2\sqrt{\frac{N+1}{N(N-1)}}\,s\sqrt\epsilon
                                +\frac{\epsilon s}{N-1}\\
       &\le2.85\,\epsilon+1.1\,s\sqrt\epsilon .                       \tag{10}
 \end{aligned}
$$
其中第一行的余项只用 $-A_{x,\xi\xi}\le\langle|\xi|^2\rangle/(N-1)$。

若 (7) 失败，(8) 给 $s>0$、$\epsilon(2-\epsilon)<1/16$，故 $\sqrt{2-\epsilon}>1.4$，并且
$$
       \sqrt{\epsilon/s}
          < \frac{\min(1/4,(1-s)/s)}{1.4\sqrt{2-s}}.
$$
将 (10) 除以 $\sqrt{\epsilon s}$ 再乘 $\sqrt{2-s}$，用 $\sqrt{s(2-s)}\le1$，得到
$$
     1.4(2-s)<2.1\min(1/4,(1-s)/s)+1.1.
$$
这不可能。$s\le4/5$ 时右边至多 $1.625$，左边至少 $1.68$。其后右边减左边严格递减。于是 (7) 成立，证完 (6)。这里未将标记数增至任意多点，也没有给出 $N\ge5$ 时任意两腿的 $A_{y,fl}\ge k A_{x,fl}$。
