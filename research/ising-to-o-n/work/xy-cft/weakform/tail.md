# 用一次随机时间的尾分布构造参照能量

**条件定理，研究推导待复核。** 取[正向热步](outward.md)的三维自由 XY、W、$H,Q,R,E,V,S_t,D_T$，记 $d=\Delta-1/2\in(0,1/4)$。本页只用 $D_T$ 的等距极限与能量公式。

## 平均假设

设有某个 $T>0,\ C<\infty$ 使
$$
                      D_T[v]\le C H[v]\qquad(v\in E).
                                                                    \tag{1}
$$
由[正向热步 (3)](outward.md#端点与实时间积分)已有等距半群 $U_t$，且 $D_T[v]=\int_0^T e^s H[U_s v]\,ds$。进一步只需在 $(0,T]$ 上有一份概率 $\mu$ 满足
$$
           \int_{(0,T]} e^{2ds} H[U_s v]\,d\mu(s)
                                   \le H[v]\qquad(v\in E).          \tag{2}
$$
特别，在 (1) 取
$$
                C=N_T=\int_0^T e^{(1-2d)s}ds
$$
就自动有 (2)，取密度 $e^{(1-2d)s}/N_T$。允许先在 $E$ 图稠密测试上验两不等式，再按下半连续性延拓。下面构造参照能量 $A$，满足
$$
 \boxed{\quad A\le C' H,\qquad A[S_t v]=e^{-2t}A[v],\qquad
       A[U_s v]\le e^{-2ds} A[v]\quad(t\in\mathbb R,\ s\ge0).\quad} \tag{3}
$$
还会得到 $A$ 自身的径向一次项和反向曲率。无需 $H\le C''A$，也不要求给定时刻 $U_s$ 保持 $E$。如何从 (3) 得磁共形见[用时间平均恢复磁点](label.md)。

## 收缩估计

令
$$
       m(t)=e^{2dt}\mu((t,T]),\qquad
       c=\int_0^T m(t)e^{-2t}\,dt,\qquad
       A[v]=c^{-1}\int_0^T m(t) H[U_t v]\,dt .                      \tag{4}
$$
$c>0$。写 $E_A=\{v:A[v]<\infty\}$，$V_A=E_A\cap\operatorname{Dom}R$。由 (1) 得 $E\subset E_A$ 及 (3) 第一项。$A$ 由非负形式积分而来，由 Fatou 下半连续，故是稠定闭形式。伸缩律由 $U_t$ 与 $S_r$ 交换直接得到。

对任意 $v\in E_A$，$H[U_r v]$ 在 $[0,\infty)$ 上局部可积。确实 $m$ 在零附近有正下界，故在某个初段已知。取其中几乎任一时刻 $t$，有 $U_t v\in E$，由 (1) 即可延至 $[t,t+T]$。在新段后半重复可覆盖整个正轴。写 $F_v(t)=e^{2dt}H[U_t v]$，有
$$
          c\,e^{2dr} A[U_r v]
              =\int_{(0,T]}\int_r^{r+s} F_v(t)\,dt\,d\mu(s).
$$
右端在紧段绝对连续，导数为 $\int F_v(r+s)d\mu(s)-F_v(r)$，由 (2) 用于 $U_r v\in E$ 知几乎处处非正。这就证明 (3) 余项。由等距性、半径交织和 (3)，$U_s$ 在 $E_A,V_A$ 中强连续。先在零处以原空间收敛、图范数弱收敛及范数上极限得强收敛，再用半群律。

## 相位、截断和传播

由 $U_t g(R)=g(e^{-t}R)U_t$，对光滑实有界 $g$、无穷端恒定且 $g'(0)=0$，在 (4) 逐项使用[径向切开公式](../copy/harmonic.md#半径截断的基本式)得到
$$
             A[g(R)v]-\Re A(v,g(R)^2 v)
                                  =\tfrac14\|g'(R)v\|^2.           \tag{5}
$$
因为每项的导数平方乘 $e^{-2t}$，正由 $c$ 归一。相位的图界同理，有
$$
       \sqrt{A[e^{-iu g(R)}v]}
                  \le\sqrt{A[v]}+\tfrac{|u|}{2}\|g'(R)v\|.
$$
乘子保持图域也可先用 $H$ 的[径向相位界](../modular/pencil.md#局部相位的精确系数)作 Fourier 积分，再用 (4)。光滑截断 $\chi(R/n)$ 在 $E_A$、$V_A$ 中强趋恒等，用 $H$ 图中的逐时刻收敛及一致界作支配收敛。相同方法给 $g(R)=e^{-rQ}$ 在 $0\le r\le r_0$ 上的一致图界，此处指乘子 $g(x)=e^{-r x^2}$。

对 $v\in V_A$ 有
$$
 \begin{aligned}
      A[e^{-iuQ}v]&=A[v]+u L_A[v]+u^2 Q[v],\\
       L_A(w,v)&=c^{-1}\int_0^T m(t)e^{-2t}
                       L(U_t w,U_t v)\,dt .                         \tag{6}
 \end{aligned}
$$
由 $Q[U_t v]=e^{2t}Q[v]$，二次项系数仍精确。$L_A$ 是 $V_A$ 上连续 Hermitian 形式，在有界半径测试上等于 $i[Q,A]$。对于斜率至多一、两端恒定的光滑实函数 $g$，由 $H$ 的两槽相位式逐时刻得
$$
     \Re A(e^{-u g(R)}v,e^{u g(R)}v)\ge A[v]-u^2\|v\|^2/4 .
$$
故由[热核到余弦的支撑结论](../action/radial.md#热核的支撑结论)，$\cos(t\sqrt A)$ 在 $R$ 的传播宽度至多 $|t|/2$。特别有界半径支撑的 $v\in\operatorname{Dom}A$ 仍有同段支撑的 $Av$。

## 参照能量的一次项就是弱导数

对 $w,v\in V_A$，有
$$
              \frac{d}{dr}\langle w,U_r v\rangle
                                     =i L_A(w,U_r v)\quad(r\ge0). \tag{7}
$$
在零点取右导数。确实，$U_t w,U_t v$ 在每段按 $V$ 平方可积。对几乎每个 $t\in(0,T)$，两向量在 $V$ 中，可将[正向热步 (3)](outward.md#端点与实时间积分)的弱导数用于它们。以 $0\le r\le T$ 先读积分式，
$$
 \langle w,(U_r-1)v\rangle
   =\langle U_t w,(U_r-1)U_t v\rangle
   =i\int_0^r L(U_t w,U_{s+t}v)\,ds .
$$
乘 $m(t)e^{-2t}/c$ 积分。Fubini 由紧段 $L^2(V)$ 及 $L$ 连续性保证。用 (6) 即得 (7) 的积分式，再由 $U_s v$ 在 $V_A$ 连续得导数。半群律给全部时刻。这个步骤不需要在初时刻按 $E$ 图读取 $U_r v$。

对有界半径支撑的 $v\in\operatorname{Dom} A^2$，$Av\in V_A$。由 (3)，
$$
       2\Re\langle Av,(U_s-1)v\rangle
            \le A[U_s v]-A[v]\le(e^{-2ds}-1)A[v].
$$
取 (7) 即有
$$
                  \boxed{\quad \Im L_A(Av,v)\ge d A[v].\quad}       \tag{8}
$$
这正是[低振子谱卸权](../copy/harmonic.md#结论)所需的曲率，但仅针对 $A$。尚未推得原 $H$ 上的同一估计。
