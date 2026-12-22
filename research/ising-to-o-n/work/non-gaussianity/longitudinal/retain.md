# 把时间补回以后，纵向中心矩逐阶不变

**研究推导，待复核。** 取[双场验时](drop.md)的 W、$N\ge3$、可积纪录和整图 $f,f$ 桥积分 $\mathbb M$。$G(f,f)=1$，两块维数各至少一，场为 $t_A X_f+t_B Z_f$，$t_A,t_B$ 均趋于无穷，先取热力学和格距极限。记末图两块振幅为 $a,b$，已用实际时间为 $T$，起始振幅的两种选择为 $r^+=a+T,r^-=a$。本页比较的是**同一块**在 $r^+$ 与 $r^-$ 上的条件图，给定振幅，不在两图间重抽任何原始记录。

## 配分比的各个阶数

令 $p=G*f$。取 $0\le g\le C f$ 光滑，$W_g=L(g/p)/\alpha$。用 $m(g;r)=\langle X_g\rangle_{A,r,t_A f}$。定义在实参数 $u=0$ 处的形式级数
$$
 \begin{aligned}
   K_r(u)&=\log\left\langle
                  e^{u t_A(X_g-m(g;r))}\right\rangle_{A,r,t_A f},
       &K_r(0)=K_r'(0)=0,\\
   R(u)&=\frac{P_{r^-}(t_A(f+u g))}{P_{r^-}(t_A f)}
              \frac{P_{r^+}(t_A f)}{P_{r^+}(t_A(f+u g))} ,
 \end{aligned}
$$
$P_r$ 是 $A$ 块的实场配分相对其零场的比。在从 $r^+$ 开 $A$ 桥的读法中，$R(u)$ 恰是保留同一份真实步列和时间，把这条不接场腿的桥的纵向场换成 $t_A(f+ug)$ 的密度比。则每个固定 $j\ge0$ 有
$$
 \boxed{\begin{aligned}
      [u^j]\,(K_{r^-}-K_{r^+})&\longrightarrow0 ,\\
      [u^j]\,(R(u)-e^{-uW_g})&\longrightarrow0
 \end{aligned}}                                                       \tag{1}
$$
于 $L^l(d\mathbb M)$，任意固定 $1\le l<\infty$。同样对 $B$ 块成立。允许任意有限个受 $C f$ 控制的实窗作混合导数，用非负窗的极化即可。尤其有
$$
 t_A^2\left(\operatorname{Cov}_{A,r^-,t_A f}(X_h,X_k)
                  -\operatorname{Cov}_{A,r^+,t_A f}(X_h,X_k)\right)
                         \longrightarrow0 .
$$
这些是逐路径意义下的极限，不只是在两个边缘分别取期望。对一般块仅从 (1) 未必可代入固定正实 $u$。

## 磁化增量的高阶界

写 $S=t_A(X_g-m(g;r))$，$D=D_A(g)=t_A[m(g;r^+)-m(g;r^-)]$。$K_r$ 的各系数在原图振幅律及 $r^\pm$ 边缘都有全部固定阶范数界，见[有界误差](drop.md#原图的有界误差)。为处理 $D$，在确定 $r$ 用[变场配分 (2)](drop.md#磁化变化的二阶矩)，$h=f$，$\nu_{ff}$ 为该 $A$ 图的普通桥。$S$ 在末图仍减去起始的均值。以 $M_{2l}$ 表下式首项，取 $2l$ 阶导数有
$$
   M_{2l}:=\int\langle S^{2l}\rangle_{r-T}d\nu_{ff}
      = t_A^{-1}\langle X_f S^{2l}\rangle_r
                    -2l\int\langle S^{2l-1}\rangle_{r-T}d\nu_{fg}.
$$
按原图振幅律积分，第一项有界，用上述中心矩和 $X_f/t_A$ 的矩。第二项利用 $\nu_{fg}\le C\nu_{ff}$ 和 Hölder，绝对值至多 $C_l(\mathbb E M_{2l})^{1-1/(2l)}$，因 $\mathbb E\|\nu_{ff}\|$ 有界。故 $\mathbb E M_{2l}$ 有界，末图 Jensen 即给 $D$ 的各阶界。结合[同桥的均方取等](drop.md#在同一份实走时间上取等)，$D-W_g$ 在所有固定阶范数下趋零。以下用
$$
               R(u)=\exp\{-u D+K_{r^-}(u)-K_{r^+}(u)\}              \tag{2}
$$
时，可以把 $D$ 换成 $W_g$，同时保留任意固定次幂及有界乘子。

## 两个边缘上的相同测试

令 $z$ 为真实桥的一端，$J=g(z)/f(z)$，零分母处取零。按 $f,f$ 的原桥两端对称，可固定它为终端。写 $K_j^\pm=[u^j]K_{r^\pm}$。对任意非负整数 $l$，$\epsilon=0,1$，
$$
                \int W_g^l J^\epsilon(K_j^--K_j^+)\,d\mathbb M
                                  \longrightarrow0 .                \tag{3}
$$
事实上 $W_g^lJ^\epsilon$ 是以 $f,f$ 或 $f,g$ 为两端的实际时间读数。给定 $r^+$，在 $A$ 上读；给定 $r^-$，在 $B$ 上读。两份未归一读数都按[给定振幅的抽取](sample.md)趋于同一个参考值。在两式上分别乘相同的 $K_j(r)$，以相同的**原图振幅律**积分。截断 $K_j$ 时余量由上述高矩和时间高矩控制。这一步没有把 $K_j^-$ 换成 $B$ 块自己的条件累积量。

另一方面，
$$
         \int (1+u J) R(u)\,d\mathbb M\longrightarrow1,\qquad
         \int (1+u J)e^{-uW_g}\,d\mathbb M\longrightarrow1             \tag{4}
$$
均按固定系数。第一式在 $r^+$ 读法下先给定原振幅 $r$，等于
$$
       \frac{\langle X_f e^{uS}\rangle_r}
                       {t_A\langle e^{uS}\rangle_r}
$$
的原振幅平均；一枚端按 $f+u g$ 恰接入指定场腿。零阶为总质量趋于一，高阶为相应的中心累积量乘 $t_A^{-2}$，由中心矩界趋零。第二式用[大场时间律](positive.md#结论)。参考级数是
$$
         \big\langle f,(I+uG(g/p))^{-1}G(f+ug)\big\rangle=1 ,
$$
因为 $(I+uG(g/p))p=G(f+ug)$。

## 第一枚尚未确定的系数

设 (1) 首行已经到 $j-1$，$j\ge2$。按 (2) 把 (4) 相减，取 $2j$ 次系数。所有含阶数在 $j$ 以下的 $K_i^--K_i^+$ 的项都趋零，用高矩插值。只含一份差的所有项由 (3) 消去。其余项只可能是
$$
                         \frac12\int(K_j^--K_j^+)^2\,d\mathbb M .
$$
故此项趋零，高矩给出其余固定阶范数的收敛。由归纳及 (2) 得 (1)。全程只要求两块场强都送大，未要求它们相对增长的速率，也未用一般球面图的逐边单调性。
