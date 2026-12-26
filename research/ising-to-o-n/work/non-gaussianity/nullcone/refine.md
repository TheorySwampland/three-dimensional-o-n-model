# 用任意小的平均 Fisher 信息拆成有 Poincaré 界的组

**研究推导，待复核。** 这是[条件均值分组](group.md)中允许的分解。对任意有界位移的正态混合，只给组内 Poincaré 常数一个大的多项式上界，就可以令平均的相对 Fisher 信息小于任意指定负幂。这样可将角速度条件放在很弱的附加记录下，不必另证所有条件测度上的谱隙。

## 有限维引理

设 $p$ 是 $\mathbb R^n$ 上标准正态加独立位移的分布，位移模长至多 $C_0\sqrt n$。写
$$
        I(q\mid p)=4\int\left|\nabla\sqrt{dq/dp}\right|^2dp
$$
为相对 Fisher 信息，不绝对连续或没有相应弱导数时取无穷。则对 $L\ge8$ 存在一份概率分解 $p=\int p_a\,d\lambda(a)$，满足
$$
   \boxed{\qquad C_P(p_a)\le L\quad\lambda\text{ 几乎处处},\qquad
             \int I(p_a\mid p)\,d\lambda(a)\le C n/L .
      \qquad}                                                        \tag{1}
$$
常数只依赖 $C_0$，$C_P$ 为欧氏梯度的 Poincaré 常数。分解可随可测的混合律作可测选择。

### 熵预算

对任一有限分解 $p=\sum_a p_a\lambda_a$，由标准高斯对数 Sobolev 界，
$$
 \sum_a\lambda_a D(p_a\Vert p)
        \le\sum_a\lambda_a I(p_a\mid p)+ C_0^2 n.                   \tag{2}
$$
确实以 $\gamma$ 记标准高斯。左边等于 $\sum_a\lambda_a D(p_a\Vert\gamma)-D(p\Vert\gamma)$，而
$$
        D(p_a\Vert\gamma)\le I(p_a\mid\gamma)/2
                 \le I(p_a\mid p)+ C_0^2 n ,
$$
因为 $\nabla\log(dp/d\gamma)$ 是位移的条件均值。这里的高斯不等式也可直接对标准 Mehler 半群积分得到。密度比 $f$ 的熵沿该半群的负导数是 $\int|\nabla Q_t f|^2/(Q_t f)\,d\gamma$，由梯度交换及 Cauchy 至多为 $e^{-2t} I(f\gamma\mid\gamma)$，积分即可。可在光滑有界且有正下界的密度比上先做，再截断逼近。

### 一枚二值记录

给定记录历史，当前后验记为 $q$。若已有 $C_P(q)\le L$ 则停止。否则取光滑有界测试 $f$，$q f=0$ 且
$$
                         L\int|\nabla f|^2dq<\int f^2dq .
$$
可从可数的稠密紧支测试中选第一个违反项再减均值。令 $b>0$ 只依赖该项原来的上确界范数，使 $|b f|\le1/2$。以各半权把 $q$ 分成 $q_\pm=(1\pm b f) q$。在 (2) 的左侧，按该历史的单位概率计，平均增加
$$
       \tfrac12\int [(1+b f)\log(1+b f)+(1-b f)\log(1-b f)]\,dq
                          \ge b^2 q(f^2)/2 .
$$
右侧 Fisher 信息的平均增加是
$$
           \int\frac{b^2|\nabla f|^2}{1-b^2 f^2}\,dq
                         \le 4 b^2 q(f^2)/(3L).
$$
交叉项逐点相消。由此每个有限阶段平均信息至多为平均熵的 $8/(3L)$ 倍。与 (2) 合用，平均熵至多 $C n$，平均信息至多 $C n/L$。

### 极限

令 $a$ 为整串独立公平符号，已停止的分支继续不变。有限步后验相对 $p$ 的密度在 $d\lambda(a)dp(y)$ 上是非负鞅，初值一。熵有界给一致可积性，故收敛到一份密度，近乎处处的 $a$ 下给出总质量一的 $p_a$。其重心仍为 $p$。对几乎每个 $a$，有限步后验在全变差中趋于 $p_a$，因为密度几乎处处收敛且质量相同。平方根在 $L^2(p)$ 中收敛，梯度范数下半连续和 Fatou 给 (1) 的信息界。

若某条极限分支还有严格违反项，取其第一个编号 $j$。此后每一步都在不超过 $j$ 的编号中选择。在前面选取编号时，把宣布违反的门槛设成同时要求方差大于给定的正有理数，测试连同门槛一起枚举。令这里的 $j$ 也包括门槛。则前 $j$ 项的门槛及所用 $b$ 都有共同正下界。故此分支逐步的条件熵增量之和发散，与其积分有限矛盾。全部选择、密度乘积及极限均可测。

## 条件旋转速度

取[幂尺度判据 (1)](group.md#结论)的整色割面。任给固定 $B>3$，略过有限个小边长，对所有 $\sigma,t$ 取 (1) 中 $L=l^B$ 的分解。在该文的 $D_l$ 中可以把所有组都当作好组。为区分附加记录的两种影响，令 $v=Jy$，$\chi$ 为在 $|y|\le H l$ 时为一、$|y|\ge 2H l$ 时为零的光滑径向函数，$0\le\chi\le1$，$H$ 为充分大的固定数。写
$$
       S_p=-p^{-1}\operatorname{div}(p\,\chi v),\qquad
              S_{p_a}=-p_a^{-1}\operatorname{div}(p_a\,\chi v).
$$
后者按弱分部取，零密度集填零。由于 $\chi$ 径向，
$$
 \boxed{\quad
       \int\!\int |S_{p_a}-S_p|^2dp_a\,d\lambda(a)
               \lesssim l^{4-B},\qquad
               \int S_p^2dp\lesssim l\log(2l).
       \quad}                                                       \tag{3}
$$
第一式由 $|\chi v|\le 2H l$ 和 (1)，第二式由[角度得分](speed.md#角度得分)。没有用相对熵很小代替相对 Fisher 信息很小。

因此只须对这些后验的旋转速度平方证明平均的 $O(l^{2-\delta})$，$\delta>0$，就可得到 $g(\mu)=O(\mu^{2+\epsilon})$。也可把速度中的 $v$ 换成 $\chi v$，因为在 $a$ 上取平均后远尾费用就是原正态混合的指数尾。这里的组内 Poincaré 上界较大，直接用它乘 (3) 不能给所需的速度下降。特别没有证明分组平均的速度接近原速度。
