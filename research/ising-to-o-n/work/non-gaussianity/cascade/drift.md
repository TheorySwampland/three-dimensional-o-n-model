# 再按一份可预测权积分，切向半径可用任意正幂

**研究推导，待复核。** 在[四阶交换](exchange.md)中用 $z=v^\theta$，原来需要 $\theta>1/3$。这里证明可以取任意 $0<\theta<1/2$，代价是要把二荷纪录指数取得更接近一。结合[法向很近的振幅点对](README.md)，在三、四分量的偶周期磁化率端点，排除时间上指数二与 W 同时成立的检验可限于切向距离 $>R v^\theta/4$ 的位置对。阈值和速率均按该页。还没有证明通过这一检验。

## 改进的近项

用[响应估计](response.md#设置)和[近项](exchange.md)的全部记号，$v\le t/32$。若 $0<\eta<1/1000$ 且 $d=\theta/2-40\eta>0$，有
$$
         \boxed{\qquad
         \mathcal E_{t,v}^{\rm near}\lesssim_\eta
                          \tau t^{-6} v^d .
                 \qquad}                                            \tag{1}
$$
由此，[选择次序 (4)](README.md#速率及选择次序)只须改用这里的 $d$ 并要求 $Ld>7$。先取 $\theta,\varepsilon,a$，再取大 $L$、最后取小 $\eta$。原[结论 (2)](README.md#结论)和该页的充分条件 (3) 对任意上述 $\theta$ 成立。确实在[两种来源 (6)](README.md#两种来源)中近项改付 $C\tau^2\sum_t t^{Ld-6}$，远项没有变化。以下证明 (1)。

## 一对浅点上的漂移

固定原[绝对和 (5)](exchange.md#每一对浅点上先对活跃点取绝对和)中的 $i,j,l$，记
$$
       P=\overline A_i,\quad Q=A_j,\quad U=A_l,\qquad
       C_*=\operatorname{Cov}_0(\overline Q,\overline U).
$$
把可能的活跃时段分成有界个对齐的 $vR$ 面时间块的子段，在每一段 $D$ 上重新从零累加 $W_s$。系数仍取 $T(P,q_k;Q,U)$ 的符号，在共同的切向方块之外取零。这里的 $T$ 是[四阶交换量 (2)](exchange.md#交换量)。用
$$
      m_P=b t^{-\rho}v^{-2\eta},\quad m=b v^{-\rho-2\eta},
         \qquad M=n b v^{1-\eta}z,\qquad u=C_0\tau v^\gamma .
$$
本页将原绝对和换成
$$
       \boxed{\quad
       \mathbb E\int_D\sum_{k\ {\rm 允许}}
                   |T(P,q_k;Q,U)|\,ds
         \lesssim_\eta t^{-3}v^{-40\eta}\,m_P M
                          ( C_*+ b^2 z^{-1/2} ).
                  \quad}                                            \tag{2}
$$
这里及下文，只有原绝对和本身、$W_s$ 的累加限于允许的 $k$。计算报告引起的各项漂移时，**每个**活跃的 $k$ 都要保留。

简写 $C_{AB}=\operatorname{Cov}_s(A,B)$，$c_A=c_{Ak}$，$K_{AB}=K_{ABk}$。在 $T(P,W;Q,U)$ 中先冻结四槽，按[四次混合微分](exchange.md#每一对浅点上先对活跃点取绝对和)计算漂移。第 $k$ 个活跃信号的贡献除以 $\lambda_k$ 后是
$$
\begin{aligned}
  &-c_P T(Q,U;W,q_k)-c_W T(Q,U;P,q_k)\\
  &-c_Q T(P,W;U,q_k)-c_U T(P,W;Q,q_k)\\
  &+2 C_{QU} c_P c_W+2 C_{PW} c_Q c_U\\
  &+K_{PW}K_{QU}-K_{PQ}K_{WU}-K_{PU}K_{WQ}.
\end{aligned}                                                       \tag{3}
$$
例如四次累积量对一加三的二分给 $-c_P$ 乘另三槽与 $q_k$ 的四次累积量，把后者换回 $T(Q,U;W,q_k)-2 C_{QU}c_W$。协方差乘积 $2C_{PW}C_{QU}$ 的二次协变差给 $2K_{PW}K_{QU}$，与二加二二分中的相同项合并后保留正号。

为处理第二项，须说明对 $k$ 的切向限制。即使只在允许的方块中累加 $W_s$，第二项的 $k$ 也不必在这座方块内。因此下面先对整面求一次，再转回所需方块。

## 不含四阶量的五项

每一项都先乘 $\lambda_k$ 再求和积分和期望。以下上控这一积分的绝对值，常数不随允许的点对、$t,v$ 改变。

* 对 $2C_{QU} c_P c_W$，$\sup|C_{QU}|$ 的一次均值至多 $C_\eta v^{-\eta}(C_*+b^2v^{10})$，因为可用两枚绝对权平均的非负超鞅，按[弱一次估计](weight.md#两组起始历史)并用 $m^2$ 的高阶界即可。$\int\sum_k\lambda_k|c_P c_W|$ 除以 $u m_P M$ 有任意固定高矩，由[一段内的平方积分](response.md#一段内的平方积分)。将此比值截到 $v^{-\eta}$，余下部分由 Hölder 和充分高阶 Markov 支付。故这项至多 $C_\eta m_P M v^{-2\eta}(C_*+b^2)$。
* 对 $2C_{PW} c_Q c_U$，$\sup|C_{PW}|/(m_P M)$ 有任意固定高矩。又
$$
      \mathbb E\int_D\sum_k\lambda_k |c_Q c_U|\,ds
         \le\mathbb E\int_D\sum_k \lambda_k
                         c_{\overline Q} c_{\overline U}\,ds
         \le C_* .                                                  \tag{4}
$$
  末步只用后验协方差的非正漂移。该积分还有 $C_p u m^2$ 的固定阶范数界。按上一项相同的截断即可。
* 对 $K_{PW} K_{QU}$，前一项用[一段内的平方积分](response.md#一段内的平方积分)，后一项用[按初值支付 (1)](weight.md#只按初值支付)，初值可由 $C_*$ 放大。Cauchy 给上界
$$
       C u m_P M v^{-2\eta}\,
                         m(\sqrt{C_*}+m v^5)
               \lesssim m_P M v^{-14\eta}(C_*+b^2),
$$
  因 $u m\lesssim b v^{-6\eta}$。
* 对 $K_{PQ}K_{WU}$ 及 $K_{PU}K_{WQ}$，注意
$$
       \operatorname{Cov}_0(\overline P,\overline Q)
                     \lesssim b^2 t^{-2\rho}
                     \lesssim m_P m\,t^{-2}v .
$$
  这是因深浅平均的支撑保持法向分离。前一项用[按初值支付](weight.md#只按初值支付)，后一项用[有符号累加 (3)](weight.md#一段中的浅点与有符号累加)。Cauchy 给出至多
$$
       C u m_P M m^2 v^{-4\eta}\sqrt{(t^{-2}v)(v/z)}
             \lesssim C m_P M b^2\, t^{-1} z^{-1/2}v^{-13\eta}.
$$

## 附有一枚固定读数协方差的三项

先处理 $c_Q T(P,W_s;U,q_k)$。将 $D$ 逐级二等分。每对左右兄弟段 $L,B$ 的共同长度记作 $h$，$r=h/(vR)$。把 $W_s$ 拆为已完成的左段累加之和，于是在右段 $B$ 考察
$$
        \mathbb E\int_B\sum_k\lambda_k c_{Qk}
                             T(P,W_L;U,q_k)\,ds .                   \tag{5}
$$
符号可以沿用，(5) 要估计的是积分以后的绝对值。取[第二个读数 (4)](weight.md#用当前协方差作第二个系数) $V_s^Q$，启用 $B$ 中的全部活跃信号，系数用 $\lambda_k c_{Qk}$。对 $T(P,W_L;U,V_s^Q)$ 作一次微分，系数变化恰给 (5)，冻结四槽后的漂移由[第二个读数的漂移 (7)](weight.md#第二个读数进入漂移时)支付。其绝对积分均值至多
$$
          C_\eta u^2 r^{2\gamma} v^{-\eta}
                               m_P M r^{1-\eta}m^2 .                \tag{6}
$$
$W_L$ 在右段开始以前已确定，可减去那时的后验均值。

末端的四阶量由[四阶量的交换式](exchange.md#交换量)上控，使用权 $Z_{\overline U,\overline V_B^Q}$。这里 $\overline V_B^Q$ 逐时取系数绝对值。非负超鞅给
$$
          \mathbb E Z_{\overline U,\overline V_B^Q}
            \le \mathbb E\int_B\sum_k
                        \lambda_k c_{\overline Q k}c_{\overline U k}\,ds .
                                                                     \tag{7}
$$
确实末端 $C_{\overline U,q_k}$ 乘上 $s$ 时确定的绝对系数，在 $s$ 时条件化后由当时的协方差上控。按[第二读数的二阶界 (5)](weight.md#用当前协方差作第二个系数)和 $\overline U$ 的高矩，$Z$ 的 $3/2$ 阶范数至多 $C u r^\gamma m^2$。乘它的 $|P^+ W_L^+|$ 有 $C_p m_P M r^{1-\eta}$ 的固定阶范数上界，$W_L$ 可用左段末的中心化读数作 Doob。截断到 $m_P M r^{1-\eta}v^{-\eta}$，余下部分用 Hölder 和充分高阶 Markov，得末端项至多
$$
       C_\eta m_P M r^{1-\eta}
          \left(v^{-\eta}
            \mathbb E\int_B\sum_k
                  \lambda_k c_{\overline Q k}c_{\overline U k}\,ds
                                   +u r^\gamma m^2 v^{20}\right).
$$
在每一级，积分部分只算互不相交的右段，由 (4) 控制。余项及 (6) 需付至多 $r^{-1}$ 个右段，仍可逐级求和。又 $u^2m^2\lesssim b^2 v^{-12\eta}$，故总计至多 $C_\eta m_P M v^{-13\eta}(C_*+b^2)$。$c_U$ 的一项交换两枚浅点。

对 $c_P T(Q,U;W_s,q_k)$，同样在每个右段用 $V_s^P$，(6) 不变。末端用 $Z_{\overline Q,\overline U}$，一次均值至多 $C_*$，高阶范数至多 $C_p m^2$。其余两槽用[深点的固定高阶改进 (6)](weight.md#用当前协方差作第二个系数)和 $W_L$ 的固定高阶界，乘积的任意固定阶范数至多
$$
                  C_p t^{-3}v^{-4\eta}m_P M r^{2-2\eta}.
$$
按同样的截断在期望中只多付 $v^{-\eta}(C_*+b^2)$。逐级求和有限，因为 $2-2\eta>1$。

## 带有已经累加的系数

剩下 $c_W T(Q,U;P,q_k)$。由时钟条件，$\lambda_k |c_{W_s k}|\le u$，因为 $W_s$ 的系数绝对值至多一且只用当前对齐块中的点。由[四阶量的交换式](exchange.md#交换量)，因此本项的绝对积分均值至多
$$
           u\,\mathbb E\int_D\sum_{k\in J_s}
                                 |T(P,q_k;Q,U)|\,ds .                \tag{8}
$$
这里 $k$ 遍历整张活跃面。先在固定的 $i,j,l,D$ 上直接对整面证明 (2)。将 $W_s$ 的符号取在整个活跃面上，相当于前面各项的 $z$ 替换为一、$M$ 替换为 $M/z$。前面的计算没有使用 $j,l$ 之间的切向距离。一开始的 $T(P,W;Q,U)$ 末端仍由[无漂移部分](exchange.md#每一对浅点上先对活跃点取绝对和)控制，(8) 为所求上界左侧的 $u$ 倍。取 $u\le1/2$ 即得整面版本的 (2)。

再在所需的方块中累加 $W_s$。这时 (8) 的整面绝对和已可估计，费用至多
$C_\eta (u/z)t^{-3}v^{-40\eta}m_P M(C_*+b^2)$。
因 $u/z\lesssim1$，这已符合 (2)。

## 求和

原 $T(P,W;Q,U)$ 末端的绝对均值仍按[原估计](exchange.md#每一对浅点上先对活跃点取绝对和)的无漂移部分上控。将 (3) 的各项合并即得 (2)。由[原来的浅点对计数](exchange.md#合并)，
$$
 \begin{aligned}
      \mathbb E\int\sum_k\sum_{j,l\in J}
                       |T(\overline A_i,q_k;A_j,A_l)|\,ds
        &\lesssim_\eta t^{-3} v^{-40\eta}m_P M
             \left(n^2 b^2 t v^{1-2\eta}
                          + b^2 z^{-1/2} n^2 t v z^2\right)\\
        &\lesssim_\eta n^3 b^4 t^{-4} v^{2-46\eta}z .
 \end{aligned}
$$
用[交换后的 Cauchy (4)](exchange.md#交换量)与同一页的深点协方差一次均值，再由[截断 (9)](response.md#截断一枚未来点)以及整个加厚盒的行和，得到
$$
        \mathcal E_{t,v}^{\rm near}
                        \lesssim_\eta
              \tau t^{-6} v^{\theta/2-40\eta},
$$
即 (1)。具体地，Cauchy 的另一个因子平方至多 $C n b^2 t^{1-2\eta}$，截断后速率乘三阶量的最大值至多 $C b v^{-\rho-3\eta}\tau/(n t^3 v^{3\eta})$，代入后 $v$ 的损失不超过 $30\eta$。这里取更宽松的 $40\eta$。
