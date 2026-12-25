# 不交分色留下的自由度

**限制说明，待复核。** 单看[单段投影](../arrival/first.md)、[两段投影](../arrival/second.md)和[异色投影](walsh.md)，无法判定一份 $X$ 底块和一份 $Y$ 底块所见的编号集是否常有相同编号。下面构造两族非负系数。给定全部布朗轨迹后，两族对**每一份不交分色**都给出完全相同的交量。可是对于至少两个共同编号的系数和，一族消失，另一族有严格正极限。因此即使把共同单编号排除，在分色以外仍需要关于底表的输入。

这里只构造空间系数，没有构造格点开边、平移场或满足全部约束的磁块。这不说明球面模型中两个答案都能实现。

## 单轴系数

沿用[极点的窗和参考桥](../arrival/first.md#窗与段)。固定 $D>0$，取 $n\to\infty$，$\delta=D/(2n+D)$。令 $L_i$ 为 $n$ 份独立布朗占用，$p=G*f$。取 $\ell\downarrow0$ 且 $n\ell\to\infty$。对空间点 $y$ 记

$$
      a_i=\frac{(\eta_\ell*L_i)(y)}{n p(y)^2},\qquad
      A=\sum_i a_i,\qquad
      \pi_i(z)=1-\exp(-za_i),\qquad
      \nu(dz)=\frac{dz}{2\sqrt\pi\,z^{3/2}}\quad(z>0).
$$

由[一、二次占用密度](../arrival/second.md#结论)，在任意紧区上一致有
$$
    \mathbb E A\to1,\qquad
    \mathbb E\sum_i a_i^2\le\frac{C}{n\ell},\qquad
    \mathbb E|A-1|^2\to0 .
$$
在给定轨迹、$y,z$ 后，使每个编号 $i$ 以概率 $\pi_i(z)$ 独立加入集合 $K$。以下 $\Pr_{z}$ 和 $\Pr_{z,w}$ 均给定轨迹与位置，不把两者平均掉。单轴每个非空集合 $B$ 取系数

$$
       \mu_B(h)=\sqrt D\int h(y)p(y)
                  \int\Pr_z(K=B)\,\nu(dz)\,dy .
$$
于是给任意 $S$，
$$
       \sum_{B:\,B\cap S\ne\varnothing}\mu_B(h)
           =\sqrt D\int h(y)p(y)\sqrt{\sum_{i\in S}a_i}\,dy .
                                                                    \tag{1}
$$
这用了 $\int(1-e^{-az})\,\nu(dz)=\sqrt a$。特别对独立概率 $s$ 的入选表，接入量趋于 $\sqrt{Ds}\int hp$。

取 $q=1,2$，$I$ 为 $q$ 枚不同编号组成的集合。以 $|B|-q$ 为次数，$B\supset I$ 的系数在 $y$ 处除掉公共权以后的母函数为
$$
       M_I(x)=\int\prod_{i\in I}\pi_i(z)
                     \prod_{k\notin I}(1-(1-x)\pi_k(z))\,\nu(dz).
$$

对 $|x|\le r<1$ 一致有
$$
    \mathbb E\sup_{|x|\le r}\sum_{|I|=q}
       \left|M_I(x)-
        \frac{\Gamma(q-1/2)}{2\sqrt\pi}(1-x)^{1/2-q}
                           \prod_{i\in I}a_i\right|\to0 .            \tag{2}
$$
事实上固定 $z$，有 $\sum_i|\pi_i-za_i|\le z^2\sum_i a_i^2/2\to0$ 于一次平均，最大 $\pi_i$ 趋零。故其余编号的乘积统一趋于 $e^{-(1-x)z}$，而保留的 $q$ 项相乘后可在总和中换成 $z^q\prod_{i\in I}a_i$。这一步在概率下成立，而且有一致可积的上界 $C_z A^q$。在 $z$ 的积分中，换前所有项模的和由
$$
       C_r\Big(\sum_i\pi_i\Big)^q e^{-(1-r)\sum_i\pi_i}
                 \le C'_r\min(1,(z A)^q)
$$
上控。换后也可用 $C_r z^q A^q e^{-(1-r)z}$。取期望后两端均可积，即得 (2)。

取固定次数，并乘回空间权。对 $q=1$，系数 $[x^{k-1}]$ 的主项为
$\sqrt D\,\beta_k L_i(h/p)/(2n)$。对 $q=2$，系数 $[x^{k-2}]$ 的主项为
$\sqrt D\,c'_k J_{ij}(h/p^3)/(4n^2)$。
这里用一次占用的平滑逼近和两份占用的均方相交局部时极限，分别乘 $1/n,1/n^2$ 后对编号求和仍有一次平均趋零的误差。因 $\delta\sim D/(2n)$，两式正是上述两页的主项。$q=1$ 再除以 $k$ 对所有编号求和，得到所见编号数的同一极限律。

## 同一编号在两轴的联合选择

对给定 $y,z,w$，每个编号 $i$ 的两枚指示
$$
                (\mathbf1_{i\in K},\mathbf1_{i\in L'})
$$
边际概率各为 $\pi_i(z),\pi_i(w)$。编号之间独立。同一编号的两枚指示暂取任意耦合。令
$$
      b(B,C;u)=D\int u(y)p(y)^2
                \iint\Pr_{z,w}(K=B,L'=C)\,\nu(dz)\nu(dw)\,dy
$$
用于两份非空集合。若同一编号在原点附近共用一份均匀数，个别共同单编号系数可能无穷，以下两种具体选择在原点附近均为独立耦合，不发生此事。

给定互不相交的 $S,T$，两份接入事件涉及不同编号，故有精确等式
$$
 \begin{aligned}
 &\sum_{B\cap S\ne\varnothing,\ C\cap T\ne\varnothing}b(B,C;u)\\
 &\hspace{20mm}=D\int u(y)p(y)^2
                  \sqrt{\sum_{i\in S}a_i}\sqrt{\sum_{j\in T}a_j}\,dy .
 \end{aligned}                                                       \tag{3}
$$

这个等式对依赖全部轨迹才选定的 $S,T$ 也成立。对分色概率 $s,t>0,\ s+t<1$，独立分色再平均，(3) 趋于 $D\sqrt{st}\int up^2$。进一步，对 $i\ne j$ 的[异色投影](walsh.md#有序的两枚编号)，将两枚编号各作一次差，在 $y$ 处除掉公共权以后得到
$$
  \iint\pi_i(z)\pi_j(w)
       \prod_{k\ne i,j}(1-s\pi_k(z)-t\pi_k(w))\,\nu(dz)\nu(dw).
$$
这里对第 $k$ 枚先分色，故从一减去的是两项的和，绝无两轴共同进入的概率。类似 (2)，在对所有 $i\ne j$ 求和的一次平均误差下，主项为 $a_i a_j/(4\sqrt{st})$。固定 $z,w$ 的论证相同，积分尾界用
$$
             C_{s,t}\min(1,zA)\min(1,wA).
$$
乘回空间权，主项为 $D J_{ij}(u/p^2)/(4n^2\sqrt{st})$，即[异色投影 (1)](walsh.md#有序的两枚编号)。

## 两种耦合

第一种使全部两轴指示相互独立。第二种只在 $1\le z,w\le2$ 的正方形内改用每个编号一份共同均匀数，在其外仍独立。两种情况下，除上述正方形外，两份集合均非空的概率都至多
$\min(1,zA)\min(1,wA)$，故全部非负系数和的一次平均局部有界。

第一种在固定 $z,w$ 处有
$$
       \Pr_{z,w}(K\cap L'\ne\varnothing)\le zw\sum_i a_i^2 .
$$
所以有共同编号的 $b$ 之和趋零。第二种在正方形内，交集的编号数为一组独立 Bernoulli 之和，参数为 $\pi_i(\min(z,w))$，最大参数趋零，总和趋于 $\min(z,w)$。故
$$
 \begin{aligned}
    \sum_{|B\cap C|\ge2}b(B,C;u)
      &\ \longrightarrow\
      D\int u(y)p(y)^2\,dy\\
      &\qquad{}\cdot\int_1^2\!\int_1^2
                  [1-(1+d)e^{-d}]\,\nu(dz)\nu(dw),\qquad d=\min(z,w).
 \end{aligned}
$$
两个结论均为一次平均收敛。后一极限对非零非负 $u$ 严格为正。若须另给一份[直接访问的共同单编号下界](solo.md#直接访问对异色交量的贡献)，还可给两族加上相同的任意非负 $b(\{i\},\{i\};u)$，这对 (3) 及投影毫无影响。
