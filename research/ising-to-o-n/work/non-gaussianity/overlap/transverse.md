# 第三根实轴把一访比较传给所有子表

**研究推导，待复核。** 取[单臂比较](marker.md#交错以后单臂可以保留一次时间)的全部假设，特别是固定有限 $N\ge3$、单一质量、同一终窗。给定报告，记 $\mathbb P_A|_S$ 为同时续走全部余臂后只保留 $S$ 这些编号的边缘，$\mathbb P_S$ 为只开 $S$ 的共表律，均保留全部格点路径资料。则
$$
 \boxed{\quad
  \sup_{\mathrm{沿途}}\max_{S\subset A}
      \int\left(1+\sum_{i\in S}L_i(v)\right)
                   |d(\mathbb P_A|_S)-d\mathbb P_S|
                                        \xrightarrow{\Pr}0 .
       \quad}                                                       \tag{1}
$$
只需给两两直接接合的总量再挂一份末图磁方差。这可以在两根荷轴以外做。

## 有限图的占时分解

用[格点二荷 (1)–(2)](marker.md#一枚格点与前三项系数)的有限图、非负窗、系数和误差单位 $D=D(x)$，仍然不要求任何起端有统一响应下界。对每一 $S\subset A$ 记
$$
          E_S(x)=\sum_{i\in S}
                  \big(\mathbb E_S T_i(x)-\mathbb E_i T_i(x)\big).
$$
其中 $T_i(x)$ 是格点未定标时间。在该文的有限图条件和 $N\ge3$ 下，
$$
       \boxed{\qquad E_S(x)=\sum_{\{i,j\}\subset S}E_{\{i,j\}}(x)
                                                +o(D(x)).\qquad}     \tag{2}
$$
全过程中 $o(D(x))$ 均对 $x$ 一致。

写 $Z=\sqrt2 s^3$，包含实际半径。原图为 $q$。合计走完以后的表记为 $p$，令
$$
        P_p(t)=\langle e^{t Z_F}\rangle_p,\qquad
        K_p(t)=\langle z_F\bar z_F e^{t Z_F}\rangle_p,\qquad
        R_S(t)=\mathbb E_S P_p(t).
$$
在 $q$ 上加实场 $tZ_F$，则所有 $\bar z_{u_i}$ 仍须各接到一枚 $z_F$，所以带场质量为 $W_S R_S(t)/P_q(t)$。又由原图的旋转对称，
$$
             P_p(t)=
             \left\langle e^{(t/\sqrt2)(z_F+\bar z_F)}\right\rangle_p ,
              \qquad K_p(t)=P_p'(t)/t
$$
后式在零处取延拓。于是沿任取 $G_0\to G$ 的列
$$
                  R_S(t)\longrightarrow e^{Gt^2/2}                \tag{3}
$$
在复紧集一致，空表给 $P_q(t)$。因为改用 $z_F+\bar z_F$ 时，右侧所需的 $R_S$ 正是先插同号活动腿再除去原点幂和初始系数，见[未加二荷的交错](meeting.md#先取极限再提高场强)。

任意固定实 $t$ 下，带场表仍能用[一枚格点二荷的有限图证明](marker.md#一枚二荷至多留下三项)。这里列出所需的理由。

* 两根荷轴的旋转及反向对称还在，[其余轴有实场的稳定性 (2)–(3)](../../continuity/cone-source.md#两个独立荷源及定向作用)适用。模型保留原来的两荷非负系数。也可给定其余分量，在两根荷轴上用圆周铁磁图。
* 在该场上，$\langle e^{h z_F+b\bar z_F}\rangle_{q,t}$ 正是 $P_q(\sqrt{t^2+2hb})/P_q(t)$，故由 (3) 恢复高斯配分。带场的 $W_S/\prod_{i\in S}W_i\to1$ 也由 (3) 得到。

## 同一份格点费用

令 $\Lambda_{ij,S}$ 是在 $S$ 中把 $i,j$ 直接接合、其余各根接到 $F$ 的未归一共表。定义
$$
          J_S(t)=\frac2{W_S}\sum_{\{i,j\}\subset S}
                    \int T_{ij}(x)P_p(t)\,d\Lambda_{ij,S}.
$$
带场的三个系数加标 $(t)$。沿用[标记的精确配法 (5)](marker.md#交错以后单臂可以保留一次时间)，
$$
 \begin{aligned}
        a_S(t)&=J_S(t)/R_S(t),\\
        b_S(t)&=\frac1{R_S(t)}
             \left(2\mathbb E_S\!\sum_{i\in S} T_i(x)P_p(t)
                                        +J_S'(t)/t\right),\\
   c_\varnothing(t)&=
        \frac1{P_q(t)}\int T(x)P_p(t)\,d\mu^q_{F,F}.
 \end{aligned}                                                       \tag{4}
$$
因为所有场腿都在第三根实轴，走完二荷涉及的各条臂以后才由末图配分结清。$J_S'(t)/t$ 中读的正是 $K_p(t)$。

对每个固定实 $t$，(4) 中的量至多 $C_t D$。为证，在未加场的 $M_S$ 里用 $h=b=s>0$，按同一配法有
$$
    M_S(s,s)\ge s^{|S|-2}J_S(\sqrt2s)
           + 2s^{|S|}\mathbb E_S\!
                   \sum_{i\in S} T_i(x)P_p(\sqrt2s).
$$
空表有 $M_\varnothing(s,s)=s^2\int T(x)P_p(\sqrt2s)d\mu^q_{F,F}$。由[三项展开 (3)](marker.md#一枚二荷至多留下三项)及其单位与 $D$ 的比较，$M_S(s,s)=O_s(D)$。取 $\sqrt2s>|t|+1$。$J_S$ 的偶次系数非负，故同时控制复紧集模长及该点的 $J_S'(t)/t$。$R_S(t),P_q(t)\ge1$。这就证明了带场和不带场可用同一格点费用。若 $D=0$，相应的 $M_S$ 全零，以下直接成立。

## 给二元组分解加上磁方差

先固定实 $t$。应用[二元组分解 (7)](marker.md#直接桥的总和还按二元组相加)，再由 (3)–(4) 消去 $R_S(t)$，得
$$
           J_S(t)-\sum_{\{i,j\}\subset S}J_{\{i,j\}}(t)=o(D).
$$
除以 $D$ 后左侧是复紧集一致有界的整函数族，故可同时在零点取两次导数。特别地
$$
    \big(J_S''(0)-G_0J_S(0)\big)
       -\sum_{\{i,j\}\subset S}
             \big(J_{\{i,j\}}''(0)-G_0J_{\{i,j\}}(0)\big)=o(D).
$$
这里 $J_S''(0)$ 是把 $J_S(0)$ 的每个直接接合权再乘上 $V_p(F,F)$。又由 (4) 在零点的式子和[单臂系数相加 (2)](marker.md#一枚格点与前三项系数)，
$$
        2E_S(x)+J_S''(0)-G_0J_S(0)=o(D).
$$
两式相减即得 (2)。

## 各子表多出的时间只能同号

回到 (1)，先在任一停法上，写 $e_S=\sum_x\phi_x E_S(x)$，$\phi_x=v(x/R)/(R^3 b_R)$。由[单臂证明 (5)–(6)](marker.md#交错以后单臂可以保留一次时间)，$\sum_x\phi_x D(x)$ 紧，$e_A\to0$ 依概率。因此
$$
      e_S=\sum_{\{i,j\}\subset S}e_{\{i,j\}}+o_{\Pr}(1).
$$
对每个 $i\in S$，有
$$
    \big(\mathbb E_i L_i(v)-\mathbb E_S L_i(v)\big)_+
                                              \xrightarrow{\Pr}0 .
$$
确实，单臂律上可由[单臂时间总变差 (4)](marker.md#交错以后单臂可以保留一次时间)换成实际余臂的边缘。实际边缘上可以去截断，截断项按[子表总变差](subtable.md#用于交错停法)也可换成 $\mathbb P_S$ 上的值。最后只须在 $\mathbb P_S$ 上作非负的下界。

所以各 $e_{\{i,j\}}$ 的负部都趋零，而它们之和趋零，故每一份趋零，继而 $e_S\to0$ 对所有子表成立。这样 $\mathbb P_S$ 上每一根臂的时间均值都恢复，截断余量也同时恢复。在未加权的总变差上先乘截断时间，再去掉截断，得到 (1)。沿途上确界与单臂情形一样取误差首次超标的停法。

整个论证同时允许在停下报告上选择任意受 $v$ 支配的格点时钟，并可保留任意受各自终窗支配的终点标签作为路径测试。若重新按筛选后的质量归一，仍需单独控制筛选概率。
