# 给罕见报告增权时的反向热流

**条件推导，待复核。** 对[邻场的加权原函数](../exit/gate.md#设定)，说明[双向热同伦](../exit/hodge.md)的反向一段何时仍只用原来的单场二次型。下文所得权允许先在整个表选择似然门槛，也允许在任意边缘上取条件平均。正向拉回还有一项单独的代价。

## 演化

以 $q_0$ 表一张有限维的实际报告律。沿用[有限表热流](../exit/hodge.md#数据和二次型)的高斯卷积与信号矩条件，记
$$
   Y_s=e^{-s/2}Y_0+(1-e^{-s})^{1/2}Z',\qquad q_s=\mathcal L(Y_s),
     \qquad C_s=I+\nabla^2\log q_s .
$$
$Z'$ 独立标准高斯。记 $P_s$ 为此正向平均，$R_s$ 为在 $q$ 下给定 $Y_s$ 后预测 $Y_0$ 上函数的算子。取 $1<p<\infty$ 和 $0<\theta<p-1$，初始权 $w_0$ 可为任意具有正下界和有限上界的函数。令
$$
                 a_s=R_s(w_0^{-1/\theta}),\qquad
                    w_s=a_s^{-\theta}.
$$
例如若 $w_0=(\lambda+p_0/q_0)^{-\theta}$，$p_0$ 为另一概率密度，则 $w_s=(\lambda+p_s/q_s)^{-\theta}$。此例可能无一致正下界，可先令 $a_0$ 有上截断，再用单调极限。

对 $k$ 形式 $u_s$ 取反向方程
$$
       \partial_s u_s=B_s u_s + (C_s-I/2)^{[k]}u_s,\qquad
       B_s=\tfrac12\Delta+(y/2+\nabla\log q_s)\cdot\nabla .
$$

$[k]$ 是对每个槽作用后相加。若原律有[单场二次型 (1)](../exit/order.md#条件)，即
$$
       \int\langle v,C_s^{[k]}v\rangle\,dq_s
         \le \sigma \int |\nabla v|^2dq_s +A(s)\int |v|^2dq_s
$$
对充分小的 $\sigma>0$ 成立，所需小量只依赖 $p,\theta$，则
$$
    \boxed{\quad
        \|u_s\|_{p,w_s q_s}
            \le e^{-ks/2+\int_0^s A(t)dt}\|u_0\|_{p,w_0 q_0}.
             \quad}                                                 \tag{1}
$$
同一演化可用于多个不同的 $p,w_0$。

## 反向的梯度项

由 $a_s$ 的条件平均公式，$\partial_s a_s=B_s a_s$，故
$$
       (\partial_s-B_s)w_s
             =-\frac{1+\theta}{2\theta}w_s|\nabla\log w_s|^2 .
$$
对可微且可积的 $f_s$，分部积分给
$\partial_s\int f_s\,dq_s=\int(\partial_s-B_s)f_s\,dq_s$。
代入 $w_s |u_s|^p$，暂略 $s$。除 $(C-I/2)^{[k]}$ 作用的项外，每个方向 $\partial$ 的贡献为
$$
   - w |u|^{p-2}
       \left[
           \tfrac p2 |\partial u_\perp|^2+
           \tfrac{p(p-1)}2(\partial |u|)^2
            +p\,\partial|u|\cdot |u|\partial\log w
            +\tfrac{1+\theta}{2\theta}(|u|\partial\log w)^2
       \right].
$$
$\partial u_\perp$ 指 $\partial u$ 与 $u$ 正交的部分。后两变量的矩阵行列式为 $p(p-1-\theta)/(4\theta)>0$。

因此负项能以固定正系数支付
$\big|\nabla(w^{1/2}|u|^{p/2-1}u)\big|^2$。
对这个加权向量使用原来 $q$ 的二次型，即得
$$
     \frac d{ds}\int w |u|^p dq
                \le p(A(s)-k/2)\int w |u|^p dq .
$$
积分即为 (1)。在 $u=0$ 的处理可先将 $u$ 增广为 $(u,\sqrt\delta)$，末坐标不动。相同正定式控制 $w^{1/2}(|u|^2+\delta)^{(p-2)/4}u$ 的梯度。负的 $k$ 次数项中多出至多常数乘
$\int w\delta (|u|^2+\delta)^{p/2-1}dq$，它在积分后趋零。

可先对光滑紧支的初始形式和上下有界、常数加紧支光滑函数的 $a_0$ 作计算，解的光滑性与大球截断按[反向有限表](../exit/hodge.md#有限表中的解和交换)。一般有上下界的 $a_0$ 可在这两个界之间分段平滑，按条件平均与支配收敛传递。最后放掉下界为零的权时，对 $a_0$ 用上截断，从而对 $w_0$ 用下截断，在紧支输入下先沿截断去极限。一般输入再按范数逼近。

## 返回同一张表

目标是在 $w_0 q_0$ 下估计正向拉回 $P_s^{(j)}v=e^{-js/2}P_s v$。按条件 Jensen 有
$$
      \|P_s^{(j)}v\|_{p,w_0 q_0}
               \le e^{-js/2}\|v\|_{p,(R_s w_0)q_s}.
$$
故若
$$
           \mathcal M_s=(R_s w_0)
                              (R_s w_0^{-1/\theta})^\theta
$$
一致有界，(1) 的终点形式在返回时不再另付权重。

对一般罕见事件增权，不可仅用两端的普通矩来推出这个条件。例如 $q_0$ 是一维标准高斯，$w_0=1+L\mathbf1_{\{Y_0>R\}}$。给定 $Y_s=y$，$Y_0$ 的条件律为均值 $e^{-s/2}y$、方差 $1-e^{-s}$ 的高斯。在 $y=e^{s/2}R$ 处两边各有一半，故 $\mathcal M_s\ge 2^{-(1+\theta)}L$，即使 $R$ 很大也如此。此例不是两份 XY 似然，只说明简单的条件 Jensen 会损失整个权的幅度。

在二阶且 $0<\theta<1$ 时，还有一个直接的判据。若 $\mathcal M_s\le M$，则
$$
   \|P_s^{(k-1)} d_{q_s}^*u_s\|_{2,w_0q_0}
             \le \sqrt M\,e^{-(k-1)s/2}
                              \|d_{q_s}^*u_s\|_{2,w_s q_s}.
$$
置 $v_s=\sqrt{w_s}u_s$。由[反对易公式](../exit/hodge.md#一次能量估计)，
$$
 \begin{aligned}
    \|d_{q_s}^*u_s\|_{2,w_s q_s}^2
        &\le 2\|d_{q_s}^* v_s\|_{2,q_s}^2
                      +\tfrac12\int|\nabla\log w_s|^2|v_s|^2dq_s\\
        &\le 2\int (|\nabla v_s|^2+k|v_s|^2)dq_s
                      +\tfrac12\int|\nabla\log w_s|^2|v_s|^2dq_s .
 \end{aligned}
$$

反向能量估计在 $\sigma$ 更小后可保留上述两个梯度项的固定正份额。取 $A(s)\ge0$，以 $e^{ks/2-2\int_0^s A}$ 作积因子，保留 $k/2$ 份额。故若 $w_T q_T$ 上有常数 $B$ 的终点二阶同伦，则[原公式 (5)](../exit/hodge.md#分开的两个方向)在 $w_0 q_0$ 下的二阶费用至多
$$
              C_{k,\theta}\sqrt M(B+1)\exp\left(\int_0^T A(t)\,dt\right).
$$
这只是一条充分条件。对[由整表向各交叠条件化的权](../exit/gate.md#设定)尚须求得返回时的改进，或证明较弱的沿实际解的积分界。
