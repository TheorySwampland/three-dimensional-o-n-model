# 对角平移与横向读数上的谱平均

**研究推导，待复核。** 以下只用[实根余弦表示](cosine.md)的条件圆周图。用一个有界的随机实对角平移，可以一致控制在横向二点权下的邻点逆矩阵迹。这个结论不要求对场给统一的严格正下界，也不要求对逆矩阵取四阶矩。

## 结论

在[原矩阵](cosine.md#矩阵)上，对每个底点 $i$ 独立取 $s_i$ 在 $[-1,1]$ 上均匀，把 $C_{aa}$ 换成 $(t_a+s_{i(a)})I_2$。平移量也在重权之前取样，仍用 $\mathbb E_m$ 记重权后的期望，$D,G,P$ 及以下的 $p_a$ 都用平移后的矩阵。该文 (1)–(7) 均不变，因为 (4) 的极限完全不读第三轴，平移量在紧集上可以一致通过所有固定次导数。写
$$
       L_A=\sum_{a:i(a)\in A} p_a,\qquad
       H_{Ak}=\sum_{a:i(a)\in A,\ b:i(b)=k}
                                       \|G_{ab}\|_{\rm HS}^2 .
$$
这里 $A$ 是任意非空点集，$k$ 是任意点，可在 $A$ 里。则
$$
   \boxed{\quad
      \limsup_{m\to\infty}\mathbb E_m L_A H_{Ak}
          \le C_{|A|}\lim_{m\to\infty}\mathbb E_m H_{Ak}
          = C_{|A|} \sum_{i\in A}\frac{4\langle Y_iY_k\rangle}{r_i r_k}.
   \quad}                                                            \tag{1}
$$
常数只依赖 $|A|$。实际取一对邻点时，左端可以只留其中一端的 $L$ 与另一端的 $H$。

## 同步平移和有界频率

先固定平移表 $s$，再把 $A$ 上各坐标同时加实参数 $t$。以 $E$ 表示投到 $A$ 全部槽的正交投影，$F$ 表示投到 $k$ 全部槽。令
$$
   M(t)=U+\mathrm i C+\mathrm i t E,\qquad
   G(t)=M(t)^{-1},\qquad B(t)=E G(t) E|_{\operatorname{ran} E}.
$$
存在复多项式 $p(t)$ 使 $p(t)^2=\det M(t)$，且 $p(t)G(t)$ 各元也为多项式。事实上对每槽放
$J_0=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$，以 $J$ 表示其直和。四元数 Hermite 条件给 $M(t)^{\mathsf T}=J^{-1}M(t)J$，故 $M(t)J$ 反对称，取其 Pfaffian 即可，逆矩阵元乘它以后是 Pfaffian 的二槽标量余子式。置
$$
        f(t)=\left(\prod_i b_i\right) p(t) E G(t) F .
$$
对原始随机量取期望，平移表 $s$ 暂时不平均。则 $\|f(t)\|_{\rm HS}^2$ 的均值趋于
$$
                 B_0= Z \sum_{i\in A}\frac{4\langle Y_iY_k\rangle}{r_i r_k},
$$
与实数 $t$ 无关。更一般地，在 $t+\mathrm i v$ 处，这个均值趋于
$$
     4Z\sum_{i\in A}\frac1{r_i r_k}
          \left\langle Y_iY_k\exp\left(-2v\sum_{j\in A}X_j/r_j\right)
                       \right\rangle
             \le e^{2|v|\,|A|}B_0 .                                \tag{2}
$$
事实上加 $\mathrm i v$ 等于把 $U$ 在 $A$ 上减 $v$。即使改后场不是正的，未归一化的横向二阶公式也成立。两边在改场量上都是实多项式，先由正场得到恒等式再延拓即可，这也处理了个别奇异值。原角积分中先给定各 $X$ 再求 $Y$ 符号的条件期望，零场铁磁 Ising 的二点非负，故有上述不等式。收敛在 $s,t,v$ 的每个紧集上一致，沿用[单点系数界](cosine.md#取最高次的单点泛函)。

对多项式 $f$ 用单位圆上的 Cauchy 公式及平方 Jensen，按 (2) 得
$$
       \limsup_{m\to\infty}\mathbb E_0\|f'(t)\|_{\rm HS}^2
                                \le e^{2|A|} B_0,                    \tag{3}
$$
同样在 $s,t$ 的每个紧集上一致。这里 $\mathbb E_0$ 仍不含平移表。

## 积分一个正矩阵值测度

在实轴上
$$
    \frac{p'(t)}{p(t)}=\frac{\mathrm i}2\operatorname{tr}B(t),\quad
    L_A(t)=\Im\frac{p'(t)}{p(t)},\quad
    f'(t)=\frac{p'(t)}{p(t)}f(t)-\mathrm i B(t)f(t).
$$
于是记 $R(t)=\tfrac12(B(t)+B(t)^*)$，
$$
 L_A(t)\|f(t)\|_{\rm HS}^2
    \le \tfrac12\big(\|f(t)\|_{\rm HS}^2+\|f'(t)\|_{\rm HS}^2\big)
                  +\operatorname{tr} f(t)^*R(t)f(t) .              \tag{4}
$$
有逐样本恒等式
$$
                 R(t)\ge0,\qquad \int_{\mathbb R} R(t)\,dt=\pi I .
$$
确实 Schur 补给 $B(t)=(K+\mathrm i t I)^{-1}$，其中 $K$ 的 Hermite 部分严格正。可由零点 $B(0)$ 的 Hermite 部分正定再对它取逆得出。积分可在 $K$ 的 Jordan 形上对称截断。标量 $1/(z+\mathrm i t)$ 在 $\Re z>0$ 的对称积分为 $\pi$，更高次幂积分为零。取 Hermite 部分后绝对可积。

在 $[-1,1]$ 上将 $f(t)$ 写成 $f(0)$ 加导数的积分。对 $R(t)^{1/2}f(t)$ 用平方三角及 Cauchy，再将积分扩大到整个区间并换序，有
$$
  \int_{-1}^1 \operatorname{tr} f(t)^*R(t) f(t)\,dt
       \le 2\pi\left(\|f(0)\|_{\rm HS}^2+
                  \int_{-1}^1\|f'(t)\|_{\rm HS}^2\,dt\right).
$$
这里积分的是每个固定向量上的测度，故没有迹维数因子。结合 (2)–(4) 得到 (4) 左端在 $[-1,1]$ 积分后的期望上极限至多 $C_{|A|} B_0$。

最后恢复随机平移。指定 $i_0\in A$，令 $t=s_{i_0}$，保留 $s_j-s_{i_0}$ 作为 $A\setminus\{i_0\}$ 中的坐标，$A$ 外不变。Jacobian 为一，差坐标在 $[-2,2]$。用非负性把 $t$ 的积分放宽到 $[-1,1]$，其余坐标在固定紧集，交给刚才的一致界。除以趋于 $Z$ 的配分，即得 (1)。
