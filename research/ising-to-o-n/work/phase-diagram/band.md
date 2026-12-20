# Q1　进一步缩小负响应所在的低谱区间

沿用[低弛豫率谱](slow.md)的 $H,F_T,C_T,S(\beta,\lambda),M$。令 $h=h_n=n^{-1/2}$，$n$ 为偶数，$J$ 是固定正紧逆温区间。下面不需要 $J$ 有序。对任意固定 $A_0>0$，所有充分大的 $n$ 及 $1\le T\le(\log n)^{A_0}$，有
$$
            \boxed{\quad \int_J |F_T(\beta)|\,d\beta
                           \le C\,\frac{T^2}{\log(2+T)} .\quad}     \tag{1}
$$
因此若 $[a,b]\subset J$，$m_a>0=m_b$，令 $L_n=\log(M_n(a,h_n)/M_n(b,h_n))$，则 $L_n\to\infty$，可选与逆温无关的
$$
     \boxed{\qquad
       \lambda_n\asymp (L_n\log L_n)^{-1/2},\qquad
         \int_a^b S(\beta,\lambda_n)\,d\beta\le-L_n/2 .
           \qquad}                                                \tag{2}
$$
事实上取 $T=c\sqrt{L_n\log L_n}$ 且 $c$ 充分小，因 $L_n=O(\log n)$，在 (1) 取 $A_0=1$ 即可。然后按[谱投影式 (11)](slow.md)在 $[1/(2T),1/T]$ 中选阈值。这将原先 $L_n^{-2/5}$ 阶的上端进一步压低。

## 一　小场下只在外部保留场腿

写 $R=\lceil\sqrt T\rceil$，仍用[逐层定位式 (5)–(7)](slow.md)的条件函数 $g_{r,h}$。先考虑 $r\le n^{1/7}$。若 $G$ 支撑于 $\Lambda_{2r}$，在全局第一分量反射下变号，则
$$
          |\mathbb E_h G|\le C M\,\frac{r^2}{\log(2+r)}
                                          \|G\|_\infty .            \tag{3}
$$
为证此式，删去 $\Lambda_{5r}$ 内的场，其余仍取 $h$，写新律为 $\widetilde\mu$。因 $hr^3$ 有界，两份密度比一致有界。令 $Z$ 是所删区域的纵自旋和。用
$e^{-h Z}/\mathbb E_h e^{-hZ}$ 及有界区间的指数 Lipschitz 界，两律总变差至多
$$
   C h\sqrt{\operatorname{Var}_h Z}
     \le C h\sqrt{r^3 M/h}
     \le C M r^{3/2}.
$$
中间用了纵向截断二点绝对值至多为横向二点及后者的 Ward 行和 $M/h$，见[正场微分](../periodic-threshold/chain.md#正场微分)，最后用了 $M\ge c h$。

在新律中给定全部横向记录，将剩余的场接至固定正点。对任意点，条件正符号均值由单调性至多为原始场下的同一条件均值。记录律密度比有界，所以在新律下平均后仍至多为 $C M$，见[低谱式 (10)](slow.md)。从 $\Lambda_{2r}$ 到固定正点的开路必须穿过 $2r<k\le4r$ 的每一层。现在可直接用[按最近一层计数](reach.md#二按最近一层计数)，将 $m$ 换成 $M$。由此得新律下的 (3)，加回变差代价即证。特别此式可用于 $g_{r,0}$。

## 二　条件函数关于局部场的平均导数

写 $\mathcal V=n^{-3}\operatorname{Var}_h U$。对 $0\le s\le h$，只变盒 $D$ 内部的场为 $s$，外部样本始终按原来的 $h$ 取。$\mu_s$ 记给定这些外部样本的内部条件律，$\psi_s$ 为它相对于乘积球面概率的密度平方根。记 $Z_D$ 为盒内纵自旋和。则
$$
 \begin{aligned}
   \mathbb E_h\|\partial_s\psi_s\|_2^2
     &=\tfrac14\mathbb E_h\operatorname{Var}_{\mu_s} Z_D
                           \le C r^3 M/h ,\\
   \mathbb E_h\operatorname{Var}_{\mu_s} U_D
                           &\le C r^3\mathcal V .                   \tag{4}
 \end{aligned}
$$
确实，对固定外部，$\mu_s/\mu_h$ 有界，故条件方差至多为原条件方差的常数倍。第一行用全方差及上一节的 Ward 行和。第二行先将 $U_D$ 换为顶点集与 $D$ 相交的所有单位立方体能量之和。每条碰到 $D$ 的边都被完整计入，其余只多出外部常数。再用全方差与[立方体能量式 (6)](median.md)。该处的反射证明在齐次正场下不变，且仍有 $\int_J\mathcal V\,d\beta\le6$，因为这里每个体积下的 $h$ 固定不随逆温改变。

下面证明
$$
 \mathbb E_h|\partial_s g_{r,s}|\le
    C T (r/R)^{3/2} r^{3/2}
            \left(1+\sqrt{M/h}+\sqrt{\mathcal V}\right).           \tag{5}
$$
在[双梯度式 (9)](slow.md)中，把算子共轭到固定乘积空间后仍记为 $\mathcal D$，令 $f_2(x)=(1-\phi(x^2))/x^2$，$f_1(x)=x f_2(x)$，均在零邻域取零。要对下式求导，两向量已放在第二块，
$$
       T\langle v,f_2(\sqrt T\,\mathcal D)w\rangle,\qquad
                v=\psi_s A U_D,\quad w=\psi_s A X .
$$
这里 $A$ 在乘 $\psi_s$ 之前作用，更新集取 $D$ 或 $D'$。由单点变化量及其关于场的一阶导数，
$$
 \begin{aligned}
  \|v\|&\le C r^{3/2},&\quad \|\partial_s v\|&\le C r^{3/2}(1+\|\partial_s\psi_s\|_2),\\
  \|w\|&\le C R^{-3/2},& \|\partial_s w\|&\le C R^{-3/2}(1+\|\partial_s\psi_s\|_2).
 \end{aligned}
$$
故导数落在两端的贡献由 (4) 得到 (5) 所需的界。

对于中间算子的导数，用
$v=\mathcal D(\psi_s(U_D-\mu_s U_D),0)$，并对 $\mathcal D f_2(\sqrt T\mathcal D)$ 求导，得
$$
   \mathcal D\,\partial_s f_2(\sqrt T\mathcal D)
     =T^{-1/2}\partial_s f_1(\sqrt T\mathcal D)
                -(\partial_s\mathcal D) f_2(\sqrt T\mathcal D).
$$
右侧范数至多 $C r^{3/2}$。确实 $\|\partial_s\mathcal D\|\le C r^{3/2}$，且 $f_1$ 的 Fourier 变换有可积的一阶绝对矩，因为 $f_1$ 及其前二阶导数平方可积，用 Plancherel 和 Cauchy–Schwarz 即可。对酉指数作一次 Duhamel 积分就消去 $\sqrt T$。于是中间项在平均后的绝对值上界为
$$
     C T r^{3/2} R^{-3/2}
           (\mathbb E_h\operatorname{Var}_{\mu_s} U_D)^{1/2}
        \le C T (r/R)^{3/2} r^{3/2}\sqrt{\mathcal V}.
$$
合并得 (5)。这里把一个梯度移到中间的算子上，恰好避免损失额外的 $\sqrt T$。

## 三　恢复外层衰减

对 (5) 在 $[0,h]$ 积分，除以 $M$，由 $h/M\le C$ 得
$$
 \frac{\mathbb E_h|g_{r,h}-g_{r,0}|}{M}
       \le C T(r/R)^{3/2} r^{3/2}(1+\sqrt{\mathcal V}).
$$
另由[原式 (7)](slow.md)，同一左端至多为 $C_p T r^3(r/R)^{-p}$。两界分别取 $5/6$ 与 $1/6$ 次幂相乘，选 $p$ 足够大，即得
$$
 \frac{\mathbb E_h|g_{r,h}-g_{r,0}|}{M}
        \le C T r^{7/4}(r/R)^{-6}(1+\sqrt{\mathcal V}).
$$
用 $r^{7/4}\le C r^2/\log(2+r)$，加上 (3) 及[原式 (6)](slow.md)对 $g_{r,0}$ 的控制，在二倍半径上求和。对于 $r>n^{1/7}$，因 $R$ 至多为对数的固定幂，直接使用[原式 (1) 的逐层证明](slow.md#四相对界与极限)中的 $C_p T r^3(r/R)^{-p}$ 界即可。综上，
$$
                  |F_T|\le C (1+\sqrt{\mathcal V})\,
                                   T^2/\log(2+T) .
$$
再用 (4) 后的温度积分界，完成 (1)。

式 (2) 需要从下控制的量仍为一个低谱混合矩阵元。方差界足以移走较高弛豫率，但没有给剩余部分定号。
