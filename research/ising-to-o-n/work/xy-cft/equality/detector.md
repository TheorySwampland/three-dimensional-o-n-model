# 分离两端的单边能量截断向量

**研究推导，待复核。** 设 $H$ 为 $\beta_\chi$ 自由 XY 真平面的原格能量，$\Omega$ 为真空，格距 $1/R$，$P_u=\mathbf1_{\{H\le u\}}$。取两个严格嵌套的固定坐标矩形 $W\Subset W'$，记 $B$ 为 $(W')^c$ 内**物理有界**的任意子集，$L\subset W$ 任意。在联合收缩 $J$ 中只有 $B$ 端插入能量截止，在不限制输出能量的向量范数中仍有收缩。依据是[实时间的联合完全正逼近](../modular/jointflow.md)与[低带核展开 (3)](../modular/toeplitz.md#次指数的幂次)，无需压强假设。

## 结论

取上引核展开中的 $\mu<1$ 及适当的 $\mu<\sigma<\nu<1$。对充分小的固定 $b>0$，取偶的正定 Gevrey 阶 $1/\nu$ 光滑函数 $f$，支在 $(-b,b)$，$f(0)=1$，可用自卷积。对 $L,B$ 上任意联合收缩 $J$ 写
$$
      J=\sum_i L_i B_i,\qquad
               \xi(J)=\sum_i L_i f(H) B_i\Omega .
$$
先作有限张量和，定义将由下文给出的正规切片延拓。允许附加无能量的输入输出标号，由 $L$ 端带着它们，输入取固定单位向量。

有固定 $c,\kappa>0$，使
$$
 \begin{aligned}
   \|\xi(J)\|&\le 1+C e^{-cR^\sigma}, \\
   \sup_{\|A\|\le1,\ A\ {\rm in}\ W}
        |\langle A\Omega,\xi(J)-J\Omega\rangle|
                                &\le C R^{-\kappa}.                  \tag{1}
 \end{aligned}
$$
这里 $A$ 可输出相同的标号。特别地，若某等距 $A$ 支在 $W$，$\|(A-J)\Omega\|\le\epsilon$，则
$$
                  \|\xi(J)-A\Omega\|
                            \le\epsilon+ C R^{-\kappa/2}             \tag{2}
$$
对等距 $J$ 成立。对收缩 $J$ 也有 $\sqrt{2\epsilon}+ C R^{-\kappa/2}$ 的上界。

若 $D$ 为范数有界的任意算子列，在输出标号上恒等，且
$$
       [D,\mathcal B_L]=0,\qquad
                  \|DP_b\|\le C e^{-c R^\rho},\qquad \mu<\rho<1,
$$
则
$$
                 \|D\xi(J)\|\le C'e^{-c' R^\rho}.                     \tag{3}
$$
这些结论不对 $L$ 本身施能量或角度限制，$L$ 的边界也可以接触 $W$ 内其它区域。与 $B$ 分离的是完整的 $W$。

## 真实收缩列

记 $D_0=h_*(H)$ 为[联合位移](../modular/jointflow.md#实时间联合位移的完全正逼近)的高端平坦截止。取 $\lambda$ 小，$D_0=H$ 于 $P_{4\lambda}$，并在其外不小于 $4\lambda$。取 $b<\lambda$。

对 $|s|\le s_0 R$，令 $V(t)$ 为[矩形内的真实酉群](../modular/flow.md)，适当取若干矩形于 $W,W'$ 间，令
$$
                 U_s=e^{isH}V(-s/R).
$$
$V$ 支在 $B$ 的补内。可在 $W$ 的略大矩形 $W_1\Subset W'$ 上使用该页 (1)，故
$$
 \sup_{Z\in\mathcal B_{W_1},\ \|Z\|\le1}
        \|P_\lambda(U_s Z U_s^*-Z)P_\lambda\|
                            \le C e^{-cR^\sigma}
$$
且可用任意辅助。按[无限秩输入的同时纯化](../intersect/local.md#仅限制输入端)，有 $W_1^c$ 内收缩 $C_s$ 满足
$$
                \|(C_s-U_s^*)P_\lambda\|\le C e^{-cR^\sigma}.        \tag{4}
$$
这里不需要对伴随同样逼近。对 $Z=\sum_i X_i B_i$，$X_i$ 支在 $W$，将 (4) 用于整个 $Z$ 后，再用联合完全正逼近的一致完全有界误差，得
$$
\begin{split}
 P_\lambda C_s^* Z C_s P_\lambda
    &=P_\lambda e^{isH}V(-s/R)ZV(s/R)e^{-isH}P_\lambda
                                                    +O(e^{-cR^\sigma})\\
    &=P_\lambda \sum_i X_i e^{isD_0} B_i e^{-isH}P_\lambda
                                                    +O(e^{-cR^\sigma}).
\end{split}                                                         \tag{5}
$$
误差按 $\|Z\|\le1$ 计，因 $e^{isH}$ 在末端变为 $e^{isD_0}$。

记 $f(E)=\int e^{isE}k(s)\,ds$，则 $0\le k(s)\le C e^{-c|s|^\nu}$ 且积分为一。右侧主项的全实轴完全有界范数至多 $e^{C R^\mu}$，用[低带核展开](../modular/toeplitz.md#次指数的幂次)将中间酉分成标量与固定低带即可。同法对 $s$ 的一阶导数也有此界。因而 $|s|>s_0R$ 的积分小于 $e^{-c'R^\nu}$。在短段用网宽 $e^{-R}$ 的正求积，每格取 $k(s)$ 的积分作权，无须选择一族可测的 $C_s$。记所得左侧平均所用的收缩映射为
$$
                \Phi(Z)=\sum_s w_s C_s^* Z C_s,\qquad
                 w_s\ge0,\quad\sum_s w_s\le1 .
$$
把 (5) 的右输入取为真空，$f(D_0)=f(H)$，得
$$
 \left\|P_\lambda\Big(\Phi(Z)\Omega-
                       \sum_i X_i f(H)B_i\Omega\Big)\right\|
                                  \le C e^{-cR^\sigma}.               \tag{6}
$$
同时由[真实酉群的证明](../modular/flow.md#把生成元本身放进矩形)，
$\|(V(s/R)-1)\Omega\|\le C |s|R^{-\kappa}+C e^{-cR^\sigma}$。具体地，换为同页 $e^{isK/R}$，在该页的 (4) 中取真空列便有 $\|K\Omega\|\le CR^{1-\kappa}$。故 (4) 给
$$
                   |\langle\Omega,(\Phi(Z)-Z)\Omega\rangle|
                                      \le C R^{-\kappa}.
$$

## 从压缩得到向量范数

对支在 $W$、带任意标号的收缩 $A$，在 (6) 取 $Z=A^*J$。于是
$$
     \|P_\lambda A^*(\xi(J)-\Phi(J)\Omega)\|
                                  \le C e^{-cR^\sigma}.              \tag{7}
$$
这里使用了 $C_s$ 与 $A$ 的严格交换。与上一节末式合用即得 (1) 的第二项。

为去掉 (7) 的输出限制，在包住 $B$ 的固定有界矩形内采用核展开，外变量取一。有正规泛函 $\omega_j$ 和 $v_j\in P_b\mathcal H$ 使
$$
          f(H)Y\Omega=\sum_j\omega_j(Y)v_j,\qquad
         \sum_j\|\omega_j\|\|v_j\|\le e^{C R^\mu}.
$$
确实，只需在 $Y$ 两端取 $P_b$，左乘 $f(H)$ 再作用于 $\Omega$。故
$$
       \xi(J)=\sum_j A_j v_j,\qquad
           A_j=(1\otimes\omega_j)(J),\quad
            \|A_j\|\le\|\omega_j\| .
$$
此式给出所需的正规延拓。将 $A_j$ 代入 (7)，用 $v_j\in P_\lambda\mathcal H$ 并求和，得
$$
             |\|\xi(J)\|^2-\langle\xi(J),\Phi(J)\Omega\rangle|
                                        \le C e^{-c'R^\sigma}.
$$
由于 $\Phi(J)$ 为收缩，这给出 (1) 的第一项。展开平方范数得 (2)。最后 $A_j$ 全支在 $L$，故 $D\xi(J)=\sum_j A_j Dv_j$，用同一费用即得 (3)。本论证未将 $f(H)$ 换成在交错乘积之间作用的完全正映射。
