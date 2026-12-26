# 略低门槛下的低谱也在真实质量上解热方程

**研究推导，待复核。** 取[低于磁维数的参照能量](near.md)的 W、$H=\mathsf M^2/4$、$Q=R^2$、$A$、$K=A+Q$ 和 $0<h<d=\Delta-1/2$。只要求
$$
           \int_0^\infty e^{2hs} H[U_s g]\,ds<\infty,
               \qquad g=e^{-H}\gamma ,
$$
其中的 $U_s g$ 可由[正向热终点](../weakform/outward.md)得到。参照形式 $A$ 在闭子空间 $\mathcal K_h$ 上定义，$g\in V_A$，此处用 $h$ 作下标。沿用[参照及真实两条弱导数](near.md#不用能量图域条件的参照空间)。以下取 $S_t$ 为物理伸缩，$Z_s=S_{-s}U_s$ 为参照空间中的正时等距半群。

## 结论

记 $P=\mathbf1_{[0,\ell]}(K)$，$0<\ell<h$。对 $a\in P\mathcal K_h$、$q>0$ 令
$$
                         a_q=e^{(1-q)Q}a .
$$
这些向量都存在，$q<1$ 时使用[卸权估计 (2)](harmonic.md#结论)。则
$$
 \boxed{\begin{aligned}
   e^{-tH}a_q
      &=\big((1+qt)^{-K}a\big)_{q/(1+qt)}
                                           &&(t>0),\\
   \langle g_r,a_q\rangle&=0
                                           &&(g_r=e^{-rH}\gamma,\ r>0).
 \end{aligned}}                                                      \tag{1}
$$
这里 $H$ 是**真实**质量形式的算子，未假设 $A,H$ 的两份图域有比较。特别地，
$$
 \boxed{\qquad
    \|e^{-uQ}g_r\|\le C_{d,h}
       \big(\|g\|+\sqrt{A[g]}\big)\,r^{-d/2}(1+ur)^{-h/2}
                             \qquad(r>0,\ u\ge0).
        \qquad}                                                     \tag{2}
$$

## 低谱的角向作用是酉

[带高斯权的物理伸缩](curvature.md#带高斯权的物理伸缩)及[动能等分](curvature.md#低谱上动能和二次矩相等)在此应用于 $A$，门槛换成 $h$。两节只用 $K$ 在 $[0,\ell]$ 上的卸权估计、局部零能方程、相位二次式和物理齐性。故
$$
             F_s a=e^{-Q}S_s e^{Q}a,\qquad V_s=e^{sK}F_s
$$
给 $P$ 上的强连续群，$V_s$ 是酉，与 $K|_P$ 交换。这里 $e^Qa$ 只在有界半径上读取。

在 $\mathcal K_h$ 中还有
$$
        U_s a_q=(e^{-sK}a)_{q e^{-2s}},\qquad
        Z_s a=V_s^*a\qquad(s\ge0).                                  \tag{3}
$$
说明第一式。令 $f_a=e^Q a$，它解 $A$ 的局部零能方程，且 (4) 式的[弱一次项计算](curvature.md#带高斯权的物理伸缩)给 $i L_A f_a=-f_{Ka}$ 于有界半径内。乘 $e^{-qQ}$，用
$i[L_A,e^{-qQ}]=2qQ e^{-qQ}$
在形式中的配对得到
$$
                i L_A a_q=-(K a)_q+2q Q a_q .                     \tag{4}
$$
这里的交换式也可由同时对两槽乘相位的二次式求一次导数，再在固定有界半径内作高斯延拓。$a_q$ 属于 $V_A$，$Q a_q$ 在 Hilbert 空间中，故按支撑截断放开第一槽。局部写法对 $q$ 正紧段在 $V_A$ 内连续，且原空间可微，因可先取更小的 $q_0>0$ 再乘光滑衰减高斯，其关于 $q$ 的各固定导数有共同乘子图界。

因此第一式右侧确实解 (1) 所引参照弱导数方程，初值 $a_q$。与 $U_s a_q$ 配对，两槽微分相消，唯一性给等式。在 $q=1$ 处再作用 $S_{-s}$，由 $F_{-s}e^{-sK}=V_s^*$ 得第二式。此处 $U_s$ 在整个空间未必满射，但 $Z_s$ 在 $P$ 的像上是酉。

## 在有限角谱上得到真实图界

固定 $N>0$，令 $P_N$ 为 $P$ 上 $V_s$ 生成元在 $[-N,N]$ 的谱投影。$P_N$ 与 $K|_P$ 交换。由[平均到真实能量 (2)](near.md#不用能量图域条件的参照空间)，$Z_f$ 将 $P$ 的像有界地送到 $E=\operatorname{Dom}\sqrt H$。在 $P_N$ 的像，$Z_f$ 是 $V_s^*$ 的时间平均，取支撑充分靠近零的非负光滑核 $f$，积分一，可使其与一的范数差小于 $1/2$。用逆即得
$$
                    H[a]\le C_N\|a\|^2\qquad(a=P_N a).
$$
接着在 (3) 的第一式以 $q=1$ 及 $e^{sK}a$ 为输入，使用 $U_s=S_s Z_s$ 和 $Z_s|_P=V_s^*$，得
$$
         H[e^{(1-e^{-2s})Q}a]
                   \le C_N e^{-2(1-\ell)s}\|a\|^2
                           \qquad(s\ge0).                           \tag{5}
$$
故 $a_q\in E$ 于所有 $q>0$，并有 $H[a_q]\le C_N q^{1-\ell}\|a\|^2$ 于 $0<q\le1$。$\|a_q\|\le C_\ell q^{-\ell/2}\|a\|$ 在同一区间由参照卸权估计得。$\gamma$ 受[磁迹插值](../modulus/orbit.md#用磁迹看预解向量) $|\gamma(v)|\le C\|v\|^{1-d} H[v]^{d/2}$ 控制，故
$$
                   |\gamma(a_q)|\le C_N' q^{(d-\ell)/2}\|a\|.
$$
因 $e^{-uQ}\gamma=\gamma$，$\gamma(a_q)$ 与 $q$ 无关，故为零。

## 真实质量的作用

(5) 还说明 $f_a$ 解 $H$ 的局部零能方程。对有限半径内的真实形式测试 $v$，$H(v,a_q)\to0$ 于 $q\downarrow0$。在支撑邻域 $a_q$ 按真实图趋于 $f_a$ 的局部值，因先从 $a$ 乘有界支撑上的高斯即可。

对 $a=P_N a$，$Z_s a_q=(V_s^* a)_q$，因 $Z_s$ 与 $Q$ 交换。于是 $U_s a_q$ 在真实的 $V=E\cap\operatorname{Dom}\sqrt Q$ 中连续，由上节的有界作用、$V_s^*$ 在有限谱带上连续及 $S_s$ 的图连续性即得。故[允许真实第一槽的弱导数 (5)](../modulus/one.md#在此子空间上闭合能量)可在零处取右导数。用 (3) 得
$$
                          iL a_q=-(K a)_q+2qQ a_q
$$
于全部 $V$ 测试，此处 $L=i[Q,H]$ 为真实一次项。由局部零能方程及[加权配对](harmonic.md#得到指数权)，对支在有界半径的 $v\in E$ 有
$$
 \begin{aligned}
        H(v,a_q)
           &=-i q L(v,a_q)+q^2\langle v,Q a_q\rangle\\
           &=\langle v,q(Ka)_q-q^2Q a_q\rangle .
 \end{aligned}
$$
也可按[将第一槽放到全域](single.md#将第一槽放到全域)，先以 $a_{q'}$ 作右槽、用系数 $q-q'$ 传递高斯，再用 (5) 令 $q'\downarrow0$。撤去第一槽半径限制，知 $a_q\in\operatorname{Dom}H$，作用如上。于是 (1) 第一式右侧微分恰给真实热方程。第二式再用 $\gamma(a_q)=0$。在 $P$ 内以 $P_N$ 穷竭，因每个固定 $q>0$ 的 $a\mapsto a_q$ 在原空间有界，(1) 推及全部 $a$。

## 小半径估计

由 (1)，对 $u\ge0$ 和 $r>0$，$e^{-uQ}g_r$ 都正交于 $K<h$。用 $S_t$ 的齐性改变振子参数也保留此结论。确切地，$S_t^*(A+Q)S_t=e^{-2t}A+e^{2t}Q$，且 $S_t g_r=e^{dt}g_{e^{2t}r}$，故对 $u>0$，
$$
                (A+u^2Q)[e^{-uQ}g]\ge hu\|e^{-uQ}g\|^2 .
$$
写 $M(u)=\|e^{-uQ}g\|^2$。由参照能量的径向切开式及 $M'(u)=-2 Q[e^{-uQ}g]$，有
$$
         u^2 M'(u)+hu M(u)\le \Re A(g,e^{-2uQ}g)
                          \le C (1+\sqrt u)(A[g]+\|g\|^2).
$$
末项用参照高斯乘子图界，由[轨道积分形式](near.md#不用能量图域条件的参照空间)逐项应用相位图估计即可。乘 $u^{h-2}$ 从一积到无穷，因 $h<1/2$ 有 $\sup_{u\ge1}u^h M(u)\le C_{d,h}(A[g]+\|g\|^2)$。再用物理伸缩即得 (2)。
