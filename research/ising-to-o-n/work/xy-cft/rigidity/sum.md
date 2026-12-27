# 任意次数的慢步与其余步可以交替求和

**研究推导，待复核。** 在[共同延拓](extension.md)的无非磁三次正底片内。下述估计只用[带距离误差的弱原函数 (1)](primitive.md#结论)，不再假设实际速度对到聚点集距离有某个幂下界。可以预先指定任意 $M\ge 2$ 和 $A>0$，随后选所用次数及较小的非空开片。

## 绝对长度

称满足 $w_i\ge2s_i$ 的为有效步。分为两类
$$
 \mathcal P_M=\{i:w_i\ge 2s_i,\ w_i\ge\rho_i^M\},\qquad
 \mathcal S_M=\{i:w_i\ge 2s_i,\ w_i<\rho_i^M\}.
$$
晚期访问 $[a,b]$ 的全部步都在上述小片的实际邻域内。则对任意固定 $0<\lambda<1$，
$$
 \boxed{\quad
      \sum_{i\in[a,b)\cap\mathcal P_M}
                    \rho_i^{-\lambda}w_i
        \le o_{a\to\infty}(1)
              + C\sum_{i\in[a,b)\cap\mathcal S_M}\rho_i^A w_i .
       \quad}                                                       \tag{1}
$$
小量与 $b$ 无关。$M,A,\lambda$ 先固定。$\rho_i$ 是柱到同片**全部聚点柱**的距离，$w_i$ 是真实散度包络加可和时间尾。有效步有 $0<w_i\le C\rho_i^2$，由[最近聚点检测](extension.md#固定端之间的-taylor-余项)的 $l=1$ 证明直接得到。

特别地，若有一列这样的访问，两端柱极限不同，则 $\sum_{\mathcal S_M}w_i$ 的下极限严格正，且
$$
       \frac{\sum_{\mathcal P_M} w_i}{\sum_{a\le i<b} w_i}
                              \longrightarrow 0 .                   \tag{2}
$$
只须用 $\sup_{[a,b]}\rho_i\to0$、$|u_i|\le Cw_i$ 和 $\sum_{i\ge a}s_i\to0$。这控制各类步贡献的绝对长度，未把总长度当作端点差。

## 对原函数取带截断的幂

取
$$
   \alpha=\frac{1-\lambda}{M+1},\qquad
       L\alpha>A+1,\qquad m>L+A+2
$$
且 $m,L$ 为整数，取到 $m$ 的[弱原函数](primitive.md)。对 $z\in\mathbb R$ 和 $r\ge0$ 定义
$$
        h(z,r)=\operatorname{sgn}(z)
                    \big((|z|+r^L)^\alpha-r^{L\alpha}\big).
$$
显然 $|h|\le |z|^\alpha$，关于 $z$ 一致为 $\alpha$ 阶 Hölder，且对 $r>0$，
$$
      \partial_z h=\alpha(|z|+r^L)^{\alpha-1},\qquad
      |\partial_r h|\le L\alpha r^{L\alpha-1}.
                                                                    \tag{3}
$$
后一个上盖与 $z$ 无关。把 $r$ 取为 $\rho$，可以在 $z$ 过零时仍使用 (3)。

从 $(U_i,\rho_i)$ 到 $(U_{i+1},\rho_{i+1})$，先变 $U$ 再变距离。对有效步，$|\rho_{i+1}-\rho_i|\le |u_i|\le Cw_i=O(\rho_i^2)$，故第二项的绝对值至多 $C\rho_i^A w_i$。对第一项分两种情形。

* 在 $\mathcal P_M$ 上，由[原函数的证明末式](primitive.md#保留距离的余项)，$U_{i+1}-U_i\ge c w_i^2$。使用的是有效步的速度下界和 $\rho_i^m=o(w_i)$。两端 $|U_i|+|U_{i+1}|\le C \rho_i w_i$，亦有 $\rho_i^L\le \rho_i w_i$。故第一项至少为
    $$
              c w_i^2(\rho_i w_i)^{\alpha-1}
                     \ge c w_i\rho_i^{(M+1)\alpha-1}
                     = c w_i\rho_i^{-\lambda}.
    $$
    第二项可吸收进来。
* 在 $\mathcal S_M$ 上，原函数的负增量大小至多 $C w_i\rho_i^m$，由 (3) 第一项的负部至多 $C w_i\rho_i^{m-L(1-\alpha)}\le C w_i\rho_i^A$。这里没有按整个绝对增量计费。

在无效步上由原函数的绝对上盖及 Hölder 界，两项共至多 $C s_i^\alpha+C s_i$，可求和。最后在整段上合并 $h$ 的相邻差，两端 $|U|^\alpha\to0$ 一致成立。即得 (1)。若每个连续好段都单独取幂再用端点值，交替次数不受控制，这一结论不会直接得到。
