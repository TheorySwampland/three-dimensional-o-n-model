# 一色角环检验严格提高两孔荷概率下界

**研究推导，待复核。** 取[两孔荷权](../pulse/weight.md)的伸缩不动磁聚点和内方片、整外端的正则位置。内片边长为 $r$，外框边长为 $R$，同心，$u=r/R$。两处之间的余面角为 $c$，真律为 $p$，给定 $c$ 后重抽两端所得的条件积为 $q$。$S_\chi$ 表 $q$ 下的物理特征标支撑。以下固定一枚非平凡荷 $\chi$，$d=d_\chi>2$。常数可依赖场与荷。

## 结论

存在 $\alpha>0,\beta>0$，并有只读余面中一色磁迹的事件 $C_u$，使得对充分小的 $u$ 有
$$
  \boxed{\begin{aligned}
      p(C_u)&\le C u^\alpha,\\
      q(S_\chi\cap C_u)&\ge c_0 u^{2d-\alpha},\\
      q(S_\chi\setminus C_u)&\le C u^{d+\beta}.
  \end{aligned}}                                                     \tag{1}
$$
第二行比原来 $u^{2d}$ 的下界严格提高一个幂。第三行是对于余面上未通过该检验的部分，不能据此宣称它在整个 $S_\chi$ 中的占比已趋零。

## 归一转移在余面上的密度

按伸缩使 $R=1$，再按需要微调常数。用[保正底层制备](../fixed/fusion.md#可选保正的制备)取单位盘内非零的有界保正 $\chi$ 荷算子 $Z$，设其范数至多一。可用[固定一色的荷 (1)](onecolor.md)所允许的任一对应保色制备，因为[正底投影的忠实性](faithful.md#结论)给出
$$
           z=\mathcal J Z\Omega,\qquad
                         h=\langle v_\chi,z\rangle>0 .
$$


令 $s=u/4$，$X=L_s Z L_s^*$，$Y=J_1 Z J_1$。两者分别支在内外孔，均保正，荷分别为 $\chi,\bar\chi$。取[一色角环中的正转移 (3)](../clock/palm.md#盘内的试验)，在整份余面上写为
$$
    \lambda(F)=\frac{\omega(Y F X)}{m_s},\qquad
           m_s=\omega(YX)=\langle z,s^D z\rangle\ge h^2 s^d .
$$
对 $0\le F=F(c)\le1$，任给 $L>0$ 都有
$$
       \boxed{\quad
           m_s\lambda(F)\le
             C_L\sqrt{p(F)\,q(F\,\mathbf1_{S_\chi})}
                     +C_L u^L .
          \quad}                                                     \tag{2}
$$
确实令 $\mu_c$ 表[同一套相位读数](../pulse/weight.md#用同一对正算子测出全部荷)给定 $c$ 后的条件分布，记原子质量为 $w_t$，$t$ 是相位序列。给定 $c$ 后，$f=X\Omega,g=Y^*\Omega$ 都支在两号比值为 $\chi$ 的部分。在内号为 $\chi t$、外号为 $t$ 的块中，两向量的平方范数分别至多 $w_t,w_{\chi t}$，见[两端模共轭测试](../pulse/weight.md#两份互为模共轭的收缩)末段。因此
$$
         m_s\lambda(F)\le E_p F \sum_t\sqrt{w_t w_{\chi t}},\qquad
           q(F\,\mathbf1_{S_\chi})=E_p F\sum_t w_t w_{\chi t}.
$$
取前 $N_L$ 大原子，按[显著原子的有限性 (5)](../pulse/weight.md#同一条件下只有有限多个相位有显著质量)，可使余下质量的期望不超过 $C_L u^{2L}$。对余项用 Cauchy 得 $C_Lu^L$，对保留项再用 Cauchy 得 (2)。


## 用一色环选事件

取[三种环均值 (1)](../clock/palm.md#结论)的单色测试 $A_n$，使底态均值 $b_\chi$ 和真空均值 $0$ 不同。取 $n$ 为满足 $\rho^{2n}\ge 16u$ 的最大整数，故 $n=\log(1/u)/(2|\log\rho|)+O(1)$。对给定 $0<\epsilon<|b_\chi|/3$，定义
$$
                        C_u=\{|A_n(0)-b_\chi|\le\epsilon\}.
$$
所用全部角读数支在 $4u$ 与 $1/5$ 之间的时零环中，$u$ 充分小即可。因此 $C_u$ 在共同余面上。按该文估计，有 $p(C_u)\le C u^\alpha$ 和 $\lambda(C_u)\ge1-Cu^{\alpha'}$，其中 $\alpha,\alpha'>0$。在 (2) 中取 $L>d$，得
$$
                   c u^{2d}\le p(C_u)\,q(S_\chi\cap C_u) .
$$
这便是 (1) 的前两行。可减小 $\alpha$ 使其严格低于 $d$。

## 未通过检验的余面

取[两孔荷权 (3)–(4)](../pulse/weight.md#用同一对正算子测出全部荷)中对应 $0<\theta<1$ 的两份测试 $T_D,T_E$，在内孔四倍片和外框半边长以外各自有角控制。沿同一证明读入余面事件 $B=C_u^c$，有
$$
      q(S_\chi\cap B)\le
             C_\theta\left(\langle T_E\Omega,\,
                     \mathbf1_B Q_\chi T_D\Omega\rangle\right)^\theta ,
                                                                    \tag{3}
$$
其中 $Q_\chi$ 是物理荷投影。确实有限格上 $\mathbf1_B$ 的原格代表只用不变的共同余面，对同样的两个样本只乘一次，不改负矩及 Hölder 的上界。对有界窗的有限连续函数可先按[局部真角](../fixed/footprint.md#一份坐标无关的事件域)取强代表，再用[严格正离各片](../cofinal/experiment.md#试验和结论)作物理矩阵元。也可一开始在门槛中避开 $p$ 的原子。一般 $B$ 用有界强星逼近和测度正则性。相位 Fourier 矩仍给相同的荷投影，因为 $\mathbf1_B$ 与两个投影及对角群都对易。


对 (3) 右端用[物理环算子 (1)–(2)](annulus.md#球壳算子)。在半径 $4u$ 和 $1/5$ 的两盘中，各端读数投至 $\chi$ 后范数至多一。每个无插入的半径段 $a<b$ 收获 $(a/b)^d$。在 $A_n$ 的各环中读入 $e^{tF}$，$F$ 为构造 $A_n$ 的单环测试，$t$ 为小的正或负实数。按[单荷底层的指数估计](../clock/palm.md)每段算子范数至多
$$
                       \rho^d\exp(b_\chi t+C t^2).
$$
于是加入 $e^{tnA_n}$ 后的总配对至多 $C u^d e^{n(b_\chi t+C t^2)}$。角读数上的矩阵元是非负测度，因为两端是真面保正压缩，荷投影为角指标。对 $B$ 的两侧偏差分别取 $t$ 的两个符号作指数估计，得
$$
         \langle T_E\Omega,\mathbf1_B Q_\chi T_D\Omega\rangle
                                 \le C u^d e^{-c n}
                                 \le C' u^{d+\delta}
$$
其中 $\delta>0$ 与 $\theta$ 无关。最后取 $\theta$ 足够接近一，使 $\theta(d+\delta)>d$，得到 (1) 末行。
