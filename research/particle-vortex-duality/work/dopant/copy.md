# 将许多分离小盒分别移到独立真空

**条件定理，研究推导待复核。** 沿用[平顶近基态](stripe.md)、[压强化学势基态](state.md)的同一 $R$ 列和物理质量处方。记 $\sigma_R=\omega_{R,W_R}$ 为[剂量选择](state.md#选剂量与近基态)使用的**实际正规态**，必要时取两个端点构造的固定凸混合。$\omega_R$ 为同一模型同一单侧的无偏置真空。下面先只用平移平均的形式、$W_R\to\infty$ 和 $E_R(\psi_{R,W_R})\le C W_R^2$。

## 小盒的单向转移条件

第一份放 $\sigma_R$，第二份放 $\omega_R$。固定任一有界盒 $C$。对每个 $\varepsilon>0$，要求存在一个固定较大盒 $C'$ 和收缩列 $U_R$，各项在
$\mathfrak F_R(C')\bar\otimes\mathfrak F_R(C')$，满足
$$
    (1\otimes A)U_R=U_R(A\otimes1)\qquad(A\in\mathfrak F_R(C)).
                                                                    \tag{1}
$$
左端对列标签取恒等。令 $\alpha_s^\otimes$ 为两个 $D_R$ 生成的共同实时间平移。要求存在 $\delta>0$，使
$$
  \liminf_R\ \inf_{|s|\le\delta}
       \Re(\sigma_R\otimes\omega_R)(U_R^*\alpha_s^\otimes(U_R))
                                               \ge 1-\varepsilon .
                                                                    \tag{2}
$$
$C'$ 和 $\delta$ 可依赖 $C,\varepsilon$，不必在 $C$ 长大时控制它们。只须同一盒上一次转移，另一方向不需要。

## 结论

在 (1)–(2) 下，存在一份实际局部制备 $\tau_R$，即对某个固定盒 $C''$ 以及某个 $E<\infty$，
$$
  \tau_R(A)=\sum_i\omega_R(B_i^* A B_i),\quad
    B_i\in\mathfrak F_R(C''),\qquad
    \sum_i B_i^*B_i=1,\qquad \tau_R(D_R)\le E ,
$$
使对充分大的 $R$ 及所有 $0\le A\le1$ 属于 $\mathfrak F_R(C)$ 均有
$$
              \sigma_R(A)\le 4\tau_R(A)+2\varepsilon+4\sqrt\varepsilon .
                                                                    \tag{3}
$$
常数 $E$ 可以依赖 $C,\varepsilon$。

若另有[局部制备的磁逼近 (3)](column.md#两项真空检验)，以及[纯点匹配与正方形输入](../match/packet.md#输入和强收敛的含义)，则对任一固定局部盒的正收缩 $A_R$ 都有
$$
       \boxed{\qquad
       \omega_R(A_R)\to0\quad\Longrightarrow\quad
                                    \sigma_R(A_R)\to0 .
       \qquad}                                                      \tag{4}
$$
这里对 $A_R$ 无一致平移连续性要求。条件 (1)–(2) 仍需证明。

## 磨光与补全

固定 (2) 给出的 $\delta$。取非负积分一光滑 $k$ 支在 $(-\delta,\delta)$，
$$
    T_R=\int k(s)\alpha_s^\otimes(U_R)\,ds,\qquad
      V_R=\begin{pmatrix}
             T_R/2\\
             (1-T_R^*T_R/4)^{1/2}
           \end{pmatrix}.
$$
积分按强拓扑可取，$V_R$ 为等距列。时间导数有统一算子范数界，第一组由核导数的一范数，第二组用平方根在 $[3/4,1]$ 上光滑解析。两份定位只需在时间上固定扩大到 $C''$。记 $\lambda_R=\sigma_R\otimes\omega_R$，$\|B\|_{\lambda_R}^2=\lambda_R(B^*B)$。由 (2)，对充分大的 $R$，
$$
        \lambda_R(U_R^*U_R)\ge 1-2\varepsilon,\qquad
                      \|U_R-T_R\|_{\lambda_R}\le 2\sqrt{\varepsilon}.
$$
后一项用 $\|\alpha_s^\otimes(U_R)\|\le1$ 即可。由 (1)，$U_R^*U_R$ 与 $A\otimes1$ 交换，故
$$
 \sigma_R(A)\le
    \lambda_R(U_R^*(1\otimes A)U_R)+2\varepsilon
  \le 4\lambda_R(V_R^*(1\otimes A)V_R)
                           +2\varepsilon+4\sqrt{\varepsilon}.
$$
这里无需在磨光后保留 (1)。于是 $\tau_R(A)=\lambda_R(V_R^*(1\otimes A)V_R)$ 可用于 (3)。

将 $\sigma_R$ 分解为可数个向量泛函之和。对 $V_R$ 的每个标签，将第一份输入取为其中一个向量，第一份输出以正交基展开，得到属于第二份 $\mathfrak F_R(C'')$ 的 $B_i$。按 Parseval，
$\sum B_i^*B_i=1$，且恰给所述 $\tau_R$。这里只须实际可分 Hilbert 空间中的正常态，也可仅取作用在所有目标向量上的可分输出子空间。

## 独立接收盒

先写 $\sigma_R$ 为[一份平移平均 (3)](stripe.md#将正平顶的近基态移到原点)，略去 $R$ 下标，令 $W=W_R$、$\psi=\psi_{R,W_R}$。对 $y\in\mathbb R^2$，将 $V_R$ 仅在第一份平移 $y$，第二份不动，记为 $V_y$。令 $\tau_y$ 为 $\psi\otimes\Omega_R$ 经这次操作后第二份的边缘。按定义，
$$
           \tau_R=\int W^{-2}\rho(y/W)\,\tau_y\,d^2y .
$$
若有凸混合则先各自使用同一份操作，允许不同 $W$ 和 $\psi$，最后取混合。

在 $W\operatorname{supp}\rho$ 内取格网 $z+a\mathbb Z^2$ 的全部 $n$ 个中心，$a$ 充分大，使 $C''$ 的平移副本间严格类空。在 $\psi$ 之外另取 $n$ 份独立真空，每个 $V_y$ 改为从原来的 $\psi$ 所在空间到**各自的一份**新真空实施。令 $D_{\rm all}$ 是这 $n+1$ 份 $D_R$ 的和。不同位置的列元、伴随及一阶时间导数逐项交换，因为第一份有余量的强局域性，其余份之间根本不相交。令 $\mathcal V$ 为乘积等距列。在共同定义域上，
$$
   \mathcal V^* [D_{\rm all},\mathcal V]
             =\sum_y V_y^* [D_{\rm all},V_y] ,
             \qquad \Big\|\sum_y V_y^* [D_{\rm all},V_y]\Big\|
                                                    \le C_k n .
$$
乘积求导时用其它位置的等距性，允许可数标签，等式也可由强连续乘积的时间差商得到。由能量型域延拓，
$$
              \sum_y \tau_y(D_R)\le E_R(\psi)+C_k n .              \tag{5}
$$
确实对第 $y$ 份接收真空取有界的能量截断，所有别处操作均和此截断交换，故边缘仍是 $\tau_y$。送截断到无穷，第一份原空间剩余能量非负即可。

$n=O_{a,\rho}(W^2)$，$E_R(\psi)\le C W^2$。将 (5) 对 $z\in[0,a)^2$ 积分，再乘 $\|\rho\|_\infty W^{-2}$ 即得 $\tau_R(D_R)\le E$。只要 $C''$ 和 $k$ 固定，这个能量上界不随 $R$ 增长。若每一处都调用同一份新真空，(5) 中左端的可加性就没有这样的依据。

## 消去稀有事件

若 $\omega_R(A_R)\to0$，则对所有共同磁准备 $v_R^k$，
$$
                    \|A_R^{1/2}v_R^k\|\longrightarrow0 .
$$
在与 $C$ 严格类空的一个小双锥内用有界 XY 磁操作制备 $v^k$ 至任意精度，所需循环性由[实时间磁网的开放集循环性](../../../ising-to-o-n/work/xy-cft/modular/local.md)得到。由[纯点传递 (1)](../match/packet.md#输入和强收敛的含义)取相应 GG 局域元 $L_R$，有共同范数上界，且 $L_R\Omega_R$ 一致逼近 $v_R^k$ 到相同精度。故
$\|A_R^{1/2}L_R\Omega_R\|\le\|L_R\|\sqrt{\omega_R(A_R)}$ 即够。

因此对每个固定 $m$，$\|A_R^{1/2}P_R^m\|\to0$。将 $\tau_R$ 中各 $B_i\Omega_R$ 压到 $P_R^m$，按[磁逼近 (3)](column.md#两项真空检验)误差的平方和可任意小，故 $\tau_R(A_R)\to0$。在 (3) 先送 $R$ 再令 $\varepsilon\downarrow0$ 即得 (4)。同一论证也适于选定非主超滤上的极限。
