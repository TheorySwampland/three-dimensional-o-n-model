# 用粗格后验协方差的算子范数安排辅助观测

**研究推导，待复核。** 在[一次可以失败的观测](replay.md)中，取得一批粗格方向的统一高斯噪声，不必使每一个原始位置都达到目标精度。下面的代价只看后验协方差压到格胞常数以后的一份算子范数。每个原始位置的观测仍各用独立布朗运动。即使有些方向在格胞内取两种符号，也可以用到这个结论。

## 一份可预测的速率

取有限维有界实信号 $q$，属于原始资料 $D$。给定初始资料后，假设在任意逐点正权倾斜下 $q$ 的协方差矩阵逐项非负。只在本页另开一批报告，$E_s$ 表示再给定这些报告至 $s$ 后的条件期望。写 $C_s=\operatorname{Cov}_s(q,q)$。

将位置分成非空格胞 $B_\ell$，置
$$
    (U q)_\ell=|B_\ell|^{-1/2}\sum_{i\in B_\ell}q_i,\qquad
       C_s^\circ=U C_s U^*,\qquad b_s=\|C_s^\circ\|_{\rm op}.
$$
另取确定实矩阵 $P$，各行均支在某个格胞内，要求每个格胞支撑的行满足
$$
    \sum_{j:\,\operatorname{supp}P_j\subset B_\ell}|P_{ji}|^2
                          \le \frac{K}{|B_\ell|}
                \qquad (i\in B_\ell).
$$
比如每胞至多 $k$ 个单位向量，逐项绝对值至多 $k/\sqrt{|B_\ell|}$，可取 $K=k^3$。也允许随后作任意确定的左侧收缩。

给出 $\epsilon>0$，在 $0\le s\le h$ 读取
$$
                 dY_i=\sqrt{\lambda_i}\,q_i\,ds+dW_i ,
$$
$W_i$ 是与 $D$ 独立的标准布朗运动。采用
$$
 \begin{aligned}
          r_s&=2b_s+\epsilon,\qquad
          z_s=(I-C_s^\circ/r_s)^{-1}\mathbf1,\qquad w_s=U^*z_s,\\
         \frac1{\lambda_i(s)}
             &=\epsilon+\frac{(C_s w_s)_i}{w_{s,i}}.
 \end{aligned}                                                       \tag{1}
$$
逆矩阵由算子范数收敛的非负级数给出，$z_s\ge\mathbf1$。对每个固定有限实验，所有速率有确定的正上下界。报告似然对给定历史仍是逐点正权之积。具体可用各点充分统计量
$\int\sqrt{\lambda_i}\,dY_i,\ \int\lambda_i\,ds$ 写出后验，它们所决定的 (1) 局部 Lipschitz，故如[可预测报告的构造](../symmetric/adaptive.md#振幅和旋转)有解。

这份实验的全报告对原始资料的最大相关平方至多 $h$。事实上
$$
          \operatorname{diag}(\sqrt\lambda) C_s
                         \operatorname{diag}(\sqrt\lambda)
                                 \preceq I
$$
由 (1) 对正权 $w_s$ 使用逐对算术几何平均即得。因此任意平方可积 $F(D)$ 有
$\sum_i\lambda_i\operatorname{Cov}_s(F,q_i)^2\le\operatorname{Var}_s F$。用创新等距并沿时间积分得到所称上界，见[一次分配的证明](../discovery/budget.md#一次分配)。这里只用同时读取的标量时间，不要求让 $w_s$ 保持不变。

对每个格胞，
$$
   \frac1{|B_\ell|}\sum_{i\in B_\ell}\frac1{\lambda_i}
         = \epsilon+\frac{(C_s^\circ z_s)_\ell}{z_{s,\ell}}
         \le \epsilon+r_s=2(b_s+\epsilon).
$$
所以
$$
 \boxed{\qquad
    P\operatorname{diag}(1/\lambda_i)P^*
                    \preceq 2K(b_s+\epsilon) I .
           \qquad}                                                   \tag{2}
$$
确实取每一格胞所对应正半定块的迹即可。任意确定的左侧收缩保持 (2)。

## 固定噪声协方差

给 $L>0$。令 $\sigma$ 是 $h$ 与 $\int_0^s b_u\,du$ 首次达到 $hL$ 的时刻的较小者。置
$$
      M=\int_0^\sigma P\operatorname{diag}(1/\sqrt{\lambda_i})\,dW,\quad
      A=\int_0^\sigma P\operatorname{diag}(1/\lambda_i)P^*\,ds,\quad
      v=2Kh(L+\epsilon).
$$
则 $A\preceq v I$，且
$$
     \sigma Pq+M=\int_0^\sigma
               P\operatorname{diag}(1/\sqrt{\lambda_i})\,dY
$$
可由报告恢复。再加入一份独立标准高斯向量 $Z_0$，令
$$
           Z=\frac{M+(vI-A)^{1/2} Z_0}{\sqrt v}.
$$
给定原始资料 $D$，$Z$ 的分布仍是标准高斯。具体地，对每个确定向量 $u$，给定 $D$ 后布朗积分有二次变差矩阵 $A$。由 $A\preceq vI$，
$$
           \mathbb E\left[\exp
              \left(\mathrm i\,u\cdot M+\tfrac12 u^* A u\right)
                         \,\middle|\, D\right]=1 .
$$
这是有界时刻内的指数鞅，模有确定上界。先积去 $Z_0$ 即得特征函数。这里没有假定 $M$ 给定 $A$ 后是高斯。

取失败事件 $F=\{\sigma<h\}$。在成功处报告和 $Z_0$ 恰可读出
$$
           V=\sqrt{\frac{h}{2K(L+\epsilon)}}Pq+Z .                  \tag{3}
$$
在失败处仍按右边定义 $V$。停止资料及独立种子对 $D$ 的最大相关平方仍至多 $h$。

## 薄层中的充分条件

取 $h=1/256$，$Y_R=R^3b_R^2$，
$e=3-2\rho>0$，$N_0=R/W$，$0<\xi<e$。若 (1) 本身的报告律满足
$$
    \Pr\left(\int_0^h b_s\,ds\ge hL\right)\le\eta,\qquad
    2K(L+\epsilon)\le h Y_R N_0^{\xi-e},\qquad
                       0\le\eta\le (1/32)^3/16 ,                  \tag{4}
$$
则可在[薄层的筛选](replay.md#薄层上的用法和限制)中取
$X=Pq/\sqrt{Y_R N_0^{-e}}$ 和 $t=N_0^{-\xi}$。适当时给 (3) 再加独立噪声以降低精度。该筛选的删除概率至多 $64\eta$，一份筛选同时给全部次数的算子界。特别 (4) 只用这一份辅助实验内的粗格协方差，既不需要其对角元的和，也不需要原始格点协方差的算子范数界。

这里没有得到 (4) 在临界模型上的一致估计。它确实比某个格胞的行和的一次矩上界多一项要求，原因是一个给定时刻的 $b_s$ 允许在所有方向里取最大值。即便 (4) 在每个预定初始历史时刻成立，还需处理在实际使用中移动的时刻及不同的格胞尺度。
