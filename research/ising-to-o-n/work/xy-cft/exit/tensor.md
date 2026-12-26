# 整表反向扩散的雅可比偶矩

**条件定理，待复核。** 用[双向热同伦](hodge.md#数据和二次型)的有限实表，坐标数记作 $n$。这里只估计实际反向流的各阶矩，不要求任何两个时刻的联合条件收缩。允许按 $n$ 固定幂付费。

记 $Y_s=e^{-s/2}X+Z$ 的密度为 $q_s$，$Z$ 为独立标准高斯。设 $E e^{b|X|^2}<\infty$ 对每个固定 $b>0$ 成立，只用于交换导数，不要求常数对 $n$ 一致。写
$$
 C_s=I+\nabla^2\log q_s,\qquad
 b_s=y/2+\nabla\log q_s,\qquad
 B_s=\tfrac12\Delta+b_s\cdot\nabla .
$$
则 $C_s(y)$ 为 $e^{-s/2}X$ 的真实后验协方差，$\nabla b_s=C_s-I/2$。给定高端 $Y_0$，低端按
$$
              Y_s=e^{-s/2}Y_0+\sqrt{1-e^{-s}}\,Z'
$$
生成，$Z'$ 是另一标准高斯。设 $\mathcal R_s f=E_q[f(Y_0)\mid Y_s]$。

## 有限阶雅可比

固定偶数 $k\ge2$。假定几乎每个 $s\in[0,T]$ 和每个紧支光滑向量 $u$ 都有
$$
  \int\langle u,C_s u\rangle\,dq_s
       \le \frac{1}{4k}\int|\nabla u|^2dq_s
                           +a(s)\int |u|^2dq_s,                    \tag{1}
$$
其中 $a\ge0$ 可积。在 $Y_s=y$ 时从低端向高端解
$$
  dZ_r=dB_r+b_{s-r}(Z_r)\,dr,\qquad Z_0=y,\quad 0\le r\le s,
        \qquad L_s=\partial_y Z_s .
$$
这里 $B_r$ 表布朗运动。按[反向方程及有限表论证](hodge.md#有限表中的解和交换)，$Z_s$ 恰有 $Y_0\mid Y_s=y$ 的律，且
$$
          \nabla\mathcal R_s f(y)
                     =E[L_s^{\mathsf T}\nabla f(Z_s)\mid Y_s=y].
                                                                    \tag{2}
$$
在 $Y_s$ 本身取 $q_s$ 时有
$$
     \boxed{\qquad
       (E\|L_s\|_{\rm HS}^k)^{1/k}
            \le n\exp\left(-s/2+\int_0^s a(t)dt\right).
                        \qquad}                                     \tag{3}
$$
事实上在 $k$ 个普通协变张量槽上，取任一恒定单位张量 $v$，则
$$
       U_s(y)= E[(L_s^{\mathsf T})^{\otimes k}v\mid Y_s=y]
$$
满足
$$
       \partial_s U_s=B_s U_s+(C_s-I/2)^{[k]}U_s,
           \qquad U_0=v .
$$
方括号是在每一槽作用并求和。这由同一布朗流在开头截去一个短区间得到，雅可比的变分没有布朗项，未作反对称投影。固定有限维和时长时，信号的矩假设保证[反向解的空间导数](hodge.md#有限表中的解和交换)有任意小平方指数增长，任意固定张量次数也如此。

用 (1) 逐槽估计，[能量等式 (6)](hodge.md#一次能量估计)给
$$
   \frac d{ds}\|U_s\|_{2,q_s}^2
      \le -\tfrac12\|\nabla U_s\|_{2,q_s}^2
                       +(2ka(s)-k)\|U_s\|_{2,q_s}^2 .
$$
取 $v=e_i^{\otimes k}$，在 $e_j^{\otimes k}$ 方向的平均是
$E|(L_s)_{ij}|^k$。该量由 $U_s$ 的二阶范数上盖，故各条目 $k$ 阶矩根至多为 (3) 右侧除以 $n$。平方和上的 Minkowski 给 (3)。这一论证要求同一份路径上的张量幂，单独估计平均雅可比不够。

## 两个标量

对有界光滑 $A,J$，各阶导数允许多项式增长。积分分部得
$$
 \begin{split}
  \operatorname{Cov}_{q_0}(A,J)
      &=\operatorname{Cov}_{q_T}(\mathcal R_T A,\mathcal R_T J)\\
      &\quad+\int_0^T
           E_{q_s}\langle\nabla\mathcal R_s A,
                          \nabla\mathcal R_s J\rangle\,ds .
 \end{split}                                                        \tag{4}
$$
确实两份条件均值各解 $\partial_s u=B_s u$，而对随时刻变动的函数 $F_s$ 有
$\partial_s\int F_s dq_s=\int(\partial_s-B_s)F_s\,dq_s$。
代入乘积即可，两个均值恒定。

给定 $Y_s$ 独立生成两份高端 $Y_0,Y'_0$，均按上述反向扩散。对应两份雅可比也同时生成。若 $k>2$，令 $r=k/(k-2)$，则由 (2)、(3) 和 Hölder，
$$
 \big|E_{q_s}\langle\nabla\mathcal R_s A,\nabla\mathcal R_s J\rangle\big|
  \le n^2 e^{-s+2\int_0^s a}
        \big(E|\nabla A(Y_0)|^r|\nabla J(Y'_0)|^r\big)^{1/r}.       \tag{5}
$$
同理，对 $g$ 只读 $Y_s$，
$$
  E_{q_s}|\nabla\mathcal R_s A|\,|g|
       \le n e^{-s/2+\int_0^s a}
           \big(E|\nabla A(Y_0)|^r|g(Y_s)|^r\big)^{1/r} .            \tag{6}
$$
这里已把 $k/(k-1)$ 放宽为同一个 $r$。在右端只涉及给定 $Y_s$ 后的抽样或普通正向高斯通道。若已知真实反向雅可比有 $n$ 的固定幂矩根上界，(5)、(6) 也可直接用该界，不必再验 (1)。
