# 物理树的任意多点势与沿边不增的计数

**研究推导，待复核。** 本页的树是实际相互作用图。用一个非负整数传递衰减，另外两项传递带号的磁源及其二次修正。由这份精确递推，得到[软势和硬删除](../fock/leaf.md#两种全图命题等价)中的线性残差下界，常数统一但小于一。第一个结论是下面的矩阵界。第二个结论是[计数递推](#递推)本身，不含常数损失。

## 一致下界

有限树上取零场铁磁单位球面模型，$N\ge3$，$\alpha=N/2$，每条无向边 $e$ 的耦合 $J_e\ge0$。用普通桥的[实际时间](../../traceaxis/active.md#普通链的绝对时间) $T_i$，令
$$
    V_{ij}=\alpha^{-1}\mathbb E(s_i\cdot s_j),\qquad
    V_t(i,j)=\int e^{-\sum_l t_lT_l}\,d\mu_{ij},\qquad
    d=1-\frac1{2\alpha}.
$$
这里 $\mu_{ij}$ 总质量为 $V_{ij}$。对所有 $t_i\ge0$ 有
$$
   \boxed{\qquad
     V_t\succeq d\big(9V^{-1}+3\operatorname{diag}t\big)^{-1}.
     \qquad}                                                        \tag{1}
$$
特别地，给任何集合 $S$ 无穷剂量，其余点不加势，得到
$$
       V^S\succeq \frac d9
          \left(V-V_{\cdot S}V_{SS}^{-1}V_{S\cdot}\right).
$$
证明中可逐点取无穷剂量极限，因为桥的每次实际停留都严格正，且逆阵极限为 Schur 补。(1) 没有解决去掉常数损失的比较。

## 递推

根任取。先给一条子至父的边定义系数，令 $a=J_e/2$，
$$
  F_\gamma(u)=\sum_{l\ge0}\frac{u^l}{l!(\gamma)_l},\qquad
  d_j=\frac{F_{\alpha+j}(a^2)}{(\alpha)_j F_\alpha(a^2)},\qquad
  b_j=\frac{a d_{j+1}}{d_j}.
$$
$(\gamma)_l$ 是升阶乘。$b_j$ 是 $N+2j$ 维孤立单点在强度 $2a$ 下的轴向均值，特别地 $b=b_0$ 是该边的两端点积均值。这里 $b_j$ 随 $j$ 不增。令 $u$ 为该轴坐标，增加两维是在 $u$ 的律中多乘 $1-u^2$。给定 $|u|$ 时均值为 $|u|\tanh(2a|u|)$，由反向单调即得。

给定任意实测试 $f$，从叶向根传递四元组 $(n,\xi,\zeta,B)$。在各点独立初始化为
$$
      n\sim\operatorname{Poisson}(t_i),\quad \xi=f_i,\quad
                       \zeta=B=0 .
$$
在一点，把本点初值和各子边传来的四元组**逐项相加**。沿父边向上送时，给定合计值，按下式抽 $0\le k\le n$，各边用独立新随机数，
$$
    p_{nk}=\binom nk(\alpha+k)_{n-k}\,a^{2k}d_{n+k}.                 \tag{2}
$$
令 $j=n+k$。发出的四元组是
$$
 \begin{aligned}
    n'&=k,\qquad \xi'=b_j\xi,\\
    \zeta'&=b_j b_{j+1}\zeta+b_j(b_j-b_{j+1})\xi^2,\\
    B'&=B+g_n(\xi^2-\zeta),\qquad
    g_n=\int_0^1 y^{\alpha+n-1}
                   \frac{F_\alpha(a^2y)}{F_\alpha(a^2)}\,dy .
 \end{aligned}                                                       \tag{3}
$$
特别地 $\zeta\ge0$。到根 $o$ 后只作逐项相加。精确公式为
$$
         \boxed{\qquad
       V_t(f,f)=\mathbb E\left[B_o+
                     \frac{\xi_o^2-\zeta_o}{\alpha+n_o}\right].
          \qquad}                                                    \tag{4}
$$
这些式子对零边用极限，亦可事先断开。下文用 $\mathbb E_n$ 表只对 (2) 的 $k$ 平均。

## 从实际时间消去一条边

用 $D(s)=\operatorname{diag}s-J/2$。按[绝对时间的 Laplace 变换](../onset/slot.md#一套高斯槽同时读两份二点)，取每点平方半径为一，即把
$$
       \det D(s)^{-\alpha}
       \left[1,\quad f^\top(D(s)+\operatorname{diag}t)^{-1} f\right]
$$
分别逆变换到全一列，第二个值除以第一个就是 $V_t(f,f)$。也可直接将行列式负幂看成实高斯配分，逆阵按步展开，每次到访把 $s_i+t_i$ 的负一次幂还原为带势的实际停留。以下先作真空的叶消元，再在同一套变量下消去开路。

对于子边强度一半 $a$，设消到当前点时真空的有效对角为 $s$，开路的为 $s+\lambda$，开路的有效右端为 $X$。该点本地只加 $t_i,f_i$，各孩子的传入量相加。真空中向父点扣去 $a^2/s$，对应开路扣去 $a^2/(s+\lambda)$。故给父点新增的两项、以及已经结算的二次项依次为
$$
       \lambda'=a^2\left(\frac1s-\frac1{s+\lambda}\right),\quad
       X'=\frac{aX}{s+\lambda},\quad \frac{X^2}{s+\lambda}.
$$
因为真实半径为一，真空的父点变量平移给 $e^{a^2/s}$。所以本点统一的逆变换权为
$$
        \frac{\Gamma(\alpha)}{F_\alpha(a^2)}\,
              s^{-\alpha} e^{a^2/s} .
$$
这里总是将 $s$ 逆变换到一，所列常数正好使真空值为一。

以上平移可在逆变换的竖直线上作，所有实部先取充分大。依次作三角变量代换，实部仅有有界移动，各点有效对角及开路有效对角都远离零。行列式因子消元后按各变量为 $O((1+|\operatorname{Im}s|)^{-\alpha})$，$\alpha>1$，故所需移动及逐点积分合法。下一步中只需在 $S\in[0,1]$ 读取未消部分的 $e^{-S\lambda}$。确实 $(s+\lambda)^{-\ell}$ 对 $\ell\ge1$ 在半径 $S$ 的逆变换为 $S^{\ell-1}e^{-S\lambda}/(\ell-1)!$，$\ell=0$ 时为原点单位质量。与其它因子卷积只读此区间。

因此只要表示三份函数
$$
 \left[e^{-S\lambda}(1,\ X,\ X^2)\right]
       =\mathbb E (1-S)^n (1,\ \xi,\ \xi^2-\zeta),\qquad 0\le S\le1 ,\tag{5}
$$
左边的方括号是此前消元的归一逆变换。各分支独立时直接相乘和展开平方，即是前述逐项相加。初值由 Poisson 母函数给出。

对 (5) 中每个 $(1-S)^n$，处理含 $\lambda$ 的因子时可把 $\lambda$ 换成 $u$，乘 $e^u$ 后取 $n![u^n]$。因这会将 $e^{-Su}$ 变成 $(1-S)^n$，按刚才的卷积说明，这个替换对所用的所有逆变换都成立。给父端变量 $T$ 置 $y=1-T$，读 $e^{-T\lambda'}(X')^m$，$m=0,1,2$。去掉 $X^m$ 本身，逆变换中再作 $s\mapsto s-u$，指数密度给出的 $e^{-u}$ 抵去 $e^u$。余下应取系数的部分是
$$
       (s-u)^{-\alpha}
           \exp\left(\frac{a^2 y}{s-u}+\frac{a^2(1-y)}s\right)
                          \left(\frac a s\right)^m .
$$
提取 $n![u^n]$ 得
$$
       \sum_{k=0}^n \binom nk(\alpha+k)_{n-k}a^{2k+m} y^k
                       s^{-\alpha-n-k-m} e^{a^2/s}.
$$
还原到一并乘前述归一常数，$y^k$ 的系数恰为 $p_{nk}\,a^m d_{n+k+m}/d_{n+k}$。这就给出 (2) 和 (3) 的前三项。取 $m=0,y=1$ 即知 $\sum_k p_{nk}=1$。已经结算的二次项用 $(s+\lambda)^{-1}$ 卷积，得到的正是 $g_n$。在根不再加 $e^{a^2/s}$，同样的卷积给 $1/(\alpha+n)$。由此完成 (4)。

上述展开可先对固定 $n$ 使用。$0\le b_j\le1$，每次合并只取有限和，$g_n\le1/\alpha$。故固定图和 $f$ 时 $\xi,\zeta,B$ 都由有限常数控制，(5) 的求和可用绝对收敛。卷积中的指数级数在紧时间区间也绝对收敛。

## 二次项的非负分解

对一条正边，记 $h=g_0=b/a$。用以下三个恒等式，
$$
 \begin{aligned}
   \mathbb E_n b_{n+k}&=a g_n,\qquad
   \mathbb E_n k=a^2(h-g_n),\\
   g_n+\mathbb E_n\frac{b_{n+k} b_{n+k+1}}{\alpha+k}
                                      &=\frac1{\alpha+n}.            \tag{6}
 \end{aligned}
$$
前两个只须对上一节 $T=0$ 的式子分别读 $X'$ 与 $\lambda'$。其中 $1/(s+\lambda)$ 产生 $g_n$，$1/s$ 产生 $g_0$。最后一个恒等式可将相邻父点取无剂量、无测试的叶，比较先消哪端。具体地，子点给测试一、剂量 $u$，对答案先乘 $e^u$ 再取 $n![u^n]$，即使用 $(1-S)^n$。先消父叶时，它对真空和开路的 Schur 补完全相同，平移后只剩孤立子点，值为 $1/(\alpha+n)$。先消子点则 (3)、(4) 给左侧。

在递推中改记
$$
       \widetilde B=B-\frac{\zeta}{\alpha+n}.
$$
在一点合并时，有 $\widetilde B_{\rm 合}\ge\sum\widetilde B$，因为 $\zeta$ 非负而分母增加。沿边的条件增量由 (6) 化为
$$
    \mathbb E_n\widetilde B'-\widetilde B=
       L_n\xi^2,\qquad
    L_n=g_n-\mathbb E_n
               \frac{b_{n+k}(b_{n+k}-b_{n+k+1})}{\alpha+k}
                                      \ \ge\ d\, g_n .              \tag{7}
$$
验证末式。$b_j$ 满足
$$
       1=b_j b_{j+1}+(\alpha+j)b_j/a,\qquad
       1-b_j^2-(\alpha+j-\tfrac12)b_j/a\ge0 .
$$
第一式由级数递推，第二式是单点纵向方差非负。相减给 $b_j(b_j-b_{j+1})\le b_j/(2a)$，代入 (6) 第一式即可。于是 (4) 给出
$$
       V_t(f,f)\ \ge\
          d\sum_{i\ne o}\mathbb E[g_{n_i}\xi_i^2]
                    +\mathbb E\frac{\xi_o^2}{\alpha+n_o}.           \tag{8}
$$
其中 $n_i,\xi_i$ 是点 $i$ 合并完、尚未向父点转移的数，$g$ 用其父边。

## 边上的三个数

仍固定一条正边。对 $n\ge1$ 置
$$
          z=n h,\qquad \varepsilon=1-g_n/h .
$$
下面证明
$$
    0\le\varepsilon<1,\qquad
    z\varepsilon\le2(z-\varepsilon),\qquad
    \frac{\varepsilon}{1-\varepsilon}-z\le z-\varepsilon .          \tag{9}
$$
第一式显然。先取 $n=1$，由 (2)、(6)，$\varepsilon/h=b_1/b$。我们用
$$
                 b_1/b\le1-h/2.                                    \tag{10}
$$
由 $1=bb_1+\alpha b/a$，这等价于
$U=\alpha b-b^3/2-a(1-b^2)\ge0$。在 $a=0$ 附近由级数
$U=(\alpha-1)a^3/[2\alpha^3(\alpha+1)]+O(a^5)$。
由纵向方差公式
$ab'(a)=2a(1-b^2)-(2\alpha-1)b$。在 $U=0$ 时有 $ab'(a)=b(1-b^2)$，从而
$$
         a U'=b\big[(\alpha-1)b^2+b^4/2\big]>0 .
$$
故不会首次接触零，得到 (10)。

将 (3) 中 $F_\alpha$ 展开，得 $g_n=\mathbb E[1/(\alpha+n+M)]$，其中
$\Pr(M=l)=a^{2l}/[l!(\alpha)_l F_\alpha(a^2)]$。写 $Y=1/[h(\alpha+M)]$，则 $\mathbb E Y=1$。在以 $Y$ 改权的概率 $\nu$ 下，
$$
      p_z=\varepsilon/z=\mathbb E_\nu\frac{Y}{1+zY}.
$$
由函数 $x/(1+(z-h)x)$ 的凹性，$z\ge h$ 时
$$
            p_z\le \frac{p_h}{1+(z-h)p_h}.
$$
特别地 $p_z\le p_h$，且 $p_z/(1-zp_z)\le p_h/(1-hp_h)$。由 (10)，$p_h\le1-h/2$。所以
$$
    \frac1{p_z}\ge1+\frac h2+z-h\ge1+z/2,\qquad
    p_z+\frac{p_z}{1-zp_z}
         \le 1-\frac h2+\frac{1-h/2}{1-h+h^2/2}\le2 .
$$
这正是 (9) 后两式。

## 二次费用相消

对实数 $x,y$ 有
$$
   \frac{(x-a g_n y)^2}{g_n}\le
        9\frac{(x-b y)^2}{h}+3\big(n x^2-(\mathbb E_n k)y^2\big).
                                                                        \tag{11}
$$
$n=0$ 时显然。其余情形用 (6)，右减左乘 $h$，对 $(x,b y)$ 的矩阵为
$$
          \begin{pmatrix}
             8+2z-\delta&-8\\ -8&8-2\varepsilon
          \end{pmatrix},
       \qquad \delta=\frac{\varepsilon}{1-\varepsilon}-z .
$$
由 (9)，$2z-\delta\ge z+\varepsilon$，故行列式至少为
$8(z-\varepsilon)-2\varepsilon(z+\varepsilon)\ge0$。

现在给每个点一个任意实数 $x_i$。记父点为 $p(i)$，边参数仍略去下标。由 $\mathbb E_n b_{n+k}=a g_n$ 和 (3) 各点合并，
$$
       \sum_i x_i f_i
          =\mathbb E\left[x_o\xi_o+
                 \sum_{i\ne o}(x_i-a g_{n_i} x_{p(i)})\xi_i\right].
$$
以 (8) 对每项配方，再用 (11)。所有 $n_i x_i^2$ 与送到父点的计数费按 (2) 对消，
$$
 \sum_{i\ne o}\mathbb E[n_i x_i^2-k_i x_{p(i)}^2]
                  =\sum_i t_i x_i^2-(\mathbb E n_o)x_o^2 .
$$
得到
$$
     2\sum_i f_i x_i-V_t(f,f)
      \le \frac{9}d\left[\alpha x_o^2+
               \sum_{i\ne o}\frac{(x_i-bx_{p(i)})^2}h\right]
                         +\frac3d\sum_i t_i x_i^2 .
$$
这里根的费用 $(\alpha+\mathbb E n_o)x_o^2$ 已由右侧吸收。由[单点纵横比较](../fock/two.md#第一份报告的逆响应)，单点纵向方差至多为横向方差 $b/(2a)$，有 $(1-b^2)/\alpha\le h$。树上点积二点就是沿唯一路径乘各条边的 $b$，故将方括号内的 $h$ 换成 $(1-b^2)/\alpha$ 后恰为 $x^\top V^{-1}x$。例如用初始方差 $1/\alpha$、逐边回归系数 $b$、独立增量方差 $(1-b^2)/\alpha$ 的实高斯树即可核对。最后对 $x$ 取上确界得到 (1)。

证明中的主要损失在 (11)。若把边传递后的 $\xi'$ 只用其条件均值代替，再对每个固定 $n$ 单独做配方，就没有利用各支计数的随机性和 (7) 中的余量。保留全部 (3) 才有可能借助这些项恢复常数。
