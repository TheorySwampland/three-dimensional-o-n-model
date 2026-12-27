# 临界回拉的正向误差有额外空间幂

**研究推导，待复核。** 固定[整张粗表](private.md)的平稳通道，$\mathcal P=\sum_{a\in J_b}\mathcal L\tau_a$ 为整格势的正向更新，
$$
             B F=E[F(A^1)\mid A^0],\qquad R=b^{-3}B
$$
为势的两种回拉，$R$ 含体积因子。本页不限于已提升的根。记 $\mathcal B_{p,d}$ 为[局部势的空间](upgrade.md#三次方权的势和根)将三次方换成 $d$ 次方，$1<p<\infty$。先在全空间估计，使用低能谱时取有限群不变部分。$\mathcal B_{p,3}=\mathcal B_p$。

## 临界幂的一步比较

取 $p>s>1$、$\delta>0$。有 $\eta,\epsilon>0$，使所有 $F\in\mathcal B_{p,3+\delta}$ 满足
$$
 \boxed{\quad
       \|(\mathcal P R-1)R^n F\|_{\mathcal B_{s,3+\eta}}
                         \le C e^{-\epsilon n}\|F\|_{\mathcal B_{p,3+\delta}}.
       \quad}                                                       \tag{1}
$$
和式中没有先取根梯度，故仍保留所有整体平移信息。

写 $N=b^n$，沿用[物理条件期望](private.md#算子与单点影响)。在 $s<t<p$ 的某个中间阶，
$$
      R^nF=N^{-3}\mathcal R D_N UF+E_n,\qquad
          \|E_n\|_{\mathcal B_{t,3+\eta}}\le
                                  C e^{-\epsilon_0 n}\|F\|_{\mathcal B_{p,3+\delta}}
                                                                    \tag{2}
$$
于充分小 $\eta>0$。这是[临界三次方权 (5)](private.md#在临界三次方权中求和)的同一证明。在支撑 $r$ 的输入上，按半径 $2N(r+1)$ 分段，前段最多再付 $C N^\eta(1+r)^\eta$，可被 $c_*^{\alpha_p n}$ 及输入的 $\delta$ 吸收，后段由指数外尾直接求和。另一方面 $\mathcal P:\mathcal B_{t,3+\eta}\to\mathcal B_{s,3+\eta}$ 连续，按[实矩降阶的层分解](upgrade.md#三次方权的势和根)即可。

对物理局部变量 $W$ 有精确式
$$
      \mathcal P\big((bN)^{-3}\mathcal R D_{bN}W\big)
          =N^{-3}\mathcal R D_N
                \left(\frac1{b^3}\sum_{e\in J_b}\tau_{e/(bN)}W\right).
                                                                    \tag{3}
$$
这是[物理变量经过一层](../modulus/packet.md#真实字母和局部物理变量的两种传播)，先把整格平移穿过 $\mathcal R$，再将支撑缩小 $1/b$。取 $W=U F$。对每个半宽 $r$ 的输入层，括号减去 $UF_r$ 的 $t$ 阶范数至多
$$
                 C N^{-\beta}(1+r)^{\delta/2}\|F_r\|_p
$$
对某个 $\beta>0$，见[单字母平移估计 (6)](phase.md#固定字母的平移余量)。用同一层分段上盖，从 $t$ 至 $s$ 至多付 $C N^\eta(1+r)^{3+\eta}$。最后取 $\eta<\min(\beta,\delta/2)$ 并满足 (2)，得到 (1)。

对于 $\mathcal B_{p,3+\delta}$ 中随 $n$ 缓增的一列 $F_n$，令
$$
            H_j=\sum_{n\ge0}R^n F_{j+n}.
$$
单项的 $\mathcal B_{p,3-\zeta}$ 范数至多 $C b^{-\zeta n}\|F_{j+n}\|_{\mathcal B_{p,3+\delta}}$，用实际支撑及条件平均。故次指数增长时 $H_j$ 在每个 $0<\zeta<3$ 的此类空间内收敛。由 (1)
$$
     A_j:=\mathcal P H_j-H_{j+1}
        =\mathcal P F_j+
           \sum_{n\ge0}(\mathcal P R-1)R^n F_{j+1+n}
                        \ \in\ \mathcal B_{s,3+\eta} .               \tag{4}
$$
时间增长也可用小于 $\epsilon$、$\zeta\log b$ 的固定指数。特别地，$F_n=F$ 时，写
$$
     A F=\mathcal P F+\sum_{n\ge0}(\mathcal P R-1)R^n F.
$$
有 $A(1-R)F=(\mathcal P-1)F$，直接由 (4) 的望远镜恒等式或由 $(1-R)^{-1}(1-R)F=F$ 得到。在上述定义中 $A$ 是算子，$A_j$ 是各份势的更新误差，$A^0,A^1$ 仍表示字母表。

## 误差的低层读数

现在只取内部两色带符号置换与全立方不变测试。写 $\gamma_\lambda=b^{3-\lambda}$。对 $\lambda\le3$，
$$
         J_\lambda\mathcal P=\gamma_\lambda J_\lambda,\qquad
                   J_\lambda R=\gamma_\lambda^{-1}J_\lambda .
$$
第一式为[物理低层的平移](../modulus/packet.md#低能读数在一步下封闭)，第二式由 $UB=D_bU$。二者先对柱函数成立，对任一三次方权的弱矩势，由[单个实矩下的连续性](../modulus/moment.md#单个有限矩和三次方以上的势尾)和降阶延拓。因此 (4) 给
$$
                    J_\lambda A_j=\gamma_\lambda J_\lambda F_j .
                                                                    \tag{5}
$$
并没有把 $J_3$ 直接作用于只有 $3-\zeta$ 次方层权的 $H_j$。

## 高层实矩的整份求和

下面记录 (4) 所用的一个实谱推论。对任意 $p>s>1$、$\eta>0$，有 $\epsilon'>0$ 使
$$
  \left\|\mathcal P^k F-\sum_{\lambda\le3}\gamma_\lambda^k
                                            U_\lambda^{\rm cell}J_\lambda F
           \right\|_{\mathcal B_{s,3}}
            \le C b^{-\epsilon'k}\|F\|_{\mathcal B_{p,3+\eta}} .
                                                                    \tag{6}
$$
可以把输出权略提高到 $3+\eta'$，$0<\eta'<\eta$。这与[同一带权 Banach 空间中的展开](../sampling/potential.md)的区别是，输入和输出允许损失实矩及空间幂，给定通道后无需按 $\eta$ 重选倍率。

证明只须把[不扩大支撑费用的估计](../modulus/moment.md#不扩大势的支撑费用)在最后取根梯度的地方改成输出层权。给出各处代价。对单层 $F_r$，$N=b^k$，$N<C_0(1+r)$ 时，$\mathcal L^k\tau_e F_r$（$e\in J_N$）在目标层权的首段至多付 $C(1+r/N)^{3+\eta'}\|F_r\|_p$，余项同界。确实终端坐标中首段取到 $C(1+r/N)$，随后用[终端空间尾](../relative/reverse.md#固定输入的空间层尾)的 $p$ 至 $s$ 条件总变差插值，输入所需的历史全在首段。对 $e$ 求和至多付
$$
          C N^3(1+r/N)^{3+\eta'}\|F_r\|_p .
$$
低层提升有全部矩和层权，去掉项只需 $C\sum_{\lambda\le3} N^{3-\lambda}(1+r)^\lambda\|F_r\|_p$。因此此段总费用可由 $C(1+r)^{3+\eta'}((1+r)/N)^\omega\|F_r\|_p$ 上盖，$\omega>0$ 可任取小数。

在 $N\ge C_0(1+r)$ 时，照该文 (7) 先去掉球芽的纯层测试。球面余量及压缩后的单格修正，其 $p$ 阶范数总和至多
$$
                C(1+r)^3 ((1+r)/N)^\omega\|F_r\|_p
$$
于足够小的 $\omega>0$。对 $p>2$ 时，球面传播用[任意有限矩版本](digit.md#实段的空格)，修正用[高矩收缩](../relative/variation.md#整格势在所有有限矩的谱尾)。这些物理变量在终端尺度均支于同一固定盒。给定终端字母后到 $\mathcal B_{s,3+\eta'}$ 只需常数倍 $p$ 阶输入，由[后验的局部性](../modulus/label.md#后验的局部性)及 $p$ 至 $s$ 的插值，压缩单格项多付一次有界概率倒数。扣去的纯层测试用[全部有限矩的实谱尾](../relative/variation.md#整格势在所有有限矩的谱尾)换成相应右提升，其代价同样由上式控制。最后取 $\eta'+\omega\le\eta$，对 $r$ 求和即得 (6)。输入输出两个实矩间若需额外中间阶，可预先选在开区间内。

于是设 $D\in\mathcal B_{p,3+\eta}$ 有 $\partial D=0$。由[维三核为零](../modulus/detect.md)及[单个实矩的根展开](../modulus/moment.md)知 $J_3D=0$。确实每个 $\partial\mathcal P^kD$ 都为零，依次提取非衰减项即可。其余低层各自的提升也有零根梯度。令
$$
       Z=\sum_{\lambda<3}(\gamma_\lambda-1)^{-1}U_\lambda^{\rm cell}J_\lambda D
             -\sum_{k\ge0}\mathcal P^k
                         \left(D-\sum_{\lambda<3}U_\lambda^{\rm cell}J_\lambda D\right).
                                                                    \tag{7}
$$
由 (6) 收敛到某个 $s>1,\eta'>0$ 的 $\mathcal B_{s,3+\eta'}$，且
$$
                         \partial Z=0,\qquad (\mathcal P-1)Z=D .
$$
这里各项在根核中的保持使用[降矩与改写 (1)](upgrade.md#三次方权的势和根)。识别 $\mathcal P$ 作用后的极限时可再略降一个矩，或只在 $L^s$ 用其有界性。

应用于 $F_n=F$ 的情形，若 $\partial AF=0$，便有
$$
             \mathcal P(H_0-Z)=H_0-Z .
$$
这是取梯度以前的严格等式。对 $H_0$ 只得到亚临界层权，未由这份严格等式推出它有三次方权的另一代表。关于何时 $\partial A_j$ 确实为零，见[实际根的闭合](closure.md)。
