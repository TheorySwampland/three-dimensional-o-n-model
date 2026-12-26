# 从自由流的方差到一条闭迹的尾部

**有限图定理，研究推导待复核。** 本页把[自由盒的单窗检验](pulse.md)再拆成两部分。一部分是该窗的二阶矩，另一部分只问有没有单条闭迹在这枚窗上产生很大的积分。这里用零场 XY 自身的配对闭迹，不改圈权，不要求不同闭迹独立。

## 单条闭迹的费用

在有限铁磁 XY 图上取实边表 $A$，$X=(I,A)$，$I$ 是无源 Fourier 净流。按[入出箭头均匀配对](wire.md#幽灵开迹的分组)抽闭迹。忘掉方向后可对每迹独立公平定向。令 $a_\gamma$ 为闭迹 $\gamma$ 在 $A$ 上的积分绝对值，计遍历重数。写
$$
 \begin{gathered}
    V=\mathbb E X^2=\mathbb E\sum_\gamma a_\gamma^2,\qquad
    M=\max_\gamma a_\gamma,\qquad M=0\text{ 于空集},\\
    Z(v)=\mathbb E e^{v X},\qquad
    S(v)=\mathbb E\sum_\gamma(\cosh(v a_\gamma)-1).
 \end{gathered}
$$
对所有实 $v$，
$$
     \boxed{\qquad
          1+S(v)\le Z(v)\le e^{S(v)} .
     \qquad}                                                           \tag{1}
$$
且对 $v\ge0$，
$$
      \boxed{\qquad
         S(v)\le (\cosh v-1)V
                        +(1+V)\mathbb E[\cosh(vM)-1] .
      \qquad}                                                          \tag{2}
$$
反向有 $\mathbb E\cosh(v M)\le Z(v)$，且 $1+v^2V/2\le Z(v)$。于是当 $V$ 有界时，给定参数的指数矩有界与同一参数下最大闭迹积分的指数矩有界等价。

**抽一条。** 用 $\mu(d\gamma,dp)$ 表按计数抽一条闭迹并保留其振幅标记 $p_x\in[0,1]$ 的正测度，未作概率归一。对其余闭迹的任意非负读数 $H$，有
$$
     \mathbb E_J\sum_{\gamma} f(\gamma)\,
              H(\text{移去此迹后的其余闭迹})
            =\int f(\gamma)\,\mathbb E_{J^p}H\, d\mu(\gamma,p),\quad
                   J^p_{xy}=p_xp_y J_{xy}.                              \tag{3}
$$
$f$ 非负。确实沿[指定迹的标记积分](wire.md#幽灵开迹的分组)，在点 $x$ 指定了 $d$ 对，余下 $n$ 对的权多出
$$
           \frac{n!}{(n+d)!}
              =\int_0^1 t^n\frac{(1-t)^{d-1}}{(d-1)!}\,dt
                    \qquad(d\ge1).
$$
取 $p_x=\sqrt t$，未访问处取一。余图按原配对规则求和，配分函数比收入 $\mu$。重复的迹按出现次数计，故 $H=1$ 正好给计数测度。没有条件于一条已知迹后把其余闭迹当成原图的无条件样本。

定向平均给 $Z(v)=\mathbb E\prod_\gamma\cosh(v a_\gamma)$，展开乘积保留零与一次项即有 (1) 左侧。对 $v\ge0$ 微分后用 (3) 得
$$
          Z'_J(v)=\int a_\gamma\sinh(v a_\gamma)
                      Z_{J^p}(v)\,d\mu(\gamma,p)
                   \le S'_J(v) Z_J(v).
$$
关键是[纯虚偏移增边比较](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)逐个标记给 $Z_{J^p}(v)\le Z_J(v)$。有限图上始终可用箭头总数的指数矩控制微分。积分得 (1) 右侧，反号由偶性。

**从期望条数到存在概率。** 令 $N_t=\#\{\gamma:a_\gamma>t\}$，$t>0$。由同一增边比较的二阶项，$V_{J^p}\le V_J$。再用 (3)，
$$
          \mathbb E[N_t(N_t-1)]\le t^{-2}V\,\mathbb E N_t,\qquad
          \mathbb E N_t\le(1+V/t^2)\Pr(M>t) .                            \tag{4}
$$
第二式由 Cauchy 得到。对 $a_\gamma\le1$，$\cosh(v a_\gamma)-1\le(\cosh v-1)a_\gamma^2$。对大于一的迹用 (4) 在一处及其上的层积分，即得 (2)。这一步只用原图的 $V$，无需另测删边图。

## 一项不需要二阶矩的替代

对一族图和边表，若某个 $v>0$ 下 $\sup \mathbb E e^{vM}<\infty$，则以下两项等价。

* $V$ 一致有界。
* 有 $B<\infty,\epsilon>0$，使 $\Pr(|X|\le B)\ge\epsilon$。

只证后一项推出前者。记 $U=\sum_\gamma a_\gamma^2$。按 (3) 抽一条后对余图用方差比较，有
$$
           \operatorname{Var} U\le \mathbb E\sum_\gamma a_\gamma^4
                                 \le C_v(1+V).
$$
后一式在 $a_\gamma\le1$ 时用平方，在 $a_\gamma>1$ 时用 (4) 积分和最大值指数矩。若 $V\to\infty$，则 $U/V\to1$ 依概率，且 $M/\sqrt V\to0$ 依概率。给定无向闭迹时，
$$
            \mathbb E[e^{\mathrm i t X/\sqrt V}\mid\text{无向闭迹}]
                    =\prod_\gamma\cos(t a_\gamma/\sqrt V)
                    \longrightarrow e^{-t^2/2}
$$
依概率，对对数作二阶展开，余项为 $O_t(M^2 U/V^2)$。故 $X/\sqrt V$ 趋于标准高斯，固定区间上的质量必趋零，矛盾。

## 应用于标准柱

取[固定比例自由盒的那枚流窗](pulse.md#试验)，用 $M_r$ 表按该窗系数读出的最大闭迹积分，$v_*$ 取该文的充分大参数。则标准柱曲率一致有界等价于
$$
   \boxed{\quad
       \sup_i\mathbb E\exp(v_* M_{2^i})<\infty,\qquad
       \inf_i \Pr(|X_{2^i}|\le B)>0\quad\text{对某个 }B<\infty .
   \quad}                                                               \tag{5}
$$
只须在 $\beta_\chi$ 核对即可得到[临界以下的全壳二阶预测](edge.md)。若在一组尺度上有[自由流频率](plane.md) $Y_{2^i}$ 有界，则同组尺度上第二个条件自动成立。若这组尺度有正上密度，改取[占比对应的参数](pulse.md#占比与一枚方差)，仍可保留正比例的好柱体。特别地，如果 $Y_{2^i}$ 全尺度有界而柱曲率无界，则存在 $i_j\to\infty$ 及 $t_j\to\infty$ 使
$$
                  \Pr(M_{2^{i_j}}>t_j)\ge e^{-2v_* t_j}.
$$
否则由层积分可得第一项。这里的尾部还未排除。二阶矩只直接给 $\Pr(M_r>t)\le V/t^2$。
