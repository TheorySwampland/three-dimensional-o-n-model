# 真实平面表的正负矩不损失幂次或对数

研究推导，待复核。沿用[两端分解](factor.md)和[负矩的端点](full.md)，仍假设四分量的[真实无序温带 (A)](interior.md#结论)，固定在几乎处处的 $0<q<q_*$。写 $\lambda=\lambda_q,\ G=G_q(y-x),\ C=C^a(x,y),\ A=r_x r_y C$。以下常数对位置一致。

## 结论

所有 $x\ne y$ 同时有
$$
   \boxed{\begin{aligned}
       \|C/G\|_p&\le C_p &&(1\le p<\infty),\\
       \lambda[(G r_xr_y/C)^d]&\le C_d &&(0<d<6),\\
       \lambda[(G/C)^d]&\le C_d &&(0<d<2),\\
       \lambda[(G/A)^d]&\le C_d &&(0<d<1).
   \end{aligned}}                                                    \tag{1}
$$
对每个固定 $d>0$，只要取足够大的固定盒 $B$，令
$$
              \bar L_{x,B}=|B|^{-1}\sum_{i\in x+B} L_i ,
$$
则以两端盒均值 $T_B$ 代替 $A$，有
$$
                   \lambda[(G/T_B)^d]+\lambda[\bar L_{x,B}^{-d}]
                                      \le C_{d,B}.                  \tag{2}
$$
单点 $L_x$ 亦严格正，且有所有小于一次的负矩。

## 在一端上恢复逆矩

给定 $d$，取 $D>4d+2$。先对足够大的 $B$ 使用[固定盒的次幂余量 (2)](full.md#结论)，于是对于两个中心相距 $R$ 的盒子有
$$
                   \lambda[K_{x+B,y+B}^{-D}]\le R^{o(1)},
$$
其中 $K_{ij}=A^a(i,j)/G_q(i-j)$，盒下标各自作均匀平均。分母在固定邻域内一致可比。所有带固定小盒的式子先只考虑 $R$ 充分大。

取[远处小窗](factor.md#相反方向的两只窗)给出的 $L_{i,R}^+$，$R$ 二进，定义
$$
        T_R=|B|^{-1}\sum_{i\in x+B} L_{i,R}^+,\qquad
                     Y=x+R e_1+Q_{\lfloor\ell/2\rfloor}.
$$
对所有 $i\in x+B$，远处小窗 $i+R e_1+Q_\ell$ 包含所有 $y+B$，$y\in Y$。因多重覆盖至多 $|B|$ 次，有
$$
                 T_R\ge c |Y|^{-1}\sum_{y\in Y}K_{x+B,y+B}.
$$
由 Jensen，$\lambda T_R^{-D}\le R^{o(1)}$。另一方面 $\lambda|T_R-\bar L_{x,B}|\lesssim R^{-c_0}$，$c_0>0$ 由两端分解的证明。对 $s\downarrow0$ 取 $R\asymp s^{-(D+2)/c_0}$，则
$$
              \lambda\{\bar L_{x,B}<s\}
                        \le (2s)^D R^{o(1)}+C R^{-c_0}/s
                        \le s^{D-o(1)} .
$$
所以 $\bar L_{x,B}$ 有所有严格小于 $D$ 的负矩。对单点直接以 $0<D<1$ 和[单点 (1)](full.md#结论)作同样的证明，给出单点断言。

## 回到点对

由[两端分解 (1)](factor.md#结论)，$K_{x+B,y+B}$ 与 $V=\bar L_{x,B}\bar L_{y,B}$ 的一阶平均差至多 $C R^{-c}$。取足够小的固定 $\epsilon>0$，除去多项式小概率后有 $V\ge 2 R^{-\epsilon}$ 及 $K_{x+B,y+B}\ge V/2$。确实 $V$ 的 $2d$ 次负矩由前节及 Cauchy 一致有界，再对两者之差用 Markov。好事件上的 $d$ 次负矩因此一致有界。坏事件用 $D$ 阶的 $R^{o(1)}$ 上界和 Hölder 即可。故 (2) 成立，有界中心距还可直接用[任意阶多项式负矩](short.md#结论)。

依[单点的精确端费](full.md#单点的精确端费)，在 (2) 中按需增加 $d$ 和支撑盒，利用各端六条内部点不交的短路就得到 (1) 的三个负矩界。小距离时同样的六路估计可直接用于两端，最近邻单用一条直接边。正矩由[两端分解](factor.md#结论)先给 $\|A/G\|_p\le C_p$。固定其余表，两点半径都至少一半的事件上 $C\le4 A$，而 $C$ 随半径递增，故由两点条件密度可比性，也有 $\lambda C^p\le C_p'\lambda A^p$。证毕。
