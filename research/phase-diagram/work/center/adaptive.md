# 在预测异常时改变抽样密度

**研究推导，待复核。** 沿用[精确记录](precise.md)的三维球面图、测试族、单点势 $hX+s(X^2+W^2)$ 和每点观测 $Y$。$N\ge4$，$M=\mu X_i$。以下 $C$ 可读 $N,\beta$ 和指定的小指数，所有 $o_V(1)$ 先固定参数再送偶环面至无穷，在 $h,p$ 的正紧区间及所列限制内一致。

任取 $0<p\le q\le\sqrt p$，固定次序经过各点一次。在第 $i$ 步以前的历史 $\mathcal H_{i-1}$ 由此前入选情况及入选处的精确 $Y$ 组成。记
$$
       m_i=\mu(X_i\mid\mathcal H_{i-1}),\qquad
       E_i=\{|m_i-M|>M/2\},\qquad d=V^{-1}\sum_i\Pr(E_i).
$$
当前点以概率 $p_i=p+(q-p)\mathbf1_{E_i}$ 入选，用一枚新的独立随机数。设 $\max(h,s)\le p^\eta$，其中 $\eta>0$ 固定。再设 $q\le M^2\sqrt p$，$p\le M^{4+\eta}$。则对任意 $\epsilon>0$，
$$
 \boxed{\qquad
  V^{-1}\sum_i\mathbb E|\mu(Y_i\mid\mathcal H_{i-1})|^2
     \le C_{\epsilon,\eta} p^{1/2-\epsilon}+o_V(1),\qquad
  V^{-1}\sum_i\Pr(|m_i-M|>l)
     \le C_{\epsilon,\eta}\frac{p^{1-\epsilon}}{l^4}+o_V(1)
                         \quad(M/2\le l\le1).
 \qquad}                                                           \tag{1}
$$
用最大密度 $q$ 从头估计会在两者上都损失一个幂。这里允许的最大密度和基础密度的比为 $M^2/\sqrt p$，在 $p$ 比 $M^4$ 小一个幂时可发散。入选概率也可在异常事件上取 $[p,q]$ 中的任意可预测值，结论不变。

## 用一份带指示的估计自举

设 $\rho>0$ 固定充分小，最后按 $\eta,\epsilon$ 指定。写
$$
             d_*=\max(d,p),\qquad v=p^{-\rho}(p+q\sqrt{d_*}).
$$
以下把采样结束后的记录再加任意多组[二值观测](probe.md#记录)，用 $b$ 表示二值组的强度之和。用帽号表示给定最终的这些资料。暂对固定有限图及 $p,q$，取 $K$ 为使下列两式对所有二值组及一切指定测试都成立的最小数，且 $K\ge1$，
$$
 \begin{aligned}
   V^{-1}\sum_i\mathbb E|\widehat F_i-\mu F_i|^2
      &\le K\sqrt{v+b},\\
   V^{-1}\sum_i\mathbb E[\mathbf1_{E_i}|\widehat F_i-\mu F_i|^2]
      &\le K\sqrt{d_*}\sqrt{v+b}.
 \end{aligned}                                                       \tag{2}
$$
显然 $K$ 有限。以下可直接假定 $a=C/(hV)\le p^2$。我们将证 $K\le C_\rho\log(2/p)$。

再独立加一组强度 $\tau=r^2/4$ 的二值探针 $B$，信号选 $F$，$0<r\le1$。把不含新探针的记录记为 $\mathcal R$。有
$$
       V^{-1}I(\mathcal R;B)
           \le C_\rho (v+b)K\sqrt{v+b+\tau}.                         \tag{3}
$$
仍先处理精确记录，再处理旧二值组。精确记录在给定历史时，入选结果与新探针独立，实际产生的互信息为读出坐标的条件互信息乘历史概率 $p_i$ 后平均。按[隔开有限圈](precise.md#链式互信息中的精确坐标)，把新探针近处的读数留到最后。若近处已有旧读数，按该历史取固定常数为界。此两项合计费用除以体积至多
$$
            C_\rho(\tau+q)(p+q d).
$$
确实先前某个邻近点 $j$ 入选且当前也入选的概率至多 $q\,\mathbb E p_j$，而每个 $j$ 被近处计入的次数有固定上界。由于 $q\le\sqrt p$，此式被 (3) 吸收。

对其余部分用同一有限圈的单点正交多项式。取次数截断 $\lfloor\rho\log(1/p)/(2\log\log(1/p))\rfloor$，余项平方和为 $O_\rho(p)$，平均后另乘 $p+q d$。低次系数平方和的费用至多
$$
      C_\rho p^{-\rho}(p+q\sqrt{d_*})K\sqrt{v+b+\tau}.
$$
具体地，$p_i\le p+q\mathbf1_{E_i}$。第一项用 (2) 第一式，第二项用第二式；所用历史不含本点的实际读数。$E_i$ 已由历史决定，故在条件 Jensen 中放大到整个记录及探针时，可以保留每一项的指示，即使各点使用不同的历史。对低次的规范和系数按[精确坐标](precise.md#链式互信息中的精确坐标)求和即可。$p$ 不够小时可放大常数。旧二值组用 (2) 第一式，至多增加 $C b K\sqrt{v+b+\tau}$，证得 (3)。

因此[高频熵估计](probe.md#高频试验与自举)对垂直常数的任意正交投影 $P$ 且 $P(-\Delta)^{-1}P\preceq C r^{-2}I$ 给出
$$
           V^{-1}\mathbb E\|P\widehat F\|^2
              \le C_\rho (v+b)r^{-2} K\sqrt{v+b+r^2}.               \tag{4}
$$
现在按 $d'=1,d_*$ 分别处理 (2) 第一、二式，取
$$
                 r=C_0\sqrt{(v+b)/d'} .
$$
若 $r>1$，目标左侧已由有界性控制在 $4d'\le4 C_0\sqrt{d'}\sqrt{v+b}$ 内。否则用 (4) 处理谱高频 $-\Delta\ge r^2$，允许把异常指示直接丢掉，费用至多
$C_\rho K\sqrt{d'}\sqrt{v+b}/C_0$。
低频不含常数的每个位置有次高斯平方尺度 $C r$，因为对该谱投影的一行用[原探针 (1)](probe.md#记录)和壳求和，后验均值可用条件 Jensen。故保留指示时该点费用至多 $C r\,\Pr(E_i)\log(2/\Pr(E_i))$，由尾积分得到。按点取平均并用凹性，上界为 $C r d_*\log(2/p)$，不用指示时直接取 $C r$。常数列费用至多 $a$，可并入。故
$$
               K\le C C_0\log(2/p)+C_\rho K/C_0 .
$$
取充分大的 $C_0$ 就得到所称估计，在这里容许各测试的后验律不平移不变。

## 从最终记录回到每一步

取 $b=0$。由 $p\le M^{4+\eta}$ 和 $q\le M^2\sqrt p$，若 $\rho$ 足够小，则 $v\log^2(2/p)\le c M^4$ 对充分小的 $p$ 成立。对每个 $l\ge M/2$ 按[后验尾](precision.md#有限图方差)取边长与 $l^{-2}\log(2/p)$ 同阶的分块及块平均 $Q$。$P=I-Q$ 可用 (4)，$r$ 取块长的倒数。对过去预测的块内差，用条件 Jensen 逐点放大至最终记录，故按点平均的平方误差至多 $C_\rho v l^{-2}\log^2(2/p)$。块平均减全图常数列的尾仍由原先的高斯支配，调大块长常数使超过 $l/4$ 的概率至多 $p$。零频项用 $a$。因此
$$
      V^{-1}\sum_i\Pr(|m_i-M|>l)
                \le C_\rho v l^{-4}\log^2(2/p).
$$
这里已按前面的约定取 $V$ 足够大。代入 $l=M/2$，得到
$$
        d_*\le C_\rho p^{-2\rho}\log^4(2/p)
                          [p/M^4+q^2/M^8]
              \le C_\rho p^{1-2\rho}\log^4(2/p)/M^4 .
$$
所以 $v\le C_\rho p^{1-2\rho}\log^2(2/p)$。这给出 (1) 第二式，第一式直接用 (2) 第一行及条件 Jensen。选 $3\rho<\epsilon$ 并满足此前的 $\eta$ 限制即可。

## 把两种密度用于方差

在上述条件下记 $t=h/q$，要求 $t\le M$。有
$$
 \boxed{\quad
  \frac{hM}V\operatorname{Var}\sum_iY_i^2
  \le C_{\epsilon,\eta}\left[
       \frac h{p M}
      +M t^{1/3}p^{1-\epsilon}M^{-4}
      +\frac q p M^2(p^{1/2-\epsilon}+\sqrt s)
      +M p^{5/8-\epsilon}\right]+o_V(1).
 \quad}                                                             \tag{5}
$$

先在全图独立抽密度 $q$ 的候选集 $C$，取 $a=h\mathbf1+t\mathbf1_C$，$f_i=\mathbf1_{i\in C}/q$。只在 $C$ 中按原次序用[顺序分部 (4)](triangular.md#按记录决定下一个抽样)，此时的入选概率取 $p_i/q$。决定 $p_i$ 的规则只用过去已选出的精确读数及位置，不用其余候选点。因此将未用候选点也写入历史不改变自旋后验，最终记录的有效概率仍是本页的 $p_i$。由方差凸性，(5) 左端至多为
$$
    \frac{C' M}V\sum_i\mathbb E\left[\frac q{p_i}
       \left(\frac{t b_i^2}{m_i^4+t b_i}+\frac{d_i^2}{b_i}\right)
                          \ \middle|\ i\in C\right].                 \tag{6}
$$
这里的 $d_i$ 是[单点读数](triangular.md#单点加权不等式)，与本页的平均概率 $d$ 无关。给定 $i\in C$ 不改变此前历史的分布。记 $d_i^0=\mu(X_i Y_i\mid\mathcal H_{i-1})$。由[缺口的抽样误差](deficit.md#有限图估计)同一计算，
$$
    \mathbb E\left[\frac{(b_i-2m_i)^2+(d_i-2d_i^0)^2}{m_i+t}
                   \ \middle|\ i\in C\right]\le 2 t.
$$
确实完整圆周环境和候选集仍独立，给定该环境和候选集后，以前的坐标读数与筛选过程都不改变条件圆周。最后把条件缩小到候选集及过去的记录即可。还有 $b_i\ge c(m_i+t)$。

令 $Z_i$ 仍是[两个缺口](deficit.md#单点下界留下的另一项)之和，按此前历史计算。给定这些精确记录，读出坐标处改为同心余球，或用负二次惩罚取极限，故该页的不等式 $(d_i^0)^2\le2m_i^2 Z_i$ 不变。按 (1) 第一式，
$$
       V^{-1}\sum_i\mathbb E Z_i\le C_{\epsilon,\eta}
                                  (p^{1/2-\epsilon}+\sqrt s)+o_V(1).
$$
(6) 中抽样误差和 $b_i>3m_i$ 的费用仍按[同一缺口证明](deficit.md#有限图估计)至多为 $C M t q/p$。余项在 $E_i^c$ 上有 $M/2\le m_i\le 3M/2$，两项费用分别至多 $C h/(pM)$ 和 $C(q/p)M^2\mathbb E Z_i$。在 $E_i$ 上 $p_i=q$，第一项只须付 $C M t^{1/3}$ 乘该事件概率，第二项按 $C M m_i Z_i$ 估计。将 $m_i$ 分在 $2M+p^{1/8}$ 两侧，较大侧用 (1) 的尾积分，其余用上式，即得 (5)。

## 正场与易平面

在 $m_*(\beta)=0$ 时，对任意 $Q>156/7$，
$$
 \boxed{\quad
        M(h)\le C_Q h^{1/(Q-1)},\qquad
        P(s,0)-P(0,0)-2s/N\le C_Q s^{Q/(Q-4)}
                           \qquad(0<h,s\le1).
 \quad}                                                              \tag{7}
$$
取 $156/7<Q<23$。写 $u=(hM)^{1/Q}$，其中 $M$ 仍为有限体积易平面读数。在 $M\ge u^2$ 且 $0\le s\le u^{Q-4}$ 时，选
$$
        p=u^{Q-8}M^{-2},\qquad
        q=p\max\{1,\ u^{12-Q/2+\delta}/M\}.
$$
$\delta>0$ 充分小。$p/M^4\le u^{Q-20}$，且
$$
        \frac{q}{M^2\sqrt p}
            =\max\{\sqrt p/M^2,\ u^{8+\delta}/M^4\}\le1 .
$$
故可取只依赖 $Q$ 的 $\eta>0$ 满足前提。在 (5) 暂舍 $p^{-\epsilon}$，第一项为 $u^8$，第二项至多为
$$
                u^{7Q/6-28/3-\delta/3} M^{-13/3}
                     \le u^{7Q/6-18-\delta/3}.
$$
第三项中 $\sqrt s\le\sqrt p$，费用至多 $C(M u^{Q/2-4}+u^{8+\delta})$。末项至多 $u^{5(Q-8)/8-1/2}$。选 $\delta$ 使 $7Q/6-18-\delta/3>8$，再取充分小的 $\epsilon$，(5) 化为
$$
     \frac{hM}V\operatorname{Var}\sum_iY_i^2
                   \le C_Q(u^8+M u^7)+o_V(1).
$$
这恰是[缺口估计 (4)](deficit.md#小场的幂)在所需区间上的形式。沿该处先在 $s=0$ 积分再取 $hM=u^Q$ 并于 $M=u^2$ 截断的路径，原样得到 (7)。

本次改进来自高密度只用于异常预测及其信息按异常概率的平方根计费。由[平面交换](exchange.md#结论)，化学势上界中对数的许可指数相应为
$$
          \nu<\frac{\log\lfloor N/2\rfloor}{\log(39/7)} .
$$
这里 $39/7>5$，尚未新增普通自由盒的整数分量数。
