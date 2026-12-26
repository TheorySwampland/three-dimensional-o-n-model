# 由一枚首达活动端读出任意阶的自适应后验

**研究推导，待复核。** 在[首达当前图](shape.md#结论)的三维最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 和可积二荷纪录下工作。仍先保留真首达前缀 $\omega$，在此时的当前图 $q$ 上抽自旋。活动点 $y$、$X=\sqrt2 s_y$、未动侧格盒 $D$ 的全部信号 $Y$、响应 $a$、端点列 $p$ 与二次修正 $d$ 用[零场公式 (1)](defect.md#结论)。本页令 $K$ 含全部颜色，以 $P:\mathbb R^N\to\mathbb R^{N|D|}$ 表在各轴上都嵌入同一列 $p$ 的算子。各参数由前缀确定，先验改动在此之后。

## 结论

可先按 $\exp(b^{\mathsf T}Y)$ 改变先验并逐份归一，$b$ 为前缀可选的任意有界二范数实场。用[可预测报告](stop.md#可预测试验)的记号，在 $[0,T]$ 取
$$
   dO_t=A_tY\,dt+dB_t,\qquad
      S_t=\int_0^t A_s^{\mathsf T}A_s\,ds,\qquad
      h_t=\int_0^t A_s^{\mathsf T}\,dO_s,\qquad
      \|A_s\|_{\rm op}\le1.
$$
$T$ 是任意固定常数，$B$ 是独立标准布朗运动。要求 $A_s^{\mathsf T}A_s$ 逐点块对角且消去同一根实轴 $e$，但 $b$ 可以含 $e$。置
$$
 \begin{gathered}
     K_t=(I+KS_t)^{-1}K,\qquad
     V_t=(I+KS_t)^{-1}P,\qquad
     \ell_t=\operatorname{tr}(P^{\mathsf T} S_t V_t),\\
     m=K_t(h_t+b),\qquad z=V_t^{\mathsf T}(h_t+b),\qquad
     W_t(z)=1+\tfrac d2(|z|^2-\ell_t).
 \end{gathered}
$$
$W_t(z)$ 对全部实 $z$ 和报告历史有统一正下界，允许丢去概率趋零的前缀。记 $\langle\,\cdot\,\rangle_{t,b}$ 为当前图上用截至 $t$ 的资料计算的后验。对每个 $\alpha$，包括 $e$，有
$$
 \boxed{\begin{aligned}
    \langle e^{r^{\mathsf T}Y}\rangle_{t,b}
       &\simeq
       \frac{W_t(z+V_t^{\mathsf T}r)}{W_t(z)}
                   e^{r^{\mathsf T}m+r^{\mathsf T}K_t r/2},\\
    a^{-1}\langle X^\alpha e^{r^{\mathsf T}Y}\rangle_{t,b}
       &\simeq
       \frac{(z+V_t^{\mathsf T}r)_\alpha}{W_t(z)}
                   e^{r^{\mathsf T}m+r^{\mathsf T}K_t r/2}.
 \end{aligned}}                                                      \tag{1}
$$
这里每个固定阶的实际位置张量都用 Frobenius 范数，误差在 $0\le t\le T$ 的上确界依实际试验概率趋零。也有每个有界二范数球上的一致函数值结论。复源仍用双线性平方。对固定 $b$ 的历史，右边对应量也只读此前的同一历史。特别
$$
 \begin{aligned}
    \langle Y\rangle_{t,b}
        &=m+d V_t z/W_t(z)+o_{\Pr}(1),\\
    a^{-1}\operatorname{Cov}_{t,b}(Y,X)
        &=V_t/W_t(z)-d(V_t z) z^{\mathsf T}/W_t(z)^2+o_{\Pr}(1).
 \end{aligned}                                                       \tag{2}
$$
第二行在三、四分量退化为 $V_t+o_{\Pr}(1)$。此处无须给 $a$ 设下界。结论只用一根活动腿，不含两枚活动腿的后验。

## 比较量的有号微分

先用 $b=0$。给定 $\omega$，令 $\gamma$ 为同一规则下纯噪声的历史律。把 $Y$ 换为 $K$ 协方差的中心高斯，记其相对 $\gamma$ 的似然为 $L_t^*$。给该高斯均值另加 $P u$，$u\in\mathbb R^N$，则乘 $e^{r^{\mathsf T}Y}$ 的未归一后验为
$$
    L_t^*
    e^{r^{\mathsf T}m+r^{\mathsf T}K_t r/2}
    \exp\big\{u^{\mathsf T}(z+V_t^{\mathsf T}r)
                         -u^{\mathsf T}P^{\mathsf T} S_t V_t u/2\big\}.
                                                                    \tag{3}
$$
其实固定观测后，原信号的似然只是 $\exp(h_t^{\mathsf T}Y-Y^{\mathsf T}S_tY/2)$，故即使 $K$ 奇异也可平移后作高斯积分。分别以 $1+(d/2)\Delta_u$ 和 $\partial_{u_\alpha}$ 作用在 (3) 后于零取值，得到 (1) 的两个分子乘 $L_t^*$。这种微分比较不要求 $P u$ 在 $K$ 的像空间中。

由[零场限制 (2)](defect.md#结论)，
$$
      (d/2)\ell_t \ \le\
          \frac{T\|K\|_{\rm op}}{1+T\|K\|_{\rm op}}+o_{\Pr}(1)
$$
一致于 $S_t\preceq T I$。确实 $S_t(I+K S_t)^{-1}$ 在半正定序下递增，正定时写成 $(S_t^{-1}+K)^{-1}$，再由连续性。用 $TI$ 即回到[全色下界](shape.md#全色报告的传递)。故以后可在一开始限制到有正下界的前缀。

在 $\gamma$ 下看未归一的实际矩，即把 (1) 左边乘零场当前图似然 $L_t$，其第 $j$ 阶导数张量记为 $U_j$。同样把上述比较分子乘 $L_t^*$ 的导数张量记为 $U^*_j$。两种系列逐个满足
$$
       dU_j=U_{j+1} A_t^{\mathsf T}\,dO_t,\qquad
       dU_j^*=U_{j+1}^* A_t^{\mathsf T}\,dO_t                       \tag{4}
$$
在末槽收缩。实际式先固定 $Y$ 对指数似然用 Itô。高斯式先固定平移量，再对 (3) 求导，每份有限维中在有界 $h_t$ 和有界时间内均可按高斯积分微分，随后放开局部化。这样无需先知道当前图的后验均值。

## 对全部阶共用一次停止

真实历史 $\mathbb P$、匹配高斯历史和 $\gamma$ 三者互相一致绝对连续，始终包括同一份前缀边缘。事实上对全精度 $T I$，[报告密度 (1)](shape.md#结论)给出 $\mathbb P$ 与匹配高斯的相互一致绝对连续性，用 $W_T$ 的下界及高斯下二阶矩界即可。高斯与纯噪声之间用 $\|K\|_{\rm F}\lesssim1$，两个方向的密度均有一个严格高于一次的矩。自适应历史的比较由[补足精度](stop.md#空轴及外端列)得到。由此在三种概率下
$$
           \sup_{t\le T}(|\log L_t|+|\log L_t^*|)
                           \quad\text{紧}.
$$
对似然及其倒数分别在相应参考律下用非负鞅极大不等式即可。$m,z$ 的全程范数也紧。事实上在 $\gamma$ 下 $Kh_t$ 和 $P^{\mathsf T}h_t$ 的二次变差的迹至多 $T\|K\|_{\rm F}^2$ 和 $T\|P\|_{\rm F}^2$，$P$ 在初始紧。再用 $\|(I+K S_t)^{-1}\|_{\rm op}\le1+T\|K\|_{\rm op}$ 和 $z=P^{\mathsf T}(h_t-S_t m)$。

用[端点列 (2)](column.md#结论)的自适应版，当前后验的空轴核 $G_t$ 和外端列 $a^{-1}k(t)=a_t p(t)/a$ 有
$$
            \sup_{t\le T}
              \left(\|G_t\|_{\rm F}+\|k(t)\|/a\right)
                                   \quad\text{紧}.
$$
于是 $\|\langle Y\rangle_{t,0}\|$ 和 $|\langle X\rangle_{t,0}|/a$ 的全程上确界也紧。确实它们来自 $\mathbb P$ 的向量鞅，创新系数分别为当前协方差和除以 $a$ 的活动腿协方差，再乘 $A_t^{\mathsf T}$。系数平方和由[空轴中心矩 (1)](spareaxis.md#结论)至多为 $C_N(\|G_t\|_{\rm F}^2+\|k(t)\|^2/a^2)$。先停在后者越过固定大门槛以前，用鞅等距和 Doob，再放开门槛即可。

将全部上述紧量连同 $d,\|P\|_{\rm F}$ 以同一门槛 $M$ 停止。初始量超出或 $W_t$ 预定下界失效的前缀、在零时已超出的情形都忽略，在下述均方计算中以同一初始指示乘两列。对其余前缀记停时为 $\sigma\le T$。每个 $j\ge0$ 和两列均有
$$
      \sup_{t\le\sigma}(\|U_j\|_{\rm F}+\|U_j^*\|_{\rm F})
                        \le C_M^{j+1}\sqrt{j!}.
                                                                    \tag{5}
$$
实际矩由空轴中心矩界后加回均值得到。比较项由 (3) 微分后的多项式乘高斯矩，利用 $\|V_t\|_{\rm F}\le C_M$、$\|K_t\|_{\rm F}\le\|K\|_{\rm F}$，吸收选出至多两槽的多项式费用即可。

令 $F_j(t)=\mathbb E_\gamma\sup_{v\le t}
            \|U_j(v\wedge\sigma)-U_j^*(v\wedge\sigma)\|_{\rm F}^2$。
由 (4) 及 Doob，
$$
       F_j(t)\le 2F_j(s)+8\int_s^t F_{j+1}(v)\,dv
                                 \qquad(0\le s\le t\le T).
$$
$F_j(0)\to0$ 由[先验全位置张量 (1)](defect.md#结论)和 (5)。若 $F_j(s)$ 对全部固定 $j$ 趋零，迭代 $l$ 次后有
$$
       \limsup_R F_j(t)\le
         \frac{8^l(t-s)^l}{l!}(j+l)!\,C_M^{2(j+l+1)} .
$$
故取 $8 C_M^2(t-s)<1$ 再令 $l\to\infty$，用固定段数就覆盖所有时刻。零次无外端给 $L_t-L_t^*W_t(z)\simeq0$。在停止前取商，再放开 $M$，即得 (1) 在 $b=0$ 下的张量版本。

## 统一加入实场

在 (5) 中先用指数平移 $r\mapsto b+r$，任意固定 $j$ 阶的尾由
$$
             \sum_{l\ge l_0} C_M^{j+l+1}
                          \frac{\sqrt{(j+l)!}}{l!}\|b\|^l
$$
控制。故未归一的张量比较在每个有界二范数球上仍然成立。由 (3) 代入 $b+r$ 再除以无活动腿的 $b$ 值，正得 (1) 的表达式。其中比较分母为 $L_t^* W_t(z)$ 乘零场高斯后验配分，在停止前由下方控制。取商得到所求，微分一阶及定心即 (2)。

最后，由[空轴中心矩](spareaxis.md#结论)在零时的界，在 $\|G_0\|_{\rm F}\le M$ 的前缀上对 $\exp(2b^{\mathsf T}Y)$ 有统一均值上界。先验归一分母至少一。故预加 $b$ 后真实历史的密度在这些前缀上有统一二阶矩，按先限 $M$ 再放开的次序，结论在预加实场的历史概率下也成立。
