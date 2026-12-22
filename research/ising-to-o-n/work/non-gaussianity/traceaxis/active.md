# 任意分量的活动端比较与带荷时间切口

**研究推导，待复核。** 任意有限图、零场、$J_{ij}\ge0$、单位球面 $O(N)$，整数 $N\ge2$。边上取 $p_i p_jJ_{ij}$，$p_i=\sqrt{q_i}$，$q_i\ge0$。每枚外腿另乘所在点半径。记 $z_i=p_i(s_i^1+\mathrm i s_i^2)$，以及
$$
    F_{ij}=\langle z_i\bar z_j\rangle,\qquad
    U_x(i,j)=\langle z_i z_j\bar z_x^{\,2}\rangle,\qquad
    a_i=F_{xi},\qquad B_{ij}=U_x(i,j)/2 .
$$
格点下标可按非负窗线性延拓。$F_{ii}=2q_i/N$。异号同点也保留两枚标签。下文的 $B$ 是实际时间的一访，不要求整个球面模型的键能正关联。

## 一访的矩阵

有
$$
                    \boxed{\qquad aa^{\mathsf T}-B\succeq0 .\qquad} \tag{1}
$$
确实在[单侧荷源的对数凹性 (1)](../../phase-diagram/charge.md)中取固定负源 $\bar z_x$。即在
$$
               L(v)=\left\langle \exp(\bar z_x+\sum_i v_i z_i)
                                                   \right\rangle
$$
的 $v=0$ 处，总荷筛选给 $L=1,\ \partial_i L=a_i,\ \partial_i\partial_j L=B_{ij}$。对数 Hessian 非正即得 (1)。也可直接用[任意分量平面荷稳定逼近 (3)](../../continuity/cone-source.md#两个独立荷源及定向作用)。因每项正负次数相同，负荷变量取固定正数乘 $\mathrm i$，正荷取 $-\mathrm i v_i$ 后仍为原多项式，且在 $v_i$ 的上半平面无零或恒零，由边界特化及 Hurwitz 即得。逼近式系数非负，任取实向量 $d$，$v=0$ 处的 $\log$ Hessian 亦可从正象限的齐次稳定式读出。具体将两类变量 $v,y$ 齐次化为 $\prod y_i^{m_i} L(v,1/y)$，按原逼近中各负变量的最大次数取 $m_i$，该式实齐次稳定，由所引文末节。于正点沿任意实方向只有实根，沿线的对数二次导非正。取 $y$ 固定再令 $v\to0$，便回到 (1)。$N=2$ 也可用[背景核 (2)](../../switch/background.md#同时对所有端点的矩阵不等式)的更强上界。

## 换端时的两项

对 $a_k>0$，$k,l\ge0$，令 $r=a_l/a_k$，$u$ 为活动点，$d=l-rk$，则
$$
 \boxed{\quad
 \left|B(u,d)-\frac{a_u}{a_k}B(k,d)\right|^2
       \le \frac{2a_u B(u,k)}{a_k}[-B(d,d)]
       \le \frac{4a_u B(u,k)}{a_k}rB(k,l) .
       \quad}                                                       \tag{2}
$$
这是在 $\ker a$ 上取 $-B$ 的 Cauchy 不等式，两向量取 $d$ 及 $\delta_u-(a_u/a_k)k$。两份负二次型上界只用 $B$ 对非负权取非负值。在[换端定标](../clock/active.md#当前图的一次比较)下 $a,B$ 可分别乘任意正常数，也可对每枚标签单独定标。若探针 $B(k,k),B(k,l),B(l,l)$ 已接近 $\alpha a_k^2,\alpha a_k a_l,\alpha a_l^2$，且 $a_k$ 下界、$a_l$ 上界固定，则 $B(k,d)$ 和 $B(d,d)$ 都是小量。前者按 $a_u$ 的积分支付，后者开方再用 Cauchy。

保留 $B(k,d)$ 很重要。将其去掉的式子在恒定小耦合的有限 XY 长链上就不成立，见[长链检验](../clock/active.md#当前图的一次比较)。

若只需正权的一侧界，直接由 (2) 得
$$
 \boxed{\quad
      \sqrt{B(u,l)a_k}
          \le \sqrt{B(u,k)a_l}+\sqrt{B(k,l)a_u}.
       \quad}                                                       \tag{3}
$$
确实把两项移回右侧，舍去 $-r(a_u/a_k)B(k,k)$ 再配平方。$a_k=0$ 时平凡。该式亦可由[四标签交换 (1)](../../large-charge/labelexchange.md#三角不等式)得到。它的平方给常数二的同号三角，在 $a_k\ge t>0,\ a_l,B(k,l)\le C$ 时给 $B(u,l)\le (2C/t)[B(u,k)+a_u]$。例如[小窗换近终点](../clock/exit.md#切换成近终点)中 $a_u$ 积分至多 $C\delta^3=Cm/L$，足以保住所需的 $m/\sqrt L$。

## 普通链的绝对时间

设 $\kappa=N/2$，记 $Z_N(q)$ 为各点半径 $\sqrt{q_i}$ 时的方向配分，
$$
                   H_N(q)=Z_N(q)\prod_i q_i^{\kappa-1}.
$$
在 $q>0$ 工作，零半径可先删点。由[绝对时间密度 (3)](../../os/vector/suffix.md#时间密度)与[球面切口 (2)](../../large-charge/markexchange.md#精确的切口计数)，有如下有限图形式。给定若干指定配对的链，每条取给定起点和终点，每次停留各有独立积分变量 $t>0$，含末次停留。写 $T_x$ 为所有链在 $x$ 的时间和。质量密度为
$$
          \prod_{\rm step}(J_{ij}/2)\,
              \mathbf1_{\{T<q\}}\,\frac{H_N(q-T)}{H_N(q)}
                                               \prod_{\rm visit} dt .
                                                                    \tag{4}
$$
指定配对是一正一负复腿，每条的双线性内积为二。单条的测度 $\mu_{ab}^q$ 有质量 $F_{ab}$。任意多条按任意次序读，配分比逐次消去。在各链的若干到达步停止也可，前段仍用 (4)，本次未读停留留给后段。条件于带真实终点 $f$ 的一条未完桥，前缀权还要乘当前图上的 $F_{uf}$。特别，不预读终点的前缀可按同一正测度 $d\nu$ 配任意终点权。

核对多次标记时的系数。每点有 $g$ 个配对来自指定开放链，$g_0$ 个由余下闭圈占用。每个指定的接合分得一个时间坐标，未用余量及这些坐标的归一化向量服从 $\mathrm{Dirichlet}(\kappa+g_0,1,\ldots,1)$。其密度中的 Gamma 比恰抵消球面积分从 $g_0$ 至 $g_0+g$ 次配对的分母，留下 $2^{-g}$。每条开链的额外二与其终端接合的一半相消，得到 (4)。给定一枚切口，拆开的两份时间和为原停留时间，另有一个切口位置，其积分等于原停留时长。因此
$$
               \int T_x\,d\mu_{ij}^q=B_{ij},\qquad
               \int_E T_x^+\,d\mu_{w f}^q
                                 =\int_E B^{q'}(u,f)d\nu .         \tag{5}
$$
第二式在已选前缀上用当前 $q'=q-T^-$。多枚互异位置时，[带符号切口 (2)](../branch/cumulant.md#带符号的格点恒等式)仍成立。的确每枚同号二荷的两条外腿有两个接法，沿开放链必须交替翻转符号，未经过的二荷留给 $q'$ 的球面真空。闭圈权仍是 $N$，指定开链权仍是二，不再要求 $|z|=1$。同点重复的插入不能按相反号约去。

## 时间衰减

对非负速率 $v_x$，在当前 $q$ 以速率 $v_x q_x$ 抽一条 $x\to x$ 根闭迹，按 $\kappa\,d\mu^q_{xx}/q_x$ 取概率，因 $F_{xx}=q_x/\kappa$。每次将全部平方半径减去这条闭迹的实际时间。令 $q(t)$ 为所得过程，$\Pi^q$ 为 (4) 的任意指定链组。对有界非负步列及绝对时间测试 $A$ 有
$$
    \boxed{\quad
      \mathbb E\!\int A\,d\Pi^{q(t)}
         =\int A\,\exp\!\left(-t\sum_x v_x T_x\right)d\Pi^q .
        \quad}                                                      \tag{6}
$$
按 (4) 交换额外根迹和链组次序，则新增根迹的质量是 $(q_x-T_x)/\kappa$。在生成元里减去原来的 $q_x/\kappa$，概率归一及速率正好给乘子 $-v_xT_x$。按[时间衰减的生成元](../interior/damping.md#生成元)迭代即可，在固定图上总跳率有界。由此还知所有 $F,U$ 在此**特定随机削弱的平均下**不增，原因是 (5) 和 (6)。这不主张它们在一般确定性削弱下有同样符号。

## 只需二荷探针的相对方向

另一个比较完全消去了 $a$。$B$ 至多一个正特征值，因为在余维至多一的 $\ker a$ 上半负。取 $B(k,k)>0$，在 $B(k,\cdot)$ 的核上同样半负，否则与 $k$ 张成两个正方向。写
$$
                  r_*=\frac{B(k,l)}{B(k,k)},\qquad
          \epsilon_*^2=r_*^2-\frac{B(l,l)}{B(k,k)} .
$$
用 $\delta_u-B(u,k)k/B(k,k)$ 及 $l-r_* k$ 在此核上作 Cauchy，再用 $B(u,u)\ge0$，得
$$
   \boxed{\qquad
       |B(u,l)-r_* B(u,k)|\le\epsilon_* B(u,k).
         \qquad}                                                    \tag{7}
$$
故直接要求二荷的相对秩一即可，$B(k,k)$ 可以变化甚至很小。若 $0\le l\le C k$ 则 $r_*,\epsilon_*\in[0,C]$。$B(k,k)=0$ 时可在有需要处使用更大的覆盖窗；若 $F_{xk}=0$ 则 $B(u,k)=B(u,l)=0$，若 $F_{xk}>0$ 则非负配对展开中沿一条有效格路走两次即给 $B(k,k)>0$。特别地，(7) 用在停后 (5)，可在真实一访强度下平均 $|r_*-r_0|+\epsilon_*$，其中 $r_0$ 为目标的终点比。不必另付活动端普通二点。
