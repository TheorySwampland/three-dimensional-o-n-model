# 连续薄化下固定测试的条件方差自动有上界

**研究推导，待复核。** 用[连续薄化](flow.md)的 $\alpha=N/2$、时间 $t$、$a=\alpha-t$、$r=r(t)$。可把时间区间取到任何 $0<t\le\alpha-2$。用[指定一圈](palm.md)的单圈算子
$$
            T_{a,r}=I+P_{a,r},\qquad
     \mathcal D_{a,r}(b)=\int b^2\,d\lambda_{a,r},\qquad
     \mathcal C_{a,r}(b)=\operatorname{Var}_{a,r} L_b.
$$
$b$ 是不随薄化记录改变的任意实单圈测试。记 $D_0=\mathcal D_{\alpha,\mathbf1}(b)$，$C_0=\mathcal C_{\alpha,\mathbf1}(b)$，$x(t)=E\mathcal C_{a,r}(b)$。

## 结论

对 $D_0>0$ 有
$$
 \boxed{\begin{aligned}
     -x'(t)&=\frac1a E\|T_{a,r}b\|^2_{L^2(\lambda_{a,r})},\\
      x(t)&\le\frac{a C_0 D_0}{a D_0+t C_0}
                      \le \frac{\alpha}{t}\,E\mathcal D_{a,r}(b).
 \end{aligned}}                                                     \tag{1}
$$
首式在几乎处处成立，$x$ 绝对连续。这是对**每个确定测试**的平均矩阵序，不是 $\chi(a,r)$ 的期望上界。第二个不等式的重要之处在于不读 $C_0$，且 $t$ 固定正时没有体积损失。

确实在[无色鞅](flow.md#保留无色部分时的精确常数)中取 $g=L_b$，跳跃差恰为 $T_{a,r}b$。由平方变差得首式。另有
$$
         E\mathcal D_{a,r}(b)=\frac a\alpha D_0,\qquad
         \mathcal C_{a,r}(b)=\langle b,T_{a,r}b\rangle_{L^2(\lambda_{a,r})}.
$$
第一式因为先给定总表后每圈尚未揭露的概率为 $a/\alpha$。于是 Cauchy 给 $-x'\ge\alpha x^2/(a^2D_0)$，从零积分即得 (1)。先取远离零时长的截断测试，再用[单圈粗上界](branch.md#结论)及均方逼近得到一般情形。

第一步即使不用导数也有简证。给定未标记全表后，已揭露部分的 $L_b$ 是对全表的无偏线性抽样乘 $t/\alpha$，抽样误差的方差是 $ta D_0/\alpha^2$。用已揭露部分对全表作最小均方的线性预测，所得误差方差正是 $a C_0D_0/(aD_0+t C_0)$，真正的条件均值只会更好。因此若要求所有无色 $g$ 同时满足
$$
        \operatorname{Var}g\le C_* E\operatorname{Var}(g\mid\mathcal F_t),
$$
则必有
$$
                        C_*\ge 1+\frac{t}{a}\chi(\alpha,\mathbf1).
                                                                    \tag{2}
$$
这一必要条件仅针对全部无色函数，不要求限定的单调平面事件也有这么大的损失。

## 另给一份确定系数的能量比较

在 $2a=d$ 为整数时，令 $A$ 支于原图的实际边，$A_{ij}=J_{ij}b_{ij}/2$，单圈测试 $b(\gamma)=\sum_{e\in\gamma} b_e$。记 $\Xi=U^{\mathsf T} A U$，分别在总图的 $N$ 分量自旋及给定 $r$ 的 $d$ 分量自旋上计算，后者用半径 $\sqrt{r_i}$。令 $W_j=E\Xi_{12}^2$，$j=N,d$，$W_d$ 先给定 $r$。记 $D_{\rm step}$ 为总图上单步平方权重的期望。由[线性边统计 (1)](occupation.md#等价形式)，
$$
  \begin{aligned}
    \mathcal D_{a,r}(b)
                &=2d W_d+D_{\rm step}(r),\\
    \mathcal C_{a,r}(b)
                &=\operatorname{Var}_{d,r}\operatorname{tr}\Xi
                                                    +D_{\rm step}(r),
                \qquad E D_{\rm step}(r)=aD_{\rm step}/\alpha .
  \end{aligned}
$$
故 $E W_d=W_N$，并且
$$
        E\operatorname{Var}_{d,r}\operatorname{tr}\Xi
           \le \frac{a C_0 D_0}{aD_0+t C_0}
                                   -\frac a\alpha D_{\rm step},
       \quad
       D_0=2N W_N+D_{\rm step},
       \quad C_0=\operatorname{Var}_{N}\operatorname{tr}\Xi+D_{\rm step}.
$$
如果只测有非零耦合的固定边，这个式子没有引入许多不同位置的自由测量边。任意有号 $A$ 补极弱边时 $D_{\rm step}$ 可能发散，不能在上式直接略去。

## 为什么还要控制随机测试

在薄化判据的实际应用，测试为
$b(\gamma)=F_a(r-y(\gamma))-F_a(r)$。它读了当前的剩余总时间表，所以 (1) 不能直接代入。固定基底上对前 $m$ 个确定测试用 (1) 后可控制这 $m$ 个对角项之和，仍需避免按有效维数付全额。另一方面，(2) 使得只证明连续薄化过程后半段的平均有界也不足以推出任意无色函数上的小损失。
