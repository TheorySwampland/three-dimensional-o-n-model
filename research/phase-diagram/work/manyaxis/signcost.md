# 只隐去一根符号时任意可见函数的有限差分式

**研究推导，待复核。** 用[直达场腿的下界](radial.md#一张表上的两个同点系数)、[逐点散度的办法](difference.md#每个位置的散度)及[正场符号的投影平方式](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)。在有限单位球面图上取 $N\ge2$，写 $\omega_i=(z_i,T_i)$，$z_i$ 是全部 $N-1$ 根投影，$r_i=|T_i|$。取零场铁磁图再加 $\sum_i h_i T_i$，$0\le h_i\le1$，所得律为 $\mu_h$。每个位置的总边强及度数有固定上界。记
$$
             m_i(z)=E_h[T_i\mid z],\qquad
                         K_{ij}(z)=E_0[T_i T_j\mid z].
$$

## 结论

在 $S$ 上有 $h_i>0$。任意平方可积 $F(z_S)$ 以及不读 $z_i$ 的平方可积 $F_i$ 满足
$$
 \boxed{\qquad
     \operatorname{Var}_{\mu_h} F
         \le C E_h\sum_{i\in S}
                     \frac{m_i(z)}{h_i r_i^2}\,|F-F_i|^2 .
    \qquad}                                                        \tag{1}
$$
在 $h=0$ 时，对任意确定 $a_i>0$、$i\in S$，有
$$
     \operatorname{Var}_{\mu} F
        \le C E\sum_{i,j\in S}\frac{a_j}{a_i}
                        \frac{K_{ij}(z)}{r_i^2}|F-F_i|^2.           \tag{2}
$$
两者常数均不读图大小、$h$ 的正下界或 $a$。在符号的一根隐轴上需要直接处理 $r_i=0$ 附近的权，不用两个隐轴的变权抵消。

## 逐点分部

先取全图 $h_i>0$。关于 $h$ 的正场投影算子，按[单符号的像稠密性](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md#三平方恒等式及方差)和[实际场版本](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)，取光滑 $\psi$，置 $w_i=\nabla_i\psi$。以下 $R$ 可以在均方中任意逼近 $F-E_h F$，
$$
 \begin{aligned}
 R&=\sum_i R_i,\\
 R_i&=\left(h_i+\sum_j J_{ij}m_j\right) b_i
          -m_i\left(\operatorname{div}_i w_i
                            +\sum_j J_{ij}w_i\cdot z_j\right),
                         \qquad b_i=w_i\cdot z_i .
 \end{aligned}
$$
仍有 $E_h[R_i\mid z_{\ne i}]=0$。由平方式及[同点下界 (2)](radial.md#一张表上的两个同点系数)，
$$
           E_h\sum_i h_i m_i
                    (|w_i|^2+r_i^2\|\partial_i w_i\|_{\rm HS}^2)
                                      \le C E_h R^2 .               \tag{3}
$$
对给定 $z$ 的 Ising 符号图用单场下界及 Griffiths 不等式，得
$$
                       h_i+\sum_j J_{ij}m_j\le C m_i/r_i^2.
$$
确实 $m_i/r_i\ge \tanh(h_i r_i)$，且对每个邻点有
$m_i/r_i\ge\langle\sigma_i\sigma_j\rangle_h m_j/r_j
 \ge c J_{ij} r_i m_j$。故
$$
        \frac{h_i r_i^2}{m_i} R_i^2
            \le C h_i m_i
                \left(r_i^{-2} b_i^2+|w_i|^2+
                                     r_i^2\|\partial_i w_i\|_{\rm HS}^2\right).
                                                                    \tag{4}
$$

## 符号长度到零处

固定其余可见表，$m_i(r)/r^2$ 在 $0<r\le1$ 上的上下比一致有界。具体以删去 $i$ 的正场 Ising 核为参考，置 $c_j=J_{ij}r_j$，并把 $h_i$ 写成一个系数 $c_0$ 乘恒正号。处于 $r_i=r$ 时，
$$
      \frac{m_i(r)}r=
       \frac{\sum_{A\ {\rm 奇}} E_{\rm del}\sigma_A
                              \prod_{j\in A}\tanh(r c_j)}
            {\sum_{A\ {\rm 偶}} E_{\rm del}\sigma_A
                              \prod_{j\in A}\tanh(r c_j)} .
$$
两组下标为邻点及额外恒正号，分母在一和常数之间。任一奇子集的期望不超过其中各单点正磁化之和。确实把所有场连到正鬼点，在 Ising 开边表示中若一个奇子集有非零条件均值，至少有一枚标签接到鬼点，取并即可。因 $\tanh(r c_j)\asymp r c_j$，用单项子集作下界，所求比值与 $c_0+\sum_{j\sim i}c_j E_{\rm del}\sigma_j$ 一致可比。

在 $0<r<1/2$ 固定 $z_i$ 的方向 $e$，写 $z_i=\sqrt{1-r^2}\,e$。给出其余可见表，在这段内 $r$ 的条件积分元与 $dr$ 的比的上下比有界，因为单点球面先验在零处光滑且局部作用有界。对 $v(r)=e\cdot w_i$ 有
$$
    \int_0^{1/4}|v|^2\,dr
       \le C\int_{1/4}^{1/2}|v|^2\,dr+
                                      C\int_0^{1/2}r^2 |v'|^2\,dr .
$$
这是[端点积分](difference.md#在最后一小段用二阶项)的同一个分部。此处 $|v'|\le C r\|\partial_i w_i\|_{\rm HS}$，故用刚证的 $m_i(r)\asymp r^2 m_i(1)$，(4) 中 $r_i^{-2} b_i^2$ 的部分在平均后也由 (3) 控制。得到
$$
                E_h\sum_i (h_i r_i^2/m_i) R_i^2\le C E_h R^2.
$$
对 $E_h[F R]=E_h\sum_i(F-F_i)R_i$ 用 Cauchy，$S$ 外取 $F_i=F$，令 $R$ 逼近中心化目标，得到 (1)。将 $S$ 外的场送零，固定图上的条件密度和内点场的 $m_i/r_i^2$ 均有界，故 (1) 保留。最后在 $S$ 取 $h_i=t a_i$，送 $t\downarrow0$。$m_i(z)/t\to (Ka)_i$。上述删点式和固定图的光滑性说明 $m_i/(t r_i^2)$ 一致有界，得到 (2)。
