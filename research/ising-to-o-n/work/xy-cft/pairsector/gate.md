# 分裂真空的谱尾只需小于三分之二次幂

**研究推导，待复核。** 用[局部交换](swap.md)与[低能带上的全荷读出](band.md)。仍记 $X$ 为原两盘单态上的闭列，$\widehat X$ 为分裂后的列，$o$ 为两份真空。假设 $X,X^*$ 在 $\mathcal G_\gamma\cap\mathcal L$ 满足[指数损失 (5)](exponential.md#允许指数增长的形式)，但现在只要求
$$
                         0<\tfrac32\alpha<\gamma<1 .
$$
则对某 $\epsilon>0$ 有
$$
       \boxed{\qquad
       \|\mathbf1_{\{|\widehat X|>N\}}o\|
           \le C\exp\{-c(\log N)^{1+\epsilon}\}\quad(N\ge2).
                \qquad}                                            \tag{1}
$$
常数可在有共同上盖的列上统一选取。特别，[单对的条件判据 (1)](fractional.md#无权应力响应判据只需低于半次幂的指数增长)中允许任意固定 $0<\alpha<2/3$。只须改选 $\gamma,\beta$ 使 $3\alpha/2<\gamma<\beta<1$，并在分裂真空处使用 (1)。未证明带间增长条件自动成立。

## 使两份场交换的低带读数

令 $\mathcal D=D_\otimes$，$\mathcal E_M=\mathbf1_{\{\mathcal D\le M\}}$，$M\ge2$。在[交换算子 (2)](swap.md#一枚平滑的局部交换算子)中选 $V$，仍要求 $|\langle o,V o\rangle|>0$。这里先对原始交换算子作紧支在恒等附近的**共同共形群**光滑平均，再作小的 Gevrey 指数 $\beta$ 的共同径向时间平均。这样 $V$ 对所有共同共形生成元都有有界交换子，又有
$$
       \|e^{a(1+\mathcal D)^\gamma} V^*
                         e^{-a(1+\mathcal D)^\gamma}\|\le C_a .
                                                                    \tag{2}
$$
后一式按单位带由最后的时间平均得出。所有平均仍给同一局部交换，因为两份场作同一个几何运动，内盘和外盘的余量可预留。支撑仍在两份固定有界盘内。

以 $S_s$ 表长度乘 $s$ 的酉，在双份空间同时伸缩，记 $\alpha_s$ 为相应共轭。在一只与原来两盘都正离的小盘 $O$ 上，取[各型的准备 (2)](band.md#各荷型的准备)及[回单态的正算子 (3)](band.md#投影的共同下界)，令
$$
                  Y_M=V(C_L\otimes1)V^*,\qquad L=C_* M.
$$
下文说明可以选择固定 $C_*$、盘 $O$ 及 $\delta>0$，使 $0\le Y_M\le C$，并有
$$
          \mathcal E_M \alpha_{\delta/M}(Y_M)\mathcal E_M
                                             \ge c\,\mathcal E_M .
                                                                    \tag{3}
$$

取 $s=\delta/M$。先令 $\delta$ 充分小，由[双份小盘界 (1)](band.md#小盘估计)用于 $VV^*$，任一 $\mathcal E_M$ 中的单位向量 $v$ 都满足
$\|w\|\ge c_V>0$，其中 $w=\alpha_s(V)^* v$。所有共同生成元同 $V^*$ 有有界交换子，且伸缩把 $\mathcal D$ 变为系数 $O(s^{-1})$ 的李代数组合，所以
$$
                         \|\mathcal D w\|\le C_{V,\delta} M .
$$
再选 $C_*$ 充分大，使 $(1-\mathcal E_L)w$ 的范数小到可以用 $C_L$ 的一致范数吸收。最后令 $O$ 半径充分小，使 $s\,\operatorname{rad}(O)(1+L)$ 满足[投影下界 (3)](band.md#投影的共同下界)。该下界的常数可与 $O$ 大小无关，故选取顺序可行。$\mathcal E_L w$ 的第一槽也在 $E_L$，因此在它上面用该下界，再由范数误差得 (3)。

## 在原比例的一小段上取平均

写 $A$ 为共同伸缩的生成元，$e^{-ixA}$ 对应长度乘 $e^{-x}$。固定充分小的 $d_0>0$，置
$$
              Z_M=\frac{1}{2d_0}\int_{-d_0}^{d_0}
                              \alpha_{e^{-x}}(Y_M)\,dx .
$$
对任意 $\kappa>0$ 存在 $C_\kappa$ 使
$$
      \boxed{\qquad
        \mathcal E_M Z_M\mathcal E_M
             \ge \exp[-C_\kappa M^{2+\kappa}]\,\mathcal E_M .
             \qquad}                                               \tag{4}
$$
确实，对任一 $\mathcal E_M$ 中的单位向量 $v$，函数
$f(x)=\langle v,\alpha_{e^{-x}}(Y_M)v\rangle$ 在实线上非负有界，
$f(\log(M/\delta))\ge c$。它在 $|\Im x|<\pi/2$ 全纯，任一较小闭带内上盖为 $\exp(C M)$。这是把伸缩移到两端，使用[伸缩的谱带解析宽度 (3)](../copy/frame.md#伸缩和盘模的解析宽度)，双份对角表示同样适用。也可在两端分两份 $E_M$，分别估计。

在宽度 $|\Im x|<b<\pi/2$ 的带内割去 $[-d_0/2,d_0/2]$，在 $R=\log(M/\delta)$ 处这段的调和测度至少 $c_b e^{-\pi R/(2b)}$。例如在一条固定正实部的竖段上，调和函数在 $|\Im x|\le b/2$ 有正下界，再向右解半条带的 Dirichlet 问题，第一本征函数给此下界。将两常数定理用于 $f$，取 $\pi/(2b)<1+\kappa$，得中间线段上确界至少 $\exp(-C_\kappa M^{2+\kappa})$。实轴导数由上述带界至多 $\exp(C M)$。故稍增 $C_\kappa$，区间平均仍有该下界，证得 (4)。

## 小时间区间内的方向估计

令 $P_N=\mathbf1_{\{|\widehat X|>N\}}$，$R_N=\pi(P_N)$ 在第一份物理空间。设 $U(t)=e^{it\mathcal D}$，选 $d_0$ 和 $t_*>0$ 足够小。对 $|x|\le d_0,\ |t|<t_*$，记 $g$ 为共同伸缩 $e^{-x}$ 后再作 $U(t)$ 的群元，$V_g,A_{\rho j,g}$ 为相应变换的算子。则
$$
             P_N V_g=V_g(R_N\otimes1),\qquad
                      [R_N,A_{\rho j,g}]=0 .
$$
第一式用局部交换的余量，第二式用 $O$ 的选取及类空分离。因 $R_N$ 内部不动，它与 $p$ 交换。于是对任意单位向量 $v\in\mathcal E_M$，
$$
   \|P_N\, U(t)\alpha_{e^{-x}}(Y_M)U(t)^*v\|
       \le C\sum_{\rho,j}
          \|(R_Np\otimes1)(A_{\rho j,g}\otimes1)V_g^*v\| .
                                                                    \tag{5}
$$
这里 $R_Np$ 正是单态空间上 $X$ 的绝对值谱投影在第一份全空间补零。

由 (2)、[有界元的指数权 (4)](band.md#投影的共同下界)及[共同群的指数权保持 (3)](exponential.md#曲面时间和局部酉)，存在固定 $a>0$ 使
$$
    \|e^{a(1+\mathcal D)^\gamma}(A_{\rho j,g}\otimes1)V_g^*v\|
                                           \le \exp(C M^{2\gamma}).
$$
具体把同一个 $g$ 的共轭提到乘积两端，有限次缩小权后在输入只花 $\exp(C M^\gamma)$，其余代价是 $L=C_* M$ 的幂指数。$p\otimes1$ 不增大左侧。用[列的高次矩 (6)](exponential.md#允许指数增长的形式)处理每一项，按[小区间的谱尾 (3)](swap.md#小区间的谱尾)优化整数幂，所得上盖为
$$
               C\exp\{C M^{2\gamma}-c(\log N)^{\gamma/\alpha}\}.
$$
(5) 的项数由[物理带秩](../copy/purity.md#结论)至多 $\exp(CM^{2/3})$。因此令 $K=(\log N)^{\gamma/\alpha}$，只要
$M^{2\gamma}+M^{2/3}=o(K)$，就有
$$
          \|P_N U(t) Z_M\mathcal E_M\|
                   \le C\exp(-c K),\qquad |t|<t_* .
                                                                    \tag{6}
$$
在 (5) 的输入用 $U(t)v$，再取 $x$ 平均即可。

## 先消去整条有限能带

由 (4) 选 $\xi_M\in\mathcal E_M$，使
$$
             \mathcal E_M Z_M \xi_M=o,\qquad
                    \|\xi_M\|\le \exp(C_\kappa M^{2+\kappa}).
$$
在上半平面看全纯算子函数 $P_N U(z) Z_M\mathcal E_M$。其范数有固定上盖，在实线小区间有 (6)。于 $iT,\ T\ge1$ 用调和测度，按任意两端单位向量取配对后得到
$$
         \|P_N e^{-T\mathcal D} Z_M\mathcal E_M\|
                               \le C\exp(-c K/T).
$$
作用于 $\xi_M$。其输出与 $P_N o$ 的差至多 $C e^{-TM}\|\xi_M\|$，因 $Z_M\xi_M$ 的真空以上直至 $M$ 的部分**全部为零**。所以
$$
        \|P_N o\|\le C \exp(C_\kappa M^{2+\kappa})
                            \big(e^{-cK/T}+e^{-TM}\big).
$$
取 $T=A M^{1+\kappa}$，$A>2C_\kappa+1$，再取
$M=c_0 K^{1/(3+2\kappa)}$，$c_0$ 充分小。满足 (6) 的条件，且得
$$
         \|P_N o\|\le C\exp\big(-c K^{(2+\kappa)/(3+2\kappa)}\big).
$$
取 $\kappa$ 充分小，使 $(\gamma/\alpha)(2+\kappa)/(3+2\kappa)>1$，即为 (1)。
