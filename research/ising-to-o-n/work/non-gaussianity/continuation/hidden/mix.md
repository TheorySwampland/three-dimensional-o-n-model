# 只看余图内的端点转移与分割

**研究推导，待复核。** 沿[追加独立对](append.md)及[方向判据](label.md#观测和判据)，$N=3,4$，主窗亏损 $d=\tau^2\to0$，有二点平方尾，使用同一极点子列。不要求 W 或可积二荷纪录。本页的两个充分条件都容许余图二点核和原二点核之间存在起伏。

## 两个检验

对 $\mathcal B_s$ 走完后的实际余表 $a$，省略上标，写
$$
   \gamma(i,j)=\frac{v_i K^a_{ij} v_j}{V_a},\qquad
   r_i=\sum_j\gamma(i,j),\quad P_i(j)=\frac{\gamma(i,j)}{r_i},
       \qquad \kappa(i,j)=\frac{\gamma(i,j)}{r_i r_j}.
$$
只在 $r$ 的支撑上工作。这里 $\gamma$ 是**余图**的一对端点概率，和[初图独立取点](../space/bridge.md#单层试验)的记号不同。定义重叠
$$
     H(i,j)=\sum_w \min(P_i(w),P_j(w))
             =1-\|P_i-P_j\|_{\rm TV},
 \qquad
     b_D(\epsilon)=\inf_{\epsilon\le r(S)\le1-\epsilon}
                  \sum_{i\in S,j\notin S}r_i r_j D(i,j) .
$$
空集族取下确界一。$D$ 将取 $H$ 或 $\kappa$。以下概率收敛和紧性都在每个正紧区间内对 $s$ 均匀抽样，再抽 $\mathcal B_s$，需要一对点时再按 $\gamma$ 抽 $(I,J)$。也可对几乎处处固定 $s$ 分别验证。称 $D$ 通过分割检验，若每个 $0<\epsilon<1/2$ 都有
$$
                 \lim_{\delta\downarrow0}\limsup_R
                          \Pr\{b_D(\epsilon)<\delta\}=0 .           \tag{1}
$$
最坏的集合可依赖整张余图。

如下任一组条件都推出精确压力 $\rho=0$。

* $H$ 通过 (1)，且 $\sqrt\tau\,\kappa(I,J)\to0$ 依概率。
* $\kappa$ 通过 (1)，且 $\kappa(I,J)$ 紧。

后一组只要求一条余图桥的端点联合密度在自身取样下紧，以及没有两块各占固定端点质量、彼此转移趋零的分割。既不要求 $r$ 逼近 $v^2$，也不要求二点核逐项接近原图。第一组则容许密度随图增长到 $o_{\Pr}(d^{-1/4})$。未证临界余图通过这些检验。

## 打乱的独立对

先在任一有限空间上固定对称概率 $\gamma$。抽 $k$ 对独立样本并在正负两列内分别均匀排列，得 $G$。记 $L_1$ 为交换两列首槽的映射。以下说明为何上面的条件使 $\|G-L_1G\|_{\rm TV}$ 小。首槽来自同一对的情形单独付 $1/k$。否则两首槽 $a,b$ 独立取 $r$，另有一枚负端取 $P_a$、一枚正端取 $P_b$。其余 $n=k-2$ 对仍独立取 $\gamma$，与这两枚单端按各列均匀打乱。对交换像，两个单端的分布改为 $P_b,P_a$。

用绝对值不超过一的任意测试比较两种律。先固定 $a,b$ 及另一枚单端，把待换的一枚记为 $y$。写 $F_y$ 为测试经随机排列平均后的值，它仍依赖 $n$ 对样本。令
$$
    f(y)=\mathbb E F_y,\qquad f_y(w,z)=
         \mathbb E[F_y\mid\text{第一对为 }(w,z)] .
$$
以待换的是负端为例。这里条件式可直接用插入固定点来定义。按排列对称性 $f_y(w,z)=f_z(w,y)$。又
$$
         \sum_{w,z}\gamma(w,z)|f_y(w,z)-f(y)|^2\le 1/n ,
$$
因为在 $n$ 个独立坐标上分别向只依赖单个坐标的中心函数投影，投影正交且各自范数相同。现在
$$
  r_y r_z H(y,z)=
       \sum_w\min\{ r_y\gamma(w,z),r_z\gamma(w,y)\}.
$$
插入相等的两个条件均值，并对两种误差分别用右边的一个上界，得到
$$
       \mathcal E_H(f)=\tfrac12\sum_{y,z}r_y r_z H(y,z)
                                   |f(y)-f(z)|^2\le 2/n .           \tag{2}
$$
正端的情形相同。于是定义
$$
       A_n(i)=\sup_{|f|\le1,\ \mathcal E_H(f)\le 2/n}
                                         |P_i f-r f|,
$$
便有
$$
                \|G-L_1G\|_{\rm TV}\le 1/k+4\sum_i r_i A_n(i).
                                                                    \tag{3}
$$
逐枚替换时测试可能依赖 $a,b$ 和另一枚单端，故上确界须在 $i$ 已知后取。这里没有用固定测试的收敛去替代自适应选择。

## 从转移重叠到自适应测试

若 $\sqrt\tau\,\kappa(I,J)\to0$，可选确定 $k\to\infty$，$k^2\tau\to0$，使 $\kappa(I,J)/n\to0$ 依概率。确实将 $\sqrt\tau\,\kappa$ 除以足够慢趋零的数仍依概率趋零，以该数乘 $\tau^{-1/2}$ 取整即可。逐个紧区间选 $k$ 就够。

令 $m_n$ 为 (2) 的测试类中 $\operatorname{Var}_r f$ 的上确界。在 $H$ 通过 (1) 时，$m_n\to0$ 依概率。若方差至少 $\alpha>0$，独立两点满足 $f(y)-f(z)\ge\sqrt\alpha$ 的概率至少 $\alpha/8$，由平方差期望至少 $2\alpha$ 和对称性即得。按步长至多 $\sqrt\alpha/4$ 在 $[-1,1]$ 上放固定网格，必有一个阈值将两边质量都分到至少 $c_\alpha>0$。更精确地，在某个长度至少 $c_\alpha$ 的阈值区间中始终如此，因上述点对中必有固定正比例跨越同一小区间。对阈值积分穿越量，得
$$
    c_\alpha b_H(c_\alpha)\le
     \tfrac12\sum_{y,z} r_y r_z H(y,z)|f(y)-f(z)|
                     \le \sqrt{\mathcal E_H(f)} .
$$
这与 (1)、(2) 合起来给出断言。

再写 $h_y=\sum_z r_z H(y,z)$。若 $I\sim r$，则 $1/h_I$ 紧。事实上 $h_y\ge r_y$。若 $h_y<\delta$ 的点总质量至少 $\alpha<1/2$，则在其中可逐点取到质量在 $\alpha/2$ 和 $\alpha$ 之间的集合，只须 $\delta<\alpha/2$。此集合给 $b_H(\alpha/2)\le\delta$。用 (1) 即得。

对每枚 $y$，由 $H\le1$，
$$
 h_y|f(y)-rf|^2
      \le 2\sum_z r_z H(y,z)|f(y)-f(z)|^2+2m_n .
$$
在 $h_y\ge\delta,\ \kappa(i,y)\le T$ 上按 $P_i$ 积分，第一项相对于 $r$ 最多多付 $T$，第二项直接付 $2m_n$。所以
$$
    A_n(i)\le
       2P_i\{h_y<\delta\ \text{或}\ \kappa(i,y)>T\}
                   +\sqrt{(8T/n+2m_n)/\delta} .
$$
取 $T=o(n)$ 趋于无穷且 $\Pr\{\kappa(I,J)>T\}\to0$。按 $r_i$ 求和，再平均余图并放开 $\delta$，由 $m_n\le1$ 得 (3) 的期望趋零。对 $x$ 的正紧矩形积分只需把 $s=x_A+x_B$ 换元，密度有界。按[追加试验](append.md#条件独立抽样)，原 $P_x$ 与交换像的积分总变差也趋零。展示时再加公平硬币，第一对方向的条件偏差绝对值之均值正是这个距离，见[方向预测](label.md#回到方向预测)。第一组条件遂推出 $\rho=0$。

## 只检查原转移的分割

这里用到 $\gamma$ 来自协方差，$P$ 在 $L^2(r)$ 上为非负自伴收缩，故 $P^2\preceq P$。对于任一集合 $S$，
$$
  \sum_{i\in S,j\notin S}r_i P_i(j)
     \le \sum_{i\in S,j\notin S}r_i (P^2)_i(j).
$$
右边可按中间点 $w$ 写成 $r_w P_w(i)P_w(j)$ 的和。去掉 $\kappa(w,i)$ 或 $\kappa(w,j)$ 大于 $T$ 的项，总损失至多 $2\gamma\{\kappa>T\}$。保留的部分至多
$T\sum_{i\in S,j\notin S}r_i r_j H(i,j)$，因为两数都不超过 $T$ 时其积至多 $T$ 倍最小值。于是若第二组条件成立，先排除 $b_\kappa(\epsilon)$ 过小的少量样本，再用紧性选足够大的固定 $T$，以 Markov 控制给定余图的尾质量，就得 $H$ 通过 (1)。这证完第二组条件。

特别若 $\rho\ne0$，则在某个正紧区间上，或有一条余图桥携带不紧的相对端点密度，或有正概率出现上述两块之间的转移瓶颈。后一项允许分割依赖已读桥。下一篇[固定观测的界](cov.md)解释了这一区别。这里所得仍是精确压力的充分条件，未针对已得的主项给出矛盾。
