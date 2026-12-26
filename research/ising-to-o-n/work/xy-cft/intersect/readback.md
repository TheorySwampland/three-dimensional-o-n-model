# 交叠两区的一次联合读回

**条件推导，待复核。** 以整层的真实量子因子作空间支撑。以下把两区联合交换压到一份正算子的标量变分。只要求在给定的端点及其像上选同一列，允许该列的成功概率很小。最后的变分下界尚缺。

## 向量表

输入空间写成 $\mathcal H_D\otimes\mathcal H_{D^c}$。输出的第一份物理空间与它相同，按另一切口写成 $\mathcal H_Q\otimes\mathcal H_{Q^c}$，其余输出为辅助 $\mathcal G$。允许相同的测试辅助并入输入的 $D$ 和第一份输出的 $Q^c$。以下所有 Hilbert 空间可分。

记 $P$ 为输入低能投影，$T$ 为第一份物理空间上的收缩，在辅助上补恒等。欲证 $P[T,Y_D]P$ 小。给定 $P$ 内单位向量 $\xi,\eta$，取
$$
   (v_1,v_2,v_3,v_4)=(\xi,\eta,T^*\xi,T\eta),\qquad
       \psi=\tfrac12\sum_{j=1}^4 v_j\otimes e_j
                     \quad\text{于 }\mathcal H\otimes F,
   \qquad F=\mathbb C^4 .
$$
可保留此未归一化向量。取一族收缩列 $J:\mathcal H\to\mathcal H\otimes\mathcal G$，容许带权直和，权的模平方和为一。记 $T'=T\otimes1$。要求各列都有
$$
 \begin{split}
        &\|(JT-T'J)\eta\|+\|(JT^*-T'^*J)\xi\|\le e,\\
        &|\langle J\xi,[T',Z']J\eta\rangle|\le e
            \qquad (Z'\in\mathcal B(Q^c\mathcal G),\quad\|Z'\|\le1).
 \end{split}                                                        \tag{1}
$$
第二行在直和后也须允许任意不同列之间的矩阵元。

令 $\zeta_J=(J\otimes1_F)\psi$，并写
$$
    \tau_J=(|\zeta_J\rangle\langle\zeta_J|)_{QF},\qquad
    \omega=(|\psi\rangle\langle\psi|)_{DF}.
$$
括号下标为保留的因子。取一份**新的** $Q$ 空间，不同于输入的 $D$，无论二者的几何是否重合。对 $QF$ 上正收缩 $Z$ 考虑
$$
        b(Z)=\inf_{\rho\ge0,\ \rho_{DF}=\omega}
                                  \operatorname{Tr}Z\rho_{QF},        \tag{2}
$$
其中 $\rho$ 在 $QDF$ 上。以下标量条件足够，
$$
    \boxed{\qquad
       \sup_J\operatorname{Tr}Z\tau_J\ \ge\ p\,b(Z)-\delta
               \qquad(0\le Z\le1),\qquad p>0,\quad\delta\ge0 .
      \qquad}                                                       \tag{3}
$$
在此条件下对所有收缩 $Y_D$ 同时有
$$
      |\langle\xi,[T,Y_D]\eta\rangle|
                  \le (2e+8\sqrt\delta+4\delta)/p .                    \tag{4}
$$

## 正部和纯化

$\{\tau_J\}$ 是凸集，因为允许带权直和。$\rho$ 的可选集也是凸集。正收缩 $Z$ 的集合超弱紧。按双线性极小极大，先固定 $\xi,\eta$，由 (3) 得
$$
    \inf_{J,\rho}\operatorname{Tr}(p\rho_{QF}-\tau_J)_+
           =\sup_{0\le Z\le1}
                  \big(p\,b(Z)-\sup_J\operatorname{Tr}Z\tau_J\big)
           \le\delta .                                               \tag{5}
$$
这里只在 $Z$ 一端用紧性。取任意 $\delta'>\delta$，有一份 $J,\rho$ 和一个正迹类 $E$，使
$$
          p\rho_{QF}\le \tau_J+E,\qquad \operatorname{Tr}E\le\delta' .
$$
令 $u$ 是 $E$ 的纯化，纯化空间与原来 $\mathcal H_{Q^c}\otimes\mathcal G$ 正交。令 $w$ 是 $\rho$ 在 $QDF\mathcal L$ 上的纯化。由上述支配，有从两份纯化空间的直和到 $D\mathcal L$ 的收缩 $B$，满足
$$
      (1_{QF}\otimes B)(\zeta_J\oplus u)=\sqrt p\, w .
$$
确实，对 $QF$ 上任意向量取部分内积，上式要求把左边未作用 $B$ 的向量送到右边相应的向量，范数比较正是该支配。先在闭张成上定义，再在正交补上补零。

另一方面，$w$ 与 $\psi$ 在 $DF$ 的约化相同，故写 $w=\tfrac12\sum_j w_j\otimes e_j$ 时，对所有 $Y_D$ 有
$\langle w_j,Y_D w_k\rangle=\langle v_j,Y_D v_k\rangle$。
取 $B$ 在第一份上的限制 $B_0$，并置 $Z'=B_0^*(Y_D\otimes1)B_0$。它是 (1) 第二行所许的收缩。由 $\|u\|\le\sqrt{\delta'}$，有
$$
     |p\langle v_j,Y_Dv_k\rangle
        -\langle Jv_j,Z' Jv_k\rangle|
                          \le 4\sqrt{\delta'}+4\delta' .
$$
对两对 $(3,2),(1,4)$ 合计时，二次项可只付 $4\delta'$，因为若 $u_j$ 为 $u$ 的四个坐标，则
$\|u_3\|\|u_2\|+\|u_1\|\|u_4\|\le\|u\|^2/2$。
相减并用 (1)，再令 $\delta'\downarrow\delta$，得 (4)。

## 同一参考上的两个算子

右边 (2) 可以不用列出任何通道，等价于
$$
    b(Z)=\sup\{\operatorname{Tr}K\omega:
        K=K^*\in\mathcal B(DF),\quad
                     1_Q\otimes K\le Z_{QF}\otimes1_D\}.               \tag{6}
$$
因子按下标重排。允许 $K$ 有负部。且若另限 $-N\le K\le1$，$N\ge2$，只使右边减少 $O(1/N)$，不涉及任何因子维数。

给出无限维的论证。先对 $M\ge2$ 设
$$
   b_M=\inf_{\rho\ge0,\ \operatorname{Tr}\rho=a}
        \left(\operatorname{Tr}Z\rho_{QF}
                         + M\|\rho_{DF}-\omega\|_1\right),
                           \qquad a=\operatorname{Tr}\omega\le1 .
$$
若 $\|\rho_{DF}-\omega\|_1=x$，由[平方根和同时纯化](../action/recovery.md#同时搬动一组向量)，扩大纯化空间后可改变该纯化至多 $\sqrt x$ 的向量范数，使边缘恰为 $\omega$。因此 $b_M\ge b(Z)+\inf_{x\ge0}(Mx-2\sqrt x)=b(Z)-1/M$。

将范数项写作 $\sup_{\|K_0\|\le M}\operatorname{Tr}K_0(\omega-\rho_{DF})$，取自伴球。按超弱紧性和极小极大，$b_M$ 为
$$
 \sup_{\|K_0\|\le M}
     \big(\operatorname{Tr}K_0\omega+a\,c(K_0)\big),
    \qquad
    c(K_0)=\inf\operatorname{spec}(Z_{QF}\otimes1_D-1_Q\otimes K_0).
$$
取 $K=K_0+c(K_0)$ 就满足 (6)，且 $-2M\le K\le1$。反向对任一延拓 $\rho$ 取迹即得。于是 (6) 及所说的附加范数约束都成立。

(3) 因而只须测同一四维参考上的 $K,Z$，满足上述算子序。若将 $K$ 限于 $[-N,1]$，只把 (3) 的误差增加 $O(p/N)$。任意给定的外部辅助已并在 $D$ 中，不增加四维参考的大小。

## 在角区中的两端条件

取 $Q$ 为方窗，$A\Subset W$ 是中心磁源所用时间锥以外的一张小角盒及其稍大盒，$D=A\cup Q^c$。对中心的一枚小量子插入，取内于两种传播时间余量的实时间平移，再作充分窄的原格能量转移滤波，得 $T$。选实偶 Gevrey 阶 $1/\nu$ 的紧支窗，按其 Fourier 一阶范数缩小至收缩。由[方窗的单位速度](../action/unit.md)、[角盒的单位速度](angle.md)及[独立辅助](amplify.md)，对某固定原格带 $P_\lambda$ 及足够小的 $s_0$，
$$
  \|P_\lambda[\alpha_s(T),X_W]P_\lambda\|
           +\|P_\lambda[T,Y_{Q^c}]P_\lambda\|
                         \le C e^{-c R^\nu},\qquad |s|\le s_0 R       \tag{7}
$$
对两类任意收缩含辅助成立，这里 $\alpha$ 按原格时间。具体从高斯窗改成 Gevrey 窗用[固定低频](../energy/frequency.md#频率窗)，只在略小的时间余量和充分小的固定频宽上使用。允许再减少 $\nu$。

取任意在 $W$ 及辅助上的收缩 $X$，辅助输入固定，输出保留，再按原格时间作相同类型的窄转移滤波，得一列 $J$。可取任意给定的足够小固定窗宽。取 $P=P_{\lambda/4}$，使两次转移的总宽小于 $\lambda/2$。在 $JT-T'J$ 中先保留 $P_\lambda$ 输出，按 (7) 平移 $T$ 及 Gevrey 时间尾即得 (1) 第一行，输出投影由转移界可去。第二行只须在 $J$ 输出端用 (7) 的方窗项，允许直和辅助。因而 $e=C e^{-cR^\nu}$。如能对这族列证明 (3)，且 $p^{-1}=e^{o(R^\nu)}$、$\sqrt\delta=o(p)$，便得 $D$ 上所有联合测试的交换趋零。这里 (1) 没有限制 $Y_D$ 的中间能量。

[两层交换保真度](../action/fidelity.md)的未滤波酉 $S$ 满足
$S\,\mathcal B_D\,S^*\subset\mathcal B_{Q^c\mathcal G}$，第二份副本及存储并入 $\mathcal G$。给它任意固定的辅助输入，所得未滤波等距 $J_0$ 总满足
$$
          \operatorname{Tr}Z\tau_{J_0}\ge b(Z).
$$
事实上把 (6) 中 $K$ 的 $D$ 因子用 $S$ 换到 $Q^c\mathcal G$ 上仍保持算子序。**未滤波**的列未必满足 (1)。反过来，已有的低能重叠只对 $Z=1$ 直接给出所需概率，未给出 (3) 中对一般正收缩的统一比较。例如两个单位向量有固定的非零内积，仍可有一个正交投影湮没前一向量而不湮没后一向量。用 (5) 表述时，缺的是约化态在允许的误差内支配一份相容延拓。
