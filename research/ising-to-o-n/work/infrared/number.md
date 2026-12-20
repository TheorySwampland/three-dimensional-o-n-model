# 把两条受场轴换成穿层次数

取[中段球面输运](hodge.md)式 (4) 的场。下面构造一种正概率截面，使两边严格条件独立。截面在 $T,U$ 两轴只读跨过截面的整数次数，其余轴用[层间布朗桥](../center-kernel/heat.md)。转动左端场时有两项，一项对桥位置求导，另一项把 $T$ 次数加一。两项的正权总和都是相邻层上的实际 $T$ 磁化。右端有对称公式。尚缺次数变动的代价与层预测耗散之间的一致比较。

## 正截面

有限柱每层的横截面用 $I$ 编号，相邻层同编号之间的指数为 $\beta s_{k,i}\cdot s_{k+1,i}$，$\beta>0$。同层边也是非负的点积作用。取三条正交轴 $T,U,Y$，场在它们上的投影为 $bLT+bRU$，其中 $b>0$，$L,R$ 是分别支在所研究截面左方和右方的非负系数。记
$$
 F=L\cdot Y,\qquad H=R\cdot Y,\qquad
 \gamma=\mathbb E(FH),\qquad m_{k,i}=\mathbb E T_{k,i}.
$$
写 $s=(z,v)$，$z=(T,U)$，$v$ 含 $Y$。将所有边上 $T,U$ 分量的指数以及 $bL\cdot T+bR\cdot U$ 的指数按次幂展开，再对各点两组符号取平均。给定所有 $v$ 和 $|T|,|U|$，每个点只要求接触的总次数分轴为偶，这里端场也计入次数。余下权均非负。因而这是 $v,|T|,|U|$ 与全部次数的概率表示，不读两组符号的观测保持原律。

对 $v$ 的层间作用用高斯分解。若时间为 $t=k+s$，$0<s<1$，令
$$
 a=\sqrt{\beta(1-s)/s},\qquad c=\sqrt{\beta s/(1-s)},\qquad
 g=a v_k+c v_{k+1}+\xi ,
$$
$\xi$ 独立标准正态。不同时间可以按同一条布朗桥联合抽取。这是把时长一步、扩散系数 $1/\beta$ 的桥乘以 $\sqrt{\beta/(s(1-s))}$。因为 $|v_{k,i}|$ 不固定，用热核串接时需在两个整数端各补权 $\exp(\beta |v_{k,i}|^2/2)$。

记本步全部竖边的 $T,U$ 次数为 $d=(d_i^T,d_i^U)_{i\in I}$。在时刻 $t$ 只看 $(d,g)$，左右严格条件独立。事实上所有余下次数权和桥权都分成左右两份，点的偶数条件也已分别落在一侧。在整数时刻取状态为 $v_k$ 和上一截面进入各点的两组次数。此时同层边和下一截面次数归右，绝对坐标 $|T_k|,|U_k|$ 也归右。故沿柱仍是马尔可夫链。

为给出公式，令 $d\mu_-,d\mu_+$ 是删除本步所有竖边后两侧的原球面权，不归一。对每个 $d$ 取
$$
 \begin{aligned}
 p_d(g)&=\int z_k^d
          e^{a g\cdot v_k-a^2 |v_k|^2/2}\,d\mu_- ,
 &q_d(g)&=\int z_{k+1}^d
          e^{c g\cdot v_{k+1}-c^2 |v_{k+1}|^2/2}\,d\mu_+ .
 \end{aligned}
$$
多重幂为各点各轴幂之积。写 $p_d^F,q_d^H$ 表示再插入 $F,H$。把各半柱的两组符号单独求和得 $p_d,q_d\ge0$，且 $q_d=0$ 当 $\sum_i d_i^T$ 为奇数，$p_d=0$ 当 $\sum_i d_i^U$ 为奇数。相应的带插入分子在分母恒零时也恒零。写
$$
  \lambda_d=\prod_{i,\alpha}\beta^{d_i^\alpha}/d_i^\alpha!,\qquad
  \int_* B=\frac1Z\sum_d\lambda_d\int B_d(g)\,d\varphi(g),
$$
其中 $Z$ 是原图配分，$\varphi$ 为标准高斯律。则
$$
 \begin{gathered}
   \mathbb E_t B=\int_* p_d q_d B_d,\qquad
   A_d=p_d^F/p_d,\qquad C_d=q_d^H/q_d,\\
   x(t)=\mathbb E_t A^2,\qquad y(t)=\mathbb E_t C^2,\qquad
   \mathbb E_t AC=\gamma .
 \end{gathered}                                                       \tag{1}
$$
$A,C$ 在合法状态上正是两侧条件预测，零分母处不规定值。高斯积分使用 $ac=\beta$ 即得第一式。由嵌套的未来和过去资料，$x$ 不增、$y$ 不减，允许在整数处有跳变。非整数时[热核耗散](../center-kernel/heat.md#一连续切口)逐个固定 $d$ 使用，给出
$$
    -x'(t)=\frac{\mathbb E_t|\nabla_g A|^2}{s(1-s)},\qquad
     y'(t)=\frac{\mathbb E_t|\nabla_g C|^2}{s(1-s)}.                   \tag{2}
$$
各步内 $d$ 的分布与 $s$ 无关。闭子段上由有界自旋和条件协方差公式可对 $d$ 的平均逐项微分。

## 转动的两项

在 $d$ 上令 $e_i$ 表示把第 $i$ 个 $T$ 次数增加一，$\partial_i$ 表示 $g_i$ 在 $Y$ 方向的偏导。记
$$
  W_{di}=p_{d+e_i}q_d,\qquad V_{di}=p_d q_{d+e_i},\qquad
  S_k=\sum_i(m_{k,i}+m_{k+1,i}).
$$
有
$$
           \int_* W_{di}=m_{k,i},\qquad
           \int_* V_{di}=m_{k+1,i}.                                  \tag{3}
$$
这正是原图在其中一侧插入一个 $T$。$W$ 只读 $T$ 总次数为偶的状态，$V$ 只读 $T$ 总次数为奇的状态。

对全部 $d$ 定义光滑测试 $B_d(g)$，含原截面读不到的奇数总次数。先假设测试和一阶导数一致有界。则
$$
 \boxed{\quad
 \begin{aligned}
 b\,\mathbb E_t[A B]
  ={}&\int_*\sum_i (aW_{di}+cV_{di})\partial_i B_d\\
     &+\int_*\sum_i
       (a p_{d+e_i}\partial_i q_d+c q_{d+e_i}\partial_i p_d)
                        (B_d-B_{d+e_i}).
 \end{aligned}\quad}                                                 \tag{4}
$$
右端整体与测试在奇数总次数上的延拓无关。

证明时在左半柱同时转动，取导数 $D Y=T,D T=-Y$。单独的 $T$ 场给 $-bF$，于是
$$
 b p_d^F
   =\sum_i\left[
         a(g_i^Y-\partial_i)p_{d+e_i}
              -\frac{d_i^T}{a}\partial_i p_{d-e_i}
          \right],
$$
负下标项取零。右半柱得到相同等式，左端为零，$a,p$ 换成 $c,q$。左式乘 $q_d B_d$，右式乘 $p_d B_d$ 后相加，取 $\int_*$。$g_i^Y-\partial_i$ 是 $\partial_i$ 的高斯伴随，负下标项用
$\lambda_{d+e_i}(d_i^T+1)/a=c\lambda_d$
及互换式改编号，恰得 (4)。这些操作绝对可积，因为次数按阶乘求和，$g$ 依赖只有有界系数的指数和一次因子。

按半柱的符号求和可得
$|\partial_i p_d|\le a p_d,\ |\partial_i q_d|\le c q_d$。设
$$
 {\cal D}_t(B)=
  \int_*\sum_i\Big[
     (a^2 W_{di}+c^2 V_{di})|\partial_i B_d|^2
      +\beta^2(W_{di}+V_{di})|B_d-B_{d+e_i}|^2\Big].
$$
由 (3)、(4) 及 Cauchy，
$$
              b^2|\mathbb E_t[A B]|^2
                     \le 2 S_k\,{\cal D}_t(B).                        \tag{5}
$$
取 $B=A$ 于合法状态，定义 $D_A(t)$ 为允许任意其它值的此类延拓中 $\mathcal D_t$ 的下确界。延拓类非空，可在其余状态取零，因 $\nabla A$ 由左柱条件协方差表示而一致有界。于是 $b^2x(t)^2\le 2 S_k D_A(t)$。

## 实际柱上的必要条件

在[式 (6) 的样本](hodge.md#两个不同平面的整体旋转)上，取中段内部一个非整数截面 $h$，到中段两端均相距至少 $c_0 n$。由 (1)，$\max(x(h),y(h))\ge\gamma$。两轴同时展开的用处是这两个预测对应同一截面。

若 $x(h)\ge\gamma$，在中段左半取 $[k+1/4,k+3/4]$ 的并 $J$，只取所在整步都在中段内且在 $h$ 之前的区间。由 (5)、Cauchy 和中段总响应界，
$$
 \begin{aligned}
 b|J|&\le \bigg(2\int_J S_{\lfloor t\rfloor}dt
                     \int_J \frac{D_A(t)}{x(t)^2}dt\bigg)^{1/2},\\
 \int_J \frac{D_A(t)}{x(t)^2}dt
     &\ge c\,\frac{b_n}{\gamma},\qquad
 \int_J\frac{-x'(t)}{x(t)^2}dt\le \frac1{\gamma}.                     \tag{6}
 \end{aligned}
$$
第二行右式只用单调性和 (2)。为免延拓下确界的可测性问题，亦可在每个时间选用同一显式延拓来读下界。确切地，零延拓以外只改变有限个 $d$ 上的紧支光滑函数，就能逼近任一允许的延拓。先截去次数尾，再用光滑截断去掉高斯尾，误差由一致有界性和 (3) 消去。对各紧支部分再用 $C^1$ 的可数稠密子集，即得可测的下确界。

若 $y(h)\ge\gamma$，改取右半中段，交换两侧和 $T,U$，用 $y'$ 代替 $-x'$，同样得到 (6)。所以只要在两侧各能控制 (6) 左侧至 $O(1/\gamma)$，就能排除异常。也允许比较相邻整步的耗散和整数跳变。这里没有假定次数比 $p_{d+e_i}/p_d$ 有统一上界，或把奇数状态当成原图有正概率的状态。
