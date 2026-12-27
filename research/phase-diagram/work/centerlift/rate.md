# 单圈熵速率的二阶式和双圈正余项

**研究推导，待复核。** 接[三层嵌套的熵收缩](channel.md)。单圈熵的产生速率如果不能太快下降，在读完正交表后还会留下一定比例的熵。这次只出现普通条件圈律的两圈核和一个定号的余项。另证实际自由柱输入中任意大的单圈相对响应必消耗相应的总时间。下述速率界还缺大响应部分。

## 读完正交表后再读一小段

取[指定输入](channel.md#短柱上的一次更新) $dR=f\,dQ$，$Q$ 是短自由柱的普通律，在圈表上 $f$ 读末段标记的总占用 $X$。沿用该文的 $\alpha,p,a=\alpha-t,r,F_a(r)$，把观察延长至
$$
                   T=p+1/4,\quad 0\le t\le T .
$$
即 $a\ge7/4$ 且 $a-p\ge1/4$，所以末段长 $p$ 的标记仍未被揭示。写
$$
       \nu(d\gamma)=\lambda_{a,r}(d\gamma)/a,\qquad
        b_y=F_a(r-y)/F_a(r),\quad u_y=b_y-1,\qquad
        b_{yz}=F_a(r-y-z)/F_a(r).
$$
这里 $y=y(\gamma),z=y(\gamma')$ 为两枚圈的占用。记
$$
      c_{yz}=\frac{Z_a(r-y-z)Z_a(r)}{Z_a(r-y)Z_a(r-z)} .
$$
约定 $r-y-z$ 不全正时 $c_{yz}=0$，含 $b_{yz}$ 的项直接取零。以下 $E_R$ 包括按 $R$ 取已经揭示的资料，$\Psi(x)=x\log x-x+1$。置
$$
  I(t)=E_R\int\Psi(b_y)\,d\nu,\qquad
  \mathcal Q(t)=E_R\iint(c_{yz}-1)u_y u_z\,d\nu\,d\nu .
$$
则 $I$ 有绝对连续版本，且
$$
 \boxed{\quad
     I'(t)+\mathcal Q(t)= E_R\iint c_{yz} b_y b_z
          \Psi\left(\frac{b_{yz}}{b_y b_z}\right)d\nu\,d\nu\ge0 .
            \quad}                                                  \tag{1}
$$
单圈的初始比较只涉及未作 $f$ 倾斜的条件圈律，$c-1$ 就是[指定一圈的核 (2)](../manyaxis/palm.md#指定一圈的核)。右边的熵余项为被指定两圈后，$f$ 条件均值相对于两次分开指定的非乘性。

由[单圈熵公式 (3)](channel.md#单圈的相对熵)，$I(t)$ 是截至 $t$ 的已读资料的相对熵导数。若有非负可积 $B,D$，一致于所用全部内带，使
$$
       I'\ge -B I-D,\qquad H=\int_0^T B,\quad
       e^H=o(\sqrt{\log L}),\qquad
                   \int_0^T D=o(e^{-H} L\log L),
                                                                    \tag{2}
$$
则普通自由盒定心所需的[单向熵收缩](channel.md#定心所需的下降量)成立。只须证明 $\mathcal Q\le B I+D$，也可保留 (1) 的正余项。确实当 $0\le s\le p<t\le T$，
$$
               I(s)\le e^H\left(I(t)+\int_0^T D\right).
$$
先对 $t$ 平均再对 $s$ 积分。用 $D_{I^+}$ 表输入熵，$A=D_{I^+}-\int_0^p I$，得
$$
     D_{I^+}\le (1+4p e^H)A+p e^H\int_0^T D .
$$
这里用 $\int_p^T I\le A$，这就是观测区间多留 $1/4$ 的用处。$A$ 至多为仅读正交表后损失的相对熵，故得到所需结论。以上不要求原图在非整数维可定义自旋律，只使用[连续强度的圈律](../manyaxis/thin.md#一族连续参数的条件律)。

## 两种未来强度的鞅

取时刻 $T$ 之后、末段长 $p$ 之前的一小段尚未读出的区间。给定已有资料，这段内任一圈测试的和的条件期望除以区间长度，在 $Q,R$ 下分别是
$$
                        \int g\,d\nu,\qquad \int g b\,d\nu .
$$
后一式由先指定一圈给 $F_a(r-y)$ 得到。因而两张强度各自在相应概率下是测度值鞅。每当观察增加一枚占用 $z$ 的圈，在 $Q$ 下的强度及在 $R$ 下的强度发生以下更新，
$$
            d\nu\longmapsto c_{yz}d\nu,\qquad
            b_y\,d\nu\longmapsto c_{yz}\frac{b_{yz}}{b_z}\,d\nu .
                                                                    \tag{3}
$$
后一式可先在 $c_{yz}>0$ 使用。到达圈的预测强度分别是 $d\nu(z)$ 和 $b_z d\nu(z)$，用 $z$ 作积分变量时仍指相应的单圈测度。

具体以 $\Lambda$ 为参考，把 (3) 中两种密度记为 $v,w$。在 $R$ 下，$w$ 是鞅，而 $v$ 因改变到达强度，漂移为
$$
                       v\int(c_{yz}-1)u_z\,d\nu(z).
$$
这个式子也可由 $M_t=E_Q[f\mid\mathcal F_t]$ 的跳跃为 $M_{t-}u_z$，对 $v M_t$ 作乘积公式得到。对 $v\Psi(w/v)$ 求导，命中 $v$ 的斜率为 $1-b_y=-u_y$。按 $\Lambda$ 积分后上述漂移给 $-\mathcal Q$。在任意一次跳跃中，凸函数减去一阶项后的余项为
$$
         v_{\rm new}\,b_y\,\Psi\left(
                           \frac{w_{\rm new}/v_{\rm new}}{b_y}\right).
$$
两种新密度皆为零时余项为零。乘 $R$ 下的预测到达强度并用 (3) 即得 (1)。

说明可以取逐圈密度的细节。固定图上先将被测圈限制在总时间至少 $\xi>0$ 且 $y_i\le1$。此处 $\Lambda$ 有限；按总时间有上界及带指数截断的普通圈测度有限即可。对几乎处处的 $\gamma$，由上述未来强度条件期望和有理时刻鞅关系，$v,w$ 取右连续版本后是有界鞅。这里 $0\le v\le1$ 由 $a>1$ 和 $Z_a$ 的展开；$w/v$ 在正处有依赖有限图的上下界。密度的路径有有限变差。确实在 $v$ 中，
$$
    \frac{Z_a(r-y)}{Z_a(r)}
     =\prod_i(1-y_i/r_i)_+^{a-1}
                   \frac{\widehat Z_a(r-y)}{\widehat Z_a(r)},
     \qquad
         \widehat Z_a(r)=Z_a(r)\prod_i\Gamma(a)r_i^{1-a}.
$$
一旦某个 $r_i\le y_i$，该密度保持零。此前每个 $1-y_i/r_i$ 随时间不增，指数 $a-1$ 也不增且至少 $3/4$，由此每个因子总变差有限，关于指数的偏导一致有界。固定有限图的 $\widehat Z_a$ 在非负闭方盒上光滑且不小于一。$F_a$ 的积分先作 $x_i=r_i u_i$，再用 $\widehat Z_p,\widehat Z_{a-p}$ 及每点 Beta 权。参数在正紧区间上，$f$ 是实际有限图的光滑正函数，故 $F_a$ 亦有有界的一阶时间和空间导数。于是两份密度沿纯跳有限变差的 $r$ 和确定性时间变化都无连续鞅部分。可先将 $v,w$ 同加小正数后作跳跃公式，再送正数到零；两份密度同时为零处，之后两者都不再变化。

最后在固定图上送 $\xi$ 至零。由上述光滑性和 $F_a$ 的正下界，$|u_y|\le C\sum_i y_i$，$|b_{yz}/(b_y b_z)-1|\le C(\sum_i y_i)(\sum_i z_i)$，第二式用 $\log F_a$ 的混合二阶导数有界，均只在有定义处使用。每张余表上 $\int y_i\,d\nu=r_i/a$，且 $\iint c_{yz}y_i z_j\,d\nu(y)d\nu(z)\le r_i r_j/a^2$，由指定两枚不同圈即得。故上式各漂移的绝对值有可积上界，跳余项也可直接用非负性。将 (1) 先读为任意时间区间上的积分式，即得绝对连续性。

## 大响应必须占用长时间

对实际短柱和长柱、$f$ 及全部余表，有只依赖 $\beta,N$ 的 $C$ 一致给出
$$
                 \boxed{\quad \log b_y\le C\sum_i y_i .\quad}        \tag{4}
$$
证明只需要单侧导数。先有 $|\partial_i\log f|\le C$。固定所读坐标之外的自旋与其它点，点 $i$ 两块的方向在长度给定后各受总模长至多 $6\beta$ 的场，单点项为球面均值 $Z_{\rm site}(\sqrt{x_i}H)$ 或 $Z_{\rm site}(\sqrt{1-x_i}H')$。场导数在零处消失，二阶对数导数有固定上界，故两项对 $x_i$ 的对数导数有界。两图的球面投影先验相同，积分后取比即得。

对 $a\ge7/4$，$\partial_i\log\widehat Z_a(r)\le C$ 也一致成立。按[任意实强度的逐边次数](../manyaxis/branch.md#任意实参数的入射次数)，分出一个长 $1/2$ 的标记区间，占用为 $x$。其内部为符号图，给定其它符号时本点的符号均值绝对值至多 $6\beta\sqrt{x_i}$，所以
$$
    E_{a,r} n_{ij}=2a J_{ij} E\big[\sqrt{x_i x_j}
                                     \langle\sigma_i\sigma_j\rangle_x\big]
                     \le 6\beta J_{ij}r_i .
$$
其中 $E x_i=r_i/(2a)$。把本点所有入射次数的期望相加再除以 $2r_i$ 即得导数上界。对 $F_a$ 上述 $x_i=r_i u_i$ 的积分，分子中的 $\widehat Z_p,\widehat Z_{a-p}$ 两因子均随各半径非降，非整数参数也由正系数级数得出。故 $\partial_i\log F_a\ge-C$，逐点积分证明 (4)。特别这一步在 $a-p<1/2$ 时不要求给该小参数的入射次数作上界。

## 与单圈上谱的距离

若仅有[单圈上谱](../manyaxis/flow.md#结论) $\chi(a,r)\le K$，由[指定圈的核](../manyaxis/palm.md#指定一圈的核)给
$$
          \mathcal Q(t)\le
                E_R\,\frac{K-1}{a}\int u_y^2\,d\nu(y).
$$
若 $K\ge1$，在 $b_y\le M$ 的位置 $u_y^2\le 2\max(M,1)\Psi(b_y)$。例如 $K$ 一致有界且 $M>1$ 固定时，只要再得
$$
       \int_0^T E_R\int_{\sum_i y_i>(\log M)/C}
                             u_y^2\,d\nu(y)\,dt=o(L\log L)
$$
便可用 (2)，此处 $C$ 取 (4) 的常数。实际更弱的需求是只在 $b_y>M$ 上作此估计。无需为了小响应控制任意长圈的全体质量。仍缺一般图上的单圈上谱以及这部分的控制，也可直接从 (1) 检验带双圈余项的差。
