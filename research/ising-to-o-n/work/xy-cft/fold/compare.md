# 保留实指数权的二次差分

**研究推导，待复核。** 在有限铁磁零场 XY 图上写 $s_i=(X_i,Y_i)$，$X_p=\sum_i p_i X_i$，$p_i\ge0$。实指数可任意强。Hessian 比较后，保留每端**一次**指数配分。

## 有权比较

设 $H$ 在实坐标立方体只读 $X$，反号偶，二次连续可微。有一族实表 $p^a$ 及概率 $\nu$ 使 $|p_i^a|\le p_i$，并且
$$
               |\partial_{ij} H(X)|\le
                     B p_i p_j\int e^{X_{p^a}}d\nu(a).
                                                                    \tag{1}
$$
写 $P=\cosh X_p$。若 $J$ 同样只读 $X$，满足相同假设，记对应上盖 $C,q,Q$。则
$$
       \boxed{\quad
       |\operatorname{Cov}(H,J)|\le 2 B C\,\operatorname{Cov}(P,Q).
           \quad}                                                   \tag{2}
$$
若大端 $F$ 是整体反号偶的两色函数，只要求两种同色二阶偏导绝对值各至多 $w_iw_j$，$w_i\ge0$，则
$$
       \boxed{\quad
       |\operatorname{Cov}(H,F)|
             \le \tfrac B2 E[P(X_w^2-Y_w^2)] .
           \quad}                                                   \tag{3}
$$

用[两色符号及振幅正关联](../concentration/hessian.md#给定振幅及簇)的表 $\mathcal C$。给定振幅 $u_i=|X_i|$ 和两色 FK 图，第一色各簇号 $\sigma_S$ 独立公平。记 $p_S=\sum_{i\in S}p_i u_i$，其它实表同理。上横线是给定 $\mathcal C$ 后的均值。则
$$
        \bar P=\prod_S\cosh p_S,\qquad B\bar P\pm \bar H
                      \quad\text{均随第一色振幅及开边递增}.           \tag{4}
$$
确实对 $i\in S$，$\partial_{u_i}\bar H$ 是 $\partial_i H$ 在 $\sigma_S$ 两端点的半差再取平均。沿该簇自旋从 $-u$ 到 $u$ 插值，(1) 给
$$
  |\partial_{u_i}\bar H|
   \le B p_i p_S\int_{-1}^1\!\cosh(t p_S)\frac{dt}{2}
                                          \prod_{D\ne S}\cosh p_D
   = B \partial_{u_i}\bar P.
$$
这里用 $|p^a_S|\le p_S$，积分对称才将指数换为双曲余弦。合并两个第一色簇 $S,T$ 时取它们的混合半差。两次相同积分给
$$
  |\Delta_{ST}\bar H|\le B\sinh p_S\sinh p_T
                           \prod_{D\ne S,T}\cosh p_D
                         = B\Delta_{ST}\bar P.
$$
这就证明 (4)。按振幅及图的正关联，(2) 中条件均值的协方差绝对值至多为 $BC\operatorname{Cov}(\bar P,\bar Q)$。对 (3) 只须将另一端换成 $(\overline{X_w^2-Y_w^2})/2$，因为加减 $\bar F$ 后仍随第一色振幅及第一色开边增、第二色开边减而递增。

## 按最早的两簇分组

给第一色簇任意全序，$D_S$ 是在 $\sigma_S$ 上取半差，得到不含 $\sigma_S$ 的函数。$E_{<T}'$ 表示平均 $T$ 以前除 $S$ 外的符号。由于两端整体反号偶，按每个非空公共 Walsh 系数的前两枚簇号分组，第一色的条件协方差恰为
$$
      \sum_{S<T} E_\sigma
          [(E_{<T}' D_S D_T H)(D_S D_T J)] .                        \tag{5}
$$
在 (3) 时将 $F$ 预先对第二色符号平均即可。这里特意先取最早的两枚，若枚举所有簇对，对指数会多收高阶项。

给定其余符号，(1) 对两簇插值给
$$
   |D_S D_T H|\le B\sinh p_S\sinh p_T
              \int\exp\left(\sum_{D\ne S,T}p^a_D\sigma_D\right)d\nu(a).
$$
对 $J$ 同用，代入 (5) 并平均。除去 $BC$ 后，每对的上界是
$$
 \sinh p_S\sinh p_T\sinh q_S\sinh q_T
     \prod_{D<T,\ D\ne S}\cosh p_D\cosh q_D
     \prod_{D>T}\cosh(p_D+q_D).
$$
对 $P,Q$ 自身，(5) 中的对应项只把最后一积换成
$$
         \tfrac12\left(\prod_{D>T}\cosh(p_D+q_D)
                        +\prod_{D>T}\cosh(p_D-q_D)\right).
$$
因此至多损失二倍。对 $F$ 用 $|D_S D_T F|\le w_S w_T$，所得上界恰为 $B$ 乘 $P,X_w^2/2$ 的条件协方差。第二色平方与 $P$ 条件独立。加上 (4) 的均值协方差界，两类上盖均非负，得 (2)、(3)。

## 带若干正源的单色测量

以下取三维自由 XY 在 $\beta_\chi$ 的非高斯伸缩协变磁极限，分量二点 $|x-y|^{-q}$，$1<q=2\Delta<2$，无接触。以 $X,Y$ 记两色磁场，$Q_s$ 为最大范数半径 $s$ 的盒。取
$$
       w_j(x)=s^{\Delta-3}\mathbf1_{Q_s(p_j)}(x)
$$
为正窗，$0\le j\le n$，中心均在 $Q_{2d}$，两两间距至少 $c_n d$。$s\ll_n d\ll1$。读 $Q_s(p_0)$ 内的一色有限维报告
$$
    L=X(f),\qquad |f(x)|_{\ell^2}\le b w_0(x),\qquad
    H_0(X)= E_\xi h(L+\xi),
$$
$\xi$ 独立标准高斯，$h$ 任意模至多一的 Borel 偶函数，$b\ge1$。对任意 $I\subseteq\{1,\ldots,n\}$，$g\ge1$，设
$$
       A_j=\frac{\cosh(g X(w_j))}{E\cosh(g X(w_j))},\qquad
       A_I=\prod_{j\in I} A_j,\qquad H=H_0 A_I .
$$
约定 $g^2(s/d)^q\le1$。则 $E A_I\lesssim_n1$，且对任一坐标反射 $\Theta$，面距原点在 $[1/4,4]$ 内，
$$
 \boxed{\begin{aligned}
   \left(E[(H-EH)\Theta(H-EH)]\right)^{1/2}
       &\lesssim_n b^2 (1+g)^2 s^q,\\
   |\operatorname{Cov}(H,\cos\Phi(u))|
       &\lesssim_{n,C} b^2 (1+g)^2 s^q .
 \end{aligned}}                                                     \tag{6}
$$
$u$ 是任意两色权，模至多 $C$，支在 $Q_C$。第一式对任一反射像、平移后的这些块仍成立，只要面距全部块在同一范围且它们都在面之一侧。若 $u,u'$ 满足上述上盖且 $\|u-u'\|_\infty\le C\delta$，$0<\delta\le1$，那么第二式对 $\cos\Phi(u)-\cos\Phi(u')$ 可再乘
$$
                          C_{n,C}\delta(1+|\log s|).                \tag{7}
$$

先在原格上用 (1) 取
$$
                   p=w_0+g\sum_{j\in I}w_j,\qquad
              B=C b^2 \Big/\prod_{j\in I} E\cosh(g X(w_j)).
$$
把磁单位包括在权中。高斯卷积的一、二阶导数算子范数有绝对界，乘积法则给 (1)，$\nu$ 等概率选择各个正源的符号，$p^a$ 只用带号的源，不含 $w_0$。$I$ 为空亦可。先取格距极限时报告系数可用格胞平均在二点均方下逼近，线性指数矩用 Wick 控制。

对 $f,g'\ge0$，写 $G(f,g')=E[X(f)X(g')]$，$Z(f)=E e^{X(f)}$。有
$$
   Z(f+g')\le Z(f)Z(g')e^{G(f,g')},\qquad
   \operatorname{Cov}(\cosh X(f),\cosh X(g'))
        \le Z(f)Z(g')(\cosh G(f,g')-1).                              \tag{8}
$$
确实按[开链抽取](positive.md#只标记两条跨端链)枚举两个指数之间的跨端链，其余全部内部配对，所剩费用至多两端各自的原矩之积。每条链付无削弱图的 $G$，选定 $m$ 条的计数在 Taylor 展开后为 $1/m!$。双曲余弦只取偶 $m$。去掉所有跨端链即控制协方差的上界。归一化后 $E A_I$ 和 $Z(p)/\prod_{j\in I}Z(g w_j)$ 由 (8) 均有统一上界，因为 $G(w_i,w_j)\lesssim_n(s/d)^q$ 于 $i\ne j$，$G(w_0,w_0)\lesssim1$。

用 $G(p,\Theta p)\lesssim_n (1+g)^2 s^q$，由 (2)、(8) 取平方根即得 (6) 第一式。第二式用 (3)，其中
$$
    E[\cosh X(p)(X_w^2-Y_w^2)]\lesssim Z(p)G(p,w)^2,
                     \qquad w=C\mathbf1_{Q_C}.
$$
只需将 $X_w^2-Y_w^2$ 写成同号荷的实部，两条腿必须都跨端。$G(p,w)\lesssim_{n,C}(1+g)s^\Delta$。这证得 (6)。

为得 (7)，对 $\delta^{-1}(u-u')$ 作[实区间多项式插值](pair.md#光滑探针的刚性平移差)。只需说明复盘上的先验界仍是常数。事实上 $|H|\le A_I$，模上界可用 $A_I$ 乘一枚固定两色实指数。按实配对展开，该均值至多用 $p$ 和固定非负窗的同色指数代替，再除以各正源配分。由 (8) 和 $g s^\Delta\le1$ 即可。取 Taylor 次数 $C_{n,C}(1+|\log s|)$ 便足够。这里未对 $H$ 自身使用二阶矩的一致上界。
