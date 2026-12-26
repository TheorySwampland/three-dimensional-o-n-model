# 树上多点势的常数一比较

**研究推导，待复核。** 用[物理树递推](../nullcone/prune.md)传递给定实磁测试。不同子边的计数可以和各自传来的磁测试相关。这里给每个顶点另留一份磁测试的方差，在合并时恰好相加，在传递时利用计数的上下方差界。这将[星形图](star.md)的剂量比较推进到任意深度的树，所用边强范围略小。

## 结论

取任意有限树，零场铁磁单位球面模型，固定整数 $N\ge3$，$\alpha=N/2$。每条无向边的强度可以不同，要求
$$
                  0\le J_e\le N/\sqrt{15}.
$$
用 $V(i,j)=\alpha^{-1}\mathbb E(s_i\cdot s_j)$，按[普通桥的实际时间](../traceaxis/active.md#普通链的绝对时间)记
$$
      V_t(i,j)=\int e^{-\sum_l t_lT_l^\gamma}\,d\mu_{ij}(\gamma).
$$
真空保持原图。则对所有 $t_i\ge0$ 有
$$
             \boxed{\qquad
                V_t\succeq(V^{-1}+\operatorname{diag}t)^{-1}.
                     \qquad}                                        \tag{1}
$$
允许任意实测试，同时取任意多个剂量至无穷，得到避开任一顶点集的单桥核大于等于在该点集上的线性预测残差阵。由[三维格林值上界](../../ising-ii/random.md#三维磁化起点在严格收缩区内)和[周期端点](../../continuity/endpoint.md#周期盒的穿越)，$\beta_*/N<0.2529<1/\sqrt{15}$，所以可以把三维临界图的单边强度用在这里。结论要求作用图是树，尚未处理三维格中的圈。[星形图的微分反例](ray.md#结论)也表明，(1) 不能改成任意两份逐点有序剂量之间的相同更新式。

## 单边与方差

从任意根 $o$ 向下指定各点的孩子。用[树递推 (2)–(7)](../nullcone/prune.md#递推)的 $(n,\xi,\zeta,B)$，下面列出所需公式。每一点的本地初值是独立的 $n\sim\operatorname{Poisson}(t_i)$，$\xi=f_i$ 为实测试，$\zeta=B=0$。从子边传来的数据均逐项相加，连同本地初值构成该点的输入。令
$$
      \widetilde B=B-\frac{\zeta}{\alpha+n}.
$$
始终有 $\zeta\ge0$，故合计时的 $\widetilde B$ 至少为各份的和。根处合计后有
$$
                  V_t(f,f)=\mathbb E\left[\widetilde B_o+
                                    \frac{\xi_o^2}{\alpha+n_o}\right].
                                                                    \tag{2}
$$

沿一条正边向父点传递。令 $a=J_e/2$，用[计数传递核](count.md#传递核)的 $b_j$ 以及 $p_{nk}$，记
$$
 b=b_0,\qquad h=b/a,\qquad r=(1-b^2)/\alpha.
$$
固定输入，按 $p_{nk}$ 抽 $k$，令 $j=n+k$。输出的计数是 $k$，输出测试是 $\xi'=b_j\xi$。写 $\mathbb E_n$ 只平均这一次抽样，
$$
 \begin{aligned}
  g_n&=\mathbb E\frac1{\alpha+n+M},\quad
       \Pr(M=l)=\frac{a^{2l}}{l!(\alpha)_l F_\alpha(a^2)},\\
  D_n&=\mathbb E_n\frac{b_j(b_j-b_{j+1})}{\alpha+k},
                   \qquad L_n=g_n-D_n,\\
  \mathbb E_n\widetilde B'&=\widetilde B+L_n\xi^2,\qquad
   \mathbb E_n b_j=a g_n,\qquad \mathbb E_n k=a^2(h-g_n).
 \end{aligned}                                                       \tag{3}
$$
$M$ 的期望表示只用来计算 $g_n$，与实际抽样无关。置 $q=1/15,\ \tau=1/3$。这一页的关键是对每条边和任意实数 $x,z$ 证明
$$
\boxed{\begin{aligned}
 &\mathbb E[\widetilde B'+2z\xi'-k z^2]
                         -\frac\tau\alpha\operatorname{Var}\xi'\\
 &\qquad\ge \mathbb E[\widetilde B+2x\xi-nx^2]
              -\frac\tau\alpha\operatorname{Var}\xi
                    -\frac{(x-bz)^2}{r} .
\end{aligned}}                                                       \tag{4}
$$
方差用输入所涉及的整棵子树的随机性，输出还计入本次的 $k$。特别不要求在固定 $n,\xi$ 的条件下成立。

先说明 (4) 的用途。给定整张实列表 $(x_i)$，在 (4) 取 $x=x_i,z=x_{p(i)}$，$p(i)$ 是父点。在每个点，由各子边独立和本地测试为常数，输入测试的方差等于各子边传来方差之和。用 $\widetilde B$ 的合计不等式一直到根，最后用 (2) 及
$\xi_o^2/(\alpha+n_o)\ge2x_o\xi_o-(\alpha+n_o)x_o^2$，得到
$$
 V_t(f,f)\ge 2\sum_i f_i x_i
       -\left(\alpha x_o^2+\sum_{i\ne o}
                             \frac{(x_i-b x_{p(i)})^2}{r}\right)
                   -\sum_i t_i x_i^2 .
$$
括号内各边按各自参数，整体就是 $x^\top V^{-1}x$，因为树上点积二点沿唯一路径乘各边 $b$，用根方差 $1/\alpha$、逐边回归系数 $b$、独立增量方差 $r$ 的高斯树即可核对。对 $x$ 取上确界即得 (1)。

## 抽去方差以前的二次式

按 (3)，(4) 等价于
$$
 \begin{split}
   \mathbb E I_n+\frac\tau\alpha\operatorname{Var}\xi
             &\ge \frac\tau\alpha\operatorname{Var}\xi',\\
 I_n&=L_n\xi^2-2(x-a g_n z)\xi+n x^2
                       -a^2(h-g_n)z^2+(x-bz)^2/r .
 \end{split}                                                         \tag{5}
$$
下面用
$$
 \begin{gathered}
    p=a^2/\alpha^2\le q,\qquad
         s=1/\alpha,\quad u=\alpha/(\alpha+n),\quad w=1-u,\\
      Y=\frac{x-b z}{\alpha r},\qquad e=\xi-nx-\alpha Y,\qquad
           \rho=1-q,\quad \kappa=\rho^2,\quad d=\kappa+(1-\kappa)u .
 \end{gathered}
$$
在 $n\ge1$ 时 $0<u\le1/(1+s)$。下文列出的系数若在 $n=0$ 乘 $w$，整项约定为零。

由[逐边估计 (1)](balance.md#结论)，
$$
     I_n\ge \left(\rho-\tfrac15\right)\frac{e^2}{\alpha+n}
         +p w\,[\,Y_0 Y^2-X_0 x^2-2 Z_0(xY)_+\,] ,                 \tag{6}
$$
其中
$$
 \begin{aligned}
     L&=1/(1+\rho s),\qquad D=\min(1,2u),\\
     R&=L+\frac{D(1+q u)}{(1+s)d^2},\qquad
                   S=\frac{2+3q}{1+s},\qquad E=10q w u s,\\
     X_0&=L+\frac{D w}{(1+s)d^2}+E R^2,\qquad
     Y_0=\frac{\rho^4[1+(2\kappa-1)u]}{1+s}-E S^2,\qquad
     Z_0=\frac{u}{1+s}(1/d^2+q s L).
 \end{aligned}
$$
这里保留了混合项的符号，$(xY)_+=\max(0,xY)$。

## 传出测试的方差上界

写 $\xi'=b_j e+Z$，其中 $Z=b_j(n x+\alpha Y)$。取
$$
       H_1=\frac{u^3}{\rho(1-us)^2},\qquad H_2=q u^2.
$$
有
$$
 \frac1\alpha\operatorname{Var} Z
 \le p\,\mathbb E w\Big\{
     H_1[(1+q)^2x^2+Y^2+2(1+q)(-xY)_+]
                 + H_2(w x^2+u Y^2)\Big\}.                         \tag{7}
$$
先在给定 $n$ 时对 $k$ 用[固定输入的方差界](count.md#上界)，常数一。因
$$
   b_{n+k-1}-b_{n+k}\le
                  \frac{a}{(\alpha+n)(\alpha+n+1)}\quad(k\ge1),
     \qquad
   \mathbb E_n k
      =a^2(h-g_n)\le\frac{a^2 n}{\alpha(\alpha+n)}=p\alpha w ,
$$
将 $Z$ 的后向差平方乘 $k$ 取期望再除以 $\alpha$，至多为
$p w\,[a^2/(\alpha+n+1)^2](w x+uY)^2$。用 $p\le q$ 和凸性，得到 $H_2$ 项。

再对 $\bar Z_n=\mathbb E_n Z=a g_n(n x+\alpha Y)$ 用[输入方差界 (1)](count.md#上界)。由 (3)，
$$
    \bar Z_n-\bar Z_{n-1}=
       a\,\mathbb E\frac{\alpha(x-Y)+M x}
                {(\alpha+n+M)(\alpha+n-1+M)} .
$$
$\mathbb E M=ab\le q\alpha$，分母倒数随 $M$ 不增，因此这个差可写成
$$
      c_n [(1+\theta_n)x-Y],\quad
      0\le c_n\le\frac{a\alpha}{(\alpha+n)(\alpha+n-1)},\qquad
                                     0\le\theta_n\le q.
$$
将差的平方乘 $n/(\alpha\rho)$ 取平均，得到 $H_1$ 项。用全方差公式即证 (7)。

对 $\xi'$ 两项用方差三角及平方不等式，得
$$
 \frac\tau\alpha\operatorname{Var}\xi'
  \le 5\tau q\,\mathbb E\frac{e^2}{\alpha+n}
                             +\frac{5\tau}{4\alpha}\operatorname{Var} Z ,
                                                                    \tag{8}
$$
因为 $b_j\le a/(\alpha+n)$。

## 以输入方差支付误差

在 (6) 的第一项扣去 (8) 的第一项，还剩系数
$A=\rho-1/5-5\tau q=28/45$。用[输入的下界 (3)](count.md#下界)，
$$
        A\mathbb E\frac{e^2}{\alpha+n}
             +\frac\tau\alpha\operatorname{Var}\xi
         \ge P x^2\,\mathbb E w,\qquad
       P=\frac{A}{(1+\ell)(1+3A+(1+\ell)s)},\quad \ell=5q/4 .
$$
于 $n\ge1$，记
$$
 \begin{aligned}
     X_* &=X_0+\tfrac5{12}[H_1(1+q)^2+H_2 w],\\
     Y_* &=Y_0-\tfrac5{12}(H_1+H_2 u).
 \end{aligned}
$$
因 $H_1\le u/\rho$，
$\frac5{12}(1+q)H_1\le Z_0$，所以 (6)、(7) 中两种相反符号的混合项合计损失至多 $2p w Z_0|xY|$。由[有理数界 (2)](balance.md#有理数界)，在 $0<s\le2/3,\ 0\le u\le1/(1+s)$ 有
$$
              Y_*>0,\qquad (P-q X_*)Y_*>q Z_0^2 .
$$
由 $0<p\le q$，得
$$
         (P-p X_*)x^2 +p Y_*Y^2-2p Z_0|xY|\ge0 .
$$
乘 $w$ 取平均就证明了 (5)，从而得到 (1)。零边由连续性或直接断开处理。
