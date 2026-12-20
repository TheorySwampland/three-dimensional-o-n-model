# 两个公共端点之间的多条二边路径

## 结论

取整数 $N\ge2$，有限零场单位球面铁磁模型，$C_{ij}=s_i\cdot s_j$。固定两个不同的端点 $p,q$，另取集合 $I$，其中每个点的全部邻点都在 $\{p,q\}$。其余图任意。若两点对 $A,B$ 的顶点属于 $\{p,q\}\cup I$，而且**不在 $I$ 内共用顶点**，则
$$
                           \operatorname{Cov}(C_A,C_B)\ge0 .          \tag{1}
$$
特别地，任意四个不同的中间点之间可取任意两个不交点对。端点 $p,q$ 可以在两份读数中重复。只要求 $p,q$ 之间除这些路径外的总角权正、有界且不减。此条件对任意额外的两端铁磁图由[角核的正展开](../../longitudinal-zero/terminal.md)保证。

证明利用[两条二边路径的比较](parallel.md)以及下面的导数比。保留端点内积为唯一的实变量后，两个点积读数的条件均值都可能先减后增。各自与端点内积正关联，单凭这一点还不足以推出 (1)。

## 条件均值和比较函数

先取所涉及的各条臂的强度严格正。给定 $s_p=e,\ s_q=f$，记 $t=e\cdot f$。中间点 $\nu$ 的两条臂强度写为 $a_\nu,b_\nu$，定义
$$
  X_\nu=a_\nu e+b_\nu f,\qquad x_\nu=|X_\nu|^2,\qquad
  K_\nu(t)=\int e^{X_\nu\cdot s}\,d\sigma(s),\qquad
  D_\nu(t)=D(x_\nu)
$$
其中 $D(x)=\sqrt x/L(\sqrt x)$ 用[球面单点函数](parallel.md#球面单点函数)的记号。若 $\nu=p$ 或 $q$，相应地直接取 $X_\nu=e$ 或 $f$，并取 $K_\nu=D_\nu=1$。


若某点对内部两点相同则结论显然。令 $A=\{i,j\}$，写
$$
 K_A=K_iK_j,\quad G_A=D_iD_j,\quad w_A=X_i\cdot X_j,\qquad
      H_A(t)=\mathbb E[C_A\mid e,f]=w_A/G_A .
$$
$B$ 同样定义。由于不共用随机的中间点，条件协方差为零。若 $\rho_0$ 是两份独立球面方向的内积律，
$$
 d\rho(t)=\mathrm{const}\cdot K_A(t)K_B(t)R(t)\,d\rho_0(t),
$$
其中 $R$ 汇总其它路径和额外网络，则只需证明
$\operatorname{Cov}_\rho(H_A,H_B)\ge0$。

若某点对仅含两个端点，直接用[二边路径比较](parallel.md)即可。以下两对都至少含一个中间点。对每一对将构造严格递增的函数 $J_A,J_B$，满足

* $H_A'/J_A'$ 不减。
* 在 $-1<y<x<1$ 上，
  $$
       K_A(x)K_A(y)\frac{J_A(x)-J_A(y)}{x-y}                         \tag{2}
  $$
  正且对两变量分别不减。

这里只列 $A$，$B$ 的要求相同。

## 两次协方差比较

先说明两条性质的作用。只看 $A$ 中的中间点及相应的臂，角律为 $\rho_A\propto K_A\rho_0$，有
$$
                     \operatorname{Cov}_{\rho_A}(t,H_A)\ge0 .
$$
有两个中间点时见[单环比较](parallel.md#定理)。若 $A=\{p,i\}$，单独图为 $p,i,q$ 三点路径。给定 $s_i$ 后以条件均值 $g_{iq}s_i$ 代替 $s_q$，原协方差即 $g_{iq}\operatorname{Var}(C_{pi})\ge0$，另一端同理。第一条性质保证 $H_A'$ 至多从负转正一次。

用[不减角权的积分论证](parallel.md#不减的角权保持协方差符号)，相对基准 $\rho_A$ 的双份协方差公式，把第二读数 $t$ 换成 $J_B$ 并把律换成 $\rho$，等于在积分中多乘正常数及
$$
            R(x)R(y)\,K_B(x)K_B(y)
                      \frac{J_B(x)-J_B(y)}{x-y}.
$$
此因子在 $x>y$ 上逐坐标不减。该积分论证对一般逐坐标不减因子也成立。具体地，在 $y<u<x$ 上按 $(x-y)d\rho_A(x)d\rho_A(y)$ 归一化，此因子的均值随 $u$ 不减。因为固定一变量时，另一变量的条件律对所固定的变量按似然比不减。先增大 $x$ 的下界再增大 $y$ 的上界，每一步都使均值不减。按 $H_A'$ 的符号分段即得
$$
    \operatorname{Cov}_\rho(H_A,J_B)\ge0,\qquad
                        \operatorname{Cov}_\rho(J_A,H_B)\ge0 .       \tag{3}
$$

接下来以 $F$ 表示 $\rho$ 的分布函数。对光滑读数 $a,b$，有
$$
  \operatorname{Cov}_\rho(a,b)=
    \iint a'(u)b'(v)F(\min(u,v))[1-F(\max(u,v))]\,du\,dv .
$$
由分解为阶跃函数的积分即得。把此式中的 $a,b$ 先取成 $J_A,J_B$，归一化被积函数为概率密度。该密度的各二阶子式非负，因为核除以
$(1-F(u))(1-F(v))$ 后就是 $\min(F(u)/(1-F(u)),F(v)/(1-F(v)))$。于是给定第一坐标，第二坐标的条件律随第一坐标随机增加。分别在两坐标取不减函数 $H_A'/J_A'$、$H_B'/J_B'$，它们的协方差非负，整理即
$$
 \operatorname{Cov}_\rho(H_A,H_B)\ge
 \frac{\operatorname{Cov}_\rho(H_A,J_B)
              \operatorname{Cov}_\rho(J_A,H_B)}
                   {\operatorname{Cov}_\rho(J_A,J_B)}\ge0 .
$$
分母因两个函数严格递增而严格正。故只剩构造。

## 单点导数的改进

回到单点的 $x,D,P=D'$ 记号，定义
$$
             s=2xP/D,\qquad v=-D P'/P^2 .
$$
除了 $0\le s<1$，还有
$$
                         v>(1+s)/2 .                                 \tag{4}
$$
用[单点方程](parallel.md#球面单点函数)直接求导可得
$$
 \begin{aligned}
    2x s'&=s[2-(v+1)s],\\
    2x v'&=v(N-4-2D+s)+2D+2s v^2 .
 \end{aligned}
$$

起点 $v(0)=2N/(N+4)>1/2$。若在正半轴有 $v=(1+s)/2$，此处用 $D\ge N\ge2$，
$$
     2x(v'-s'/2)\ge (1-3s/2)^2+3s^3/4>0 .
$$
右侧就是令 $D=N=2$ 时的值，代入后的 $D$ 系数为 $1-s>0$，$N$ 系数也为正。这排除首次接触，证明 (4)。特别地，$P$ 递减且 $P\le1/(N+2)$。

## 构造导数比

以下只看 $A$，略去下标 $A$，用撇号表示对 $t$ 求导。令
$$
  l_i=D_i'/D_i,\qquad l=l_i+l_j=G'/G,\qquad
            Q=-l'/l^2,\qquad r=w l/w'.
$$
有中间点时 $l,w'$ 都严格正。对中间点，令 $s_i=s(x_i)$，由 (4) 有
$$
         l_i=\frac{a_i b_i s_i}{x_i},\qquad
              -l_i'\ge \frac{3+s_i}{2} l_i^2 .
$$
若 $i$ 为端点，则 $s_i=l_i=0$。这些记号与原点的值均按连续性延拓。由两个场向量的 Cauchy 不等式，$w^2\le x_i x_j$，且 $w'\ge2\sqrt{a_i b_i a_j b_j}$，所以当 $r\ne0$ 时
$$
                   \frac{4l_i l_j}{l^2}\le\frac{s_i s_j}{r^2}.
$$
有端点时左边本来就等于零。

于是 $Q\ge3/4$。写 $s_*=\min(s_i,s_j)$，在 $r>0$ 时更有
$$
          Q\ge\frac{3+s_*}{2}
                       \left(1-\frac12\min(1,s_*/r^2)\right).
$$
当 $s_*\le r^2$ 时右侧关于 $s_*$ 是凹二次式。取两端最小值，再考虑 $s_*\ge r^2$，得到
$$
         Q\ge(3+r^2)/4\quad (0<r\le1),\qquad Q\ge1\quad(r\ge1).
$$
选择几乎处处定义的 $\epsilon(t)=\tfrac12\mathbf1_{\{r\le1\}}$。令
$$
               B=-1/G,\qquad
               E(t)=\exp\left(-\int_0^t\epsilon(v)l(v)\,dv\right),
                       \qquad J'=E B'=E\,l/G .
$$
$J$ 的加法常数任意。由直接微分，
$$
              \left(\frac{H'}{J'}\right)'
                  =\frac{w'}E[Q-1+\epsilon(1-r)]\ge0 .
$$
右端在 $r\le0$ 用 $Q\ge3/4$，在 $0<r\le1$ 用
$(3+r^2)/4-(1+r)/2=(1-r)^2/4$，在 $r>1$ 直接非负。即使 $\epsilon$ 跳跃，左侧所微分的比值绝对连续，故第一条性质成立。

## 割线斜率的权重

写 $\lambda_i=K_i'/K_i$，端点取零，$\lambda=\lambda_i+\lambda_j$。球面单点公式给
$$
          \lambda_i=a_i b_i/D_i,\qquad
                l_i=2P(x_i)\lambda_i\le c\,\lambda_i,\qquad
                   c=\frac2{N+2}\le\frac12 .
$$
先用 $B$ 代替 (2) 中的 $J$。所得正函数对 $x$ 的对数导数至少为
$(1-\sqrt c)\lambda(x)$，对 $y$ 同样成立。

事实上记 $U_i=K_i/D_i$。单个中间点上，
$$
      \frac{K_i(x)U_i(y)-U_i(x)K_i(y)}{x-y}
          = \frac{K_i(x)K_i(y)}{a_i b_i}
                            \frac{\lambda_i(y)-\lambda_i(x)}{x-y}.
$$
它对 $x$ 的对数导数至少为
$\lambda_i(x)-\sqrt{-\lambda_i'(x)}$。由[球面单点逼近](../../continuity/cone-source.md#单点逼近)，$K_i(t)$ 是根全在 $-1$ 左侧的多项式在复紧集上的一致极限。对逼近式，$\lambda_i$ 为若干 $1/(t+\rho)$ 的和，相应的差商是
$1/[(x+\rho)(y+\rho)]$ 的和。取对数导数的损失最多为最大的 $1/(x+\rho)$，而此值不超过这些量的平方和开方。取极限给出所述界。又
$-\lambda_i'=l_i\lambda_i\le c\lambda_i^2$，故该界至少为 $(1-\sqrt c)\lambda_i(x)$。对 $y$ 同理。


对乘积，把
$$
    K(x)K(y)[B(x)-B(y)]
     =K_i(x)K_j(x)U_i(y)U_j(y)-U_i(x)U_j(x)K_i(y)K_j(y)
$$
拆成两个单点差分别乘 $K_j(x)U_j(y)$ 和 $U_i(x)K_i(y)$。$U_i$ 的对数导数是 $\lambda_i-l_i\ge (1-c)\lambda_i$，且 $1-c\ge1-\sqrt c$。两项分别满足所述下界，故它们之和也满足。端点的单点差为零，另一个因子为一，不影响结论。

最后由 $B$ 换为 $J$ 时，多乘因子
$$
       \bar E=\frac{\int_y^x E(t) B'(t)\,dt}{B(x)-B(y)}.
$$
其对 $x,y$ 的对数导数分别至少为 $-l(x)/2,-l(y)/2$。为证，置 $r_0=G(y)/G(x)\in(0,1)$。因 $0\le\epsilon\le1/2$，
$$
 \bar E\le E(y)\le E(x)r_0^{-1/2},\qquad
 \frac{\bar E}{E(y)}
      \ge\frac{1}{1-r_0}\int_{r_0}^1 u^{1/2}\,du .
$$
后一式是把 $u=G(y)/G(t)$ 代入，使用 $B'$ 的定义。于是
$$
 \begin{aligned}
 -\partial_x\log\bar E
    &= l(x)\frac{r_0}{1-r_0}\left(1-\frac{E(x)}{\bar E}\right)
                      \le l(x)/2 ,\\
 -\partial_y\log\bar E
    &= l(y)\frac{1}{1-r_0}\left(\frac{E(y)}{\bar E}-1\right)
                      \le l(y)/2 .
 \end{aligned}
$$

第一式只用 $r_0/(1+\sqrt{r_0})\le1/2$。第二式整理后只需
$\sqrt{r_0}\,[1+(1-r_0)/2]\le1$，由算术几何平均或直接展开即可。由于
$1-\sqrt c-c/2>0$，而 $l\le c\lambda$，前面留出的对数导数下界足以扣去这两项。于是 (2) 逐坐标不减。两条性质都已验证，(1) 得证。臂强度为零时按连续性取极限即可。

## 另一种推法与分数次角权

对于 (1)，也可将每个点对的读数分别用[四点核传递](tetrahedron.md)或[共端点传递](passage.md#共端点的任意模块)送到接口 $pq$，再用[两支路的粘合](passage.md#两个条件均值)。这对普通角权给出较短的证明。

上面的割线证明另有以下适用范围。令 $I_A,I_B$ 为两点对中出现的中间点，**允许两者有交**。只比较上面的两个条件均值 $H_A,H_B$。取
$$
    \theta_*=\sqrt{\frac2{N+2}}+\frac1{N+2}<1,\qquad
     d\eta(t)=\mathrm{const}\cdot R(t)
       \prod_{\nu\in I_A\cup I_B} K_\nu(t)^{\theta_\nu}\,d\rho_0(t),
                    \qquad \theta_\nu\ge\theta_* ,
$$
$R$ 仍为正、有界、不减。则
$$
                              \operatorname{Cov}_\eta(H_A,H_B)\ge0.   \tag{5}
$$
在交集内每个点的权只计一次。若两点对共用中间点，(5) 只处理全协方差公式中条件均值的那一项。

为证，取 $\rho_0$ 本身作两次比较中的基准。对每个点对，$H(t)\ge H(-t)$ 在 $0<t<1$ 成立，由[夹角比较](parallel.md#不减的角权保持协方差符号)及零臂极限即可看出。端点也可由仅一条正臂的强度趋于无穷得到。故 $\operatorname{Cov}_{\rho_0}(t,H)\ge0$。若两点对中有一个就是 $pq$，直接应用同页的不减重权论证。其余情形，割线斜率一节已证 (2) 对 $x$ 的对数导数至少为 $(1-\sqrt c-c/2)\lambda(x)$，对 $y$ 同理，$c=2/(N+2)$。将其中的 $K_A$ 换成
$\prod_{\nu\in I_A} K_\nu^{\theta_\nu}$，该下界仍非负，$B$ 同样成立。于是从 $\rho_0$ 的协方差改用 $\eta$ 及 $J_B$，或改用 $\eta$ 及 $J_A$ 时，新乘因子均逐坐标不减。(3) 对 $\eta$ 成立以后一切照旧，得到 (5)。
