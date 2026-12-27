# 退档后选取一张历史的平方能量

**有限表推导，待复核。** 沿用[独立增读 I46](../interior/reveal.md)的擦除实验。先只在最弱一档选择一张历史，选择本身可以读该历史的已给数值。增强以后，对选中各张历史的概率开平方乘各自标签得分。它们的逐位热浴能量之和只按选择数目的对数付费。关键是选择在变档中向弱端固定，其条件概率和标签得分沿相反方向取条件平均。

## 任意弱表分箱

隐标签为 $S=\pm1$，先有基础表 $A$，再给 $A$ 后逐块独立生成 $Y_i$，$i\in I$。这里 $I$ 有限，$A$ 可以相关，生成核与标签无关。各块可以给不同的有限记录，每块对其全部可行值有共同的正底。记
$$
       D(A)^2=E[E[S\mid A]^2].
$$
取固定 $0<t_0<t_1<1$，使每个生成核可写成 $t_0 K'_i+(1-t_0)\pi_i$，$\pi_i$ 是固定概率。以 $Z_i(t)$ 表用概率 $t$ 读 $K'_i$ 的输出、其余时候只读 $\bot$，各块独立取舍。给 $Z(t)$，每个读到的值以 $t_0/t$ 的概率留给 $Y_i$，否则按 $\pi_i$ 重抽；$\bot$ 处总是重抽。以下每个期望都用真实联合律。

取 $Y$ 上一枚 $n$ 值标记 $\tau$，允许另用独立随机数。给每个 $l=1,\dots,n$ 选取 $I_l\subseteq I$，只须 $\Pr(\tau=l\mid Y)$ 由 $Y_{I_l}$ 决定。各个 $I_l$ 无须嵌套。也可统一用 $I_l=I$。举例包括在逐块预读中取第一次命中、按得分的符号及二进幅度分箱、得到某一项结果后再读另一张私有表。预读只用本块的部分记录时，$I_l$ 仍可包括整块。把所有未命中情形作为一个补箱即可。

设
$$
 \begin{aligned}
       D_{l,t}&=\Pr(\tau=l\mid Z(t))
                  =\Pr(\tau=l\mid Z_{I_l}(t)),\\
       F_{l,t}&=E[S\mid Z_{I_l}(t)],\qquad F_t=E[S\mid Z(t)],\\
       V_{l,t}&=\sqrt{D_{l,t}}\,F_{l,t}.
 \end{aligned}
$$
第一行用从 $Z(t)$ 逐块退到 $Y$ 的私有性。对任意时刻及整个区间分别有
$$
  \boxed{\begin{aligned}
       \sum_l E[V_{l,t}^2]&\le D(A)^2,\\
       \int_{t_0}^{t_1}\sum_l\sum_{i\in I_l}
          E\operatorname{Var}(V_{l,t}\mid Z_{I_l\setminus i}(t))
                         \frac{dt}{t}
                  &\le 2(1+\log n) D(A)^2 .
  \end{aligned}}                                                    \tag{1}
$$
第一式用 $F_{l,t}=E[F_t\mid Z_{I_l}(t)]$ 和 $\sum_l D_{l,t}=1$。$n$ 只计分箱数，不计每种历史的可能取值数。特别地，没有按某个稀有分箱的概率倒数取对数。

## 两个时间的比较

取 $t_0\le t<s\le t_1$。先读 $Z(s)$，把每枚非空记录独立以概率 $1-t/s$ 擦掉而得到 $Z(t)$，最后退到 $Y$。这是
$$
                       S,A\ \longrightarrow Z(s)
                          \longrightarrow Z(t)\longrightarrow Y
$$
的一段。把 $Z(t)$ 去掉不改变 $Z(s),Y$ 的联合律。以下只用每对时刻的这份耦合，无需把曾经用过的擦除时间再作为资料给出。记 $D_t=(D_{l,t})_l$。则
$$
   E[D_t\mid Z(s)]=D_s,\qquad
   E[F_s\mid Z(t)]=F_t,\qquad
   E[F_{l,s}\mid Z_{I_l}(t)]=F_{l,t}.
$$
最后一式因为子表本身也由相同机制擦除。于是
$$
  \sum_l E[D_{l,t}(F_{l,s}-F_{l,t})^2]
               =\sum_l E[V_{l,s}^2]-\sum_l E[V_{l,t}^2].           \tag{2}
$$

取概率向量的 Shannon 熵 $H$，自然对数。还有
$$
 \begin{split}
     E[F_s^2 H(D_s)]-E[F_t^2 H(D_t)]
       &= E[F_s^2 D_{\rm KL}(D_t\Vert D_s)]
                   +E[(F_s-F_t)^2 H(D_t)] .                       \tag{3}
 \end{split}
$$
确实给 $Z(s)$ 后，$H(D_s)-E[H(D_t)\mid Z(s)]$ 就是相应的条件平均相对熵。若 $D_{l,s}=0$，则给定该 $Z(s)$ 后 $D_{l,t}=0$ 几乎必然。剩余项给 $Z(t)$ 条件化，得 (3)。

取
$$
                  J(t)=\sum_l E[V_{l,t}^2]+E[F_t^2 H(D_t)] .
$$
则
$$
          \sum_l E[(V_{l,s}-V_{l,t})^2]\le 2(J(s)-J(t)).         \tag{4}
$$
把差分成 $\sqrt{D_{l,t}}(F_{l,s}-F_{l,t})$ 和
$F_{l,s}(\sqrt{D_{l,s}}-\sqrt{D_{l,t}})$。第一项的平方用 (2)。第二项的平方中可将 $F_{l,s}$ 换成 $F_s$ 作上界，因为给定 $Z_{I_l}(s),Z_{I_l}(t)$ 后，$F_s$ 的条件平均仍是 $F_{l,s}$。对 $l$ 求和用平方根向量的距离平方不超过 $D_{\rm KL}(D_t\Vert D_s)$，由 $-\log x\ge2(1-\sqrt{x})$ 即得。于是用 (3) 完成 (4)。

## 由两时刻到逐位热浴

在 (4) 左侧只保留 $I_l$ 中恰有一枚非空记录从 $s$ 到 $t$ 时被擦掉的事件，按该位置求和。除以 $s-t$ 并令 $s\downarrow t$。任一位置 $i$ 处，给定其余的 $Z_{I_l\setminus i}(t)$，以 $C_i$ 表给定这些资料后按 $K'_i$ 抽到的本块记录。此处给定该位置确实抽到记录只影响私人掩膜。于是左侧保留部分的极限为
$$
             \sum_{l,i} E\left[
              \left(V_{l,t}(Z^{i=C_i})-V_{l,t}(Z^{i=\bot})\right)^2
                              \right] .
$$
这里 $i\in I_l$，其余位用同一份子表。确实一次被擦的概率为 $s-t$，其余坐标不同时被擦的限制在极限中消失。有限表上各个正质量取值的条件概率在开区间内连续。给定其余位后，$Z_i(t)$ 以概率 $t$ 读取 $C_i$，否则为 $\bot$；用 $V_{l,t}(Z^{i=\bot})$ 作常数近似，上式至少为热浴方差和除以 $t$。由 (2)–(3)，$J$ 非降，且 $0\le J(t)\le(1+\log n)D(A)^2$。在可微点用 (4) 再积分，得到 (1)。若按整表其余位置作条件变量，平均方差只会减小，故 (1) 仍成立。

还有不需 $D$ 乘积能量的一项。给出 $Z_{I_l}(t)$ 时，$D_{l,t}$ 正是选择概率，因而
$$
          \sum_l E[D_{l,t}F_{l,t}^2\log(1/D_{l,t})]
                           \le (\log n)D(A)^2.                     \tag{5}
$$
用前面的条件 Jensen 后即为 $E[F_t^2 H(D_t)]$ 的上盖。

## 选择本身另读弱报告时的熵费用

取 $K'_i,\pi_i$ 在每块的共同有限字母上都有严格正底，$t_0,t_1$ 如前。再令 $\mathcal G$ 是一组背景资料。在给定 $\mathcal G$ 后，要求 $Z(t)$ 的位置能分成条件独立的组，每组至多 $m$ 块，其余位置可预给。允许各组内部还有隐藏资料。设每个 $H_l$ 是 $[0,1]$ 内的随机变量，在相同联合实验上可以还读真实样本，且
$$
                E[H_l\mid\mathcal G]\le e^{-s},\qquad s\ge1 .
$$
在给 $Z(t)$ 后，弱报告 $Y$ 照上节的退档方式产生，$\mathcal G$ 不能再给出这一步的私人掩膜或用于 $\tau$ 的私人随机数。只须保证
$\Pr(\tau=l\mid\mathcal G,Z(t))=D_{l,t}$。则有
$$
   \int_{t_0}^{t_1}\sum_l E[\mathbf1_{\{\tau=l\}}
                              F_{l,t}^2 H_l]\,dt
              \le \frac{C_m(1+\log n)}{s}\,D(A)^2 .                \tag{6}
$$
可以把 $[t_0,t_1]$ 分成固定个子区间，对每个 $t$ 分别选上述背景资料。$m$ 及实际各块字母下界影响常数。

确实由熵的条件分解与 (5)，
$$
 \begin{split}
   \sum_l E\operatorname{Ent}(\mathbf1_{\{\tau=l\}} F_{l,t}^2
                                                  \mid\mathcal G)
      &=\sum_l E\operatorname{Ent}(V_{l,t}^2\mid\mathcal G)
                  +\sum_l E[V_{l,t}^2\log(1/D_{l,t})] \\
      &\le C_m\sum_{l,i}
                  E\operatorname{Var}(V_{l,t}\mid Z_{I\setminus i}(t))
                      +(\log n)D(A)^2 .
 \end{split}
$$
首项用给定背景的熵张量化。每组熵由组内全振幅平方上盖，撤去背景后，给其余位置时每个组内字仍有固定正底，逐位改写给出不等式；同[逐组熵估计 I48 (7)](../interior/ghost.md#对当前完整得分)。由于 $E[e^{s H_l}\mid\mathcal G]\le2$，对每个 $l$ 用相对熵的变分式，按 (1) 积分即得 (6)。

## 到弱表的损失

取 $F_l^-=E[S\mid Y_{I_l}]$，令 $h_l=E[H_l\mid Y_{I_l}]$。假定选择标记不额外读隐藏资料，即在给 $Y_{I_l}$ 时，选择 $l$ 的附加随机数与 $H_l,Z_{I_l}(t)$ 条件独立。例如选择是 $Y$ 的停止时刻，并且命中 $l$ 的事件只读 $Y_{I_l}$。对任意 $0<\epsilon<1$，
$$
     \sum_l E[\mathbf1_{\{\tau=l\}} (F_l^-)^2
                  \mathbf1_{\{h_l\ge1-\epsilon\}}]
       \le \left(\frac{C_m(1+\log n)}s+2\epsilon\right)D(A)^2 .      \tag{7}
$$
事实上 $F_l^-=E[F_{l,t}\mid Y_{I_l}]$，按 $H_l$ 与 $1-H_l$ 分拆。在 $h_l\ge1-\epsilon$ 的部分，前一项平方至多 $E[F_{l,t}^2 H_l\mid Y_{I_l}]$，后一项平方至多 $\epsilon E[F_{l,t}^2\mid Y_{I_l}]$。按选择加权再积分 $t$，用 (6) 和 (1) 即得。

若 $H_l$ 本来就是 $Y_{I_l}$ 的函数，则无需第二项，按条件 Jensen 直接有
$$
         \sum_l E[\mathbf1_{\{\tau=l\}} (F_l^-)^2 H_l]
                      \le \frac{C_m(1+\log n)}s D(A)^2 .            \tag{8}
$$
此时逐背景小量必须对这份报告函数本身成立。对任意隐藏 $H_l$，若只在 $h_l\ge\delta$ 处使用，还可将 (7) 的 $2\epsilon D(A)^2$ 换成以下误差，再使常数依赖 $\delta$，
$$
       \frac1{t_1-t_0}\int_{t_0}^{t_1}\sum_l
             E[\mathbf1_{\{\tau=l\}}(F_{l,t}-F_l^-)^2]\,dt .
$$
这是把 $(F_l^-)^2 H_l$ 按两项和平方上盖。该式是 (2) 的增量在强弱两端之间的平均，弱端可取原 $Y$。它至多为 $D(A)^2$，还未证实总是小阶。所有这些比较仍在同一联合律中，不能把另一真实律下的重抽条件概率直接当作 $h_l$。本页也没有允许选择规则随增强时刻 $t$ 任意变化。
