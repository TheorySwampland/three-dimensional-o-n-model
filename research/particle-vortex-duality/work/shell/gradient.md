# 光滑流窗只付过去各尺度的曲率和

**原格定理，研究推导待复核。** 取固定 $0<\beta<\infty$ 及[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体) $T_i=\mathcal T_{2^i}(\beta)$。写
$$
                B_j=1+\sum_{0\le i\le j} T_i .
$$
空和取零。$R=2^j$，$u$ 为支在单位立方体内、$C^{0,\alpha}$ 范数不超过一的实向量窗，$1/2<\alpha\le1$。在正向边 $e$ 的中点 $x_e$ 取 $A_e=R^{-1}u_i(x_e/R)$，$X=(I,A)$。对任意有限自由子图，边强度在 $[0,\beta]$，或全格自由态，
$$
       \boxed{\qquad
          \log\mathbb E e^{v X}
                 \le C_\alpha (v^2+|v|^3) B_j,\qquad |v|\le R .
       \qquad}                                                        \tag{1}
$$
盒和窗均可平移。这个上界的和式在全尺度 $T_i$ 有界时多付了对数，彼时应使用[统一的体积窗定理](../insertion/torus.md#一个二阶输入)。这里的好处是没有周期流的指数矩前提，也不引入依赖 $B_j$ 的指数常数。

## 全钉边界的仿射函数

设 $Q$ 为格边长 $L=2^l$ 的闭立方盒，$0\le l\le j$。把最外一层全部锁到零角。允许边强度减少。对常向量 $a$ 用 $d\varphi$ 记 $\varphi(x)=a\cdot x$ 的有向键差。则
$$
      \log\mathbb E^{+}_Q \exp\{(I,d\varphi)\}
             \le C (L|a|)^2 e^{C L |a|} B_l .                            \tag{2}
$$
先在边界加共同纵场 $t$。所有边界点的外场净源组成表 $N$，由内部守恒，$(I,d\varphi)$ 等于 $\sum_{x\in\partial Q}\varphi(x)N_x$ 或其反号。用[稳定源表 (5)](../../../ising-to-o-n/work/xy-cft/charge/hessian.md#线性读数只付自身方差)及 $\operatorname{osc}\varphi\le C L|a|$，对数矩至多是方差乘 $C e^{C L|a|}$。无须对内部普通边的流向表假设实稳定性。

记 $K_h(x,y)=\langle\sin\theta_x\sin\theta_y\rangle_h$，$h=t\mathbf1_{\partial Q}$。外源净数之和为零，不同点的净源协方差是 $-t^2 K_h(x,y)$，由实外角的两次微分得到。因此
$$
   \operatorname{Var}(I,d\varphi)=
          \frac12\sum_{x,y\in\partial Q}
                t^2 K_h(x,y)(\varphi(x)-\varphi(y))^2 .                  \tag{3}
$$
按 $s\le|x-y|_\infty<2s$ 分二进层，$1\le s\le L$。当 $s\ge32$，将 $x$ 分成 $O((L/s)^2)$ 个半径 $s/16$ 的面片。对每片 $P$，把与其中某点距离至少 $s$ 的所有边界点归为 $U$。该层中起点在 $P$ 的系数和满足
$$
        \sum_{x\in P,y\in U} t^2 K_h(x,y)
              \le T(t\mathbf1_P,t\mathbf1_U)
              \le 6\mathcal T_{s/16}.
$$
第一步用[横向核的场单调性](../../../ising-to-o-n/work/lee/response.md)撤去其它外场，第二步用[曲率增边](../../../ising-to-o-n/work/lee/phase/rayleigh.md)与[六面比较](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)。$U$ 在每片的四倍盒外。对 $s<32$ 逐点用同样的撤场，将两端全钉后按格点度数用局部梯度代价上界即可。将 $(\varphi(x)-\varphi(y))^2\le C s^2|a|^2$ 代入 (3)，再送 $t\to\infty$ 得 (2)。自由图上的外场极限也覆盖两端均已被固定的边。

## 子盒与余项

先在一张盒网将含窗的边全部分配给边长 $L$ 的格盒，$L\le R$ 为二幂。各盒允许共用边界，位于共用面上的边任择一盒归入，不重复计入。补上缺边至原盒，再把所有盒的外层都锁到同一角。由[纯虚偏移增边比较](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，这给指数矩上界。给出共同角后各盒的积分分别进行，盒外不带测试的部分在比值中消去。不同盒共有的点都已钉住，边仍按原分配。于是对数矩上界是各盒对数矩之和。对本来没有的边，可保留零边强，盒外若另有边则一并保留在无测试的部分。有限图先作这一操作，固定测试后可送自由极限。

令 $L$ 为不超过 $R/(1\vee |v|)$ 的最大二幂。只涉及 $O((R/L)^3)$ 个初盒。逐层把各盒分成八个子盒，在第 $n$ 层边长 $L_n=2^{-n}L$。用 $A_Q$ 表在该盒中心取的常向量 $v R^{-1}u(x_Q/R)$。在第一层取常向量 $A_Q$，其后每层取增量 $a_Q=A_Q-A_{\mathrm{parent}(Q)}$。最后边长一时，保留各边上真值减去最后中心值的误差。相应界为
$$
          L_n |a_Q|\le C (|v|L/R)2^{-(1+\alpha)n}
$$
于所有层，第一层记作 $n=0$，相应 $a_Q=A_Q$。末误差按末层同一右侧上界。

取 $2^{1-2\alpha}<\lambda<1$。在各增量上作 Hölder，权为 $(1-\lambda)\lambda^n$，末误差取余下权。每个增量再按对应层网格钉住全部边界，使用 (2)。除以权后 $L_n |a_Q|/((1-\lambda)\lambda^n)\le C_\alpha$，故 (2) 中的指数一致有界。末误差在边长一的全钉盒中逐边用 $\beta(\cosh t-1)\le C_\alpha t^2$。合计至多
$$
         C_\alpha B_j(R/L)^3(|v|L/R)^2
              \sum_{n\ge0}\left(2^{1-2\alpha}/\lambda\right)^n .
$$
这正是 (1)。每层内对数费用按盒数直接相加，未在同层的 $8^n$ 个小盒之间另用 Hölder。

## 缩短零点检验的水平区间

回到[单窗零点计数](zero.md)的 $Z_R$。固定窗形只使 (1) 的 $|v|\le R$ 改为 $|v|\le cR$。由 Jensen 和[有限边上界 (2)](zero.md#增长和容易的方向)，对 $0<\eta\le1$，$0\le H\le cR/4$ 有
$$
 \sum_{\substack{Z_R(w)=0,\ |\operatorname{Im}w|\le2\eta\\
                         |\operatorname{Re}w|>\eta H}}
               e^{-|\operatorname{Re}w|/(4\eta)}
                    \le C B_j e^{-H/8}+C e^{-c'R}.                    \tag{4}
$$
确实在 $l\le|\operatorname{Re}w|/\eta<l+1$ 的层上先用半径 $\eta(l+4)$ 圆盘计数。若 $2\eta(l+4)\le cR$，根数至多 $C B_j(1+l)^3$，否则用 $C R^3 e^{C\eta(l+4)/R}$ 和剩余权。故在[零点界 (9)](zero.md#缩窄检验带)可以把水平截距改成 $\eta H$，右侧括号中补上 (4)。

设 $T_k\to\infty$ 沿纪录步，$R=2^{k-b}$ 为[脉冲检验](pulse.md)的半径。假设此时 $V_R$ 有界，例如 $Y_R$ 有界。由于 $B_{k-b}\le 1+(k+1)T_k$，可取
$$
      \eta=\frac{4\pi v_*}{\log T_k},\qquad
      H=C_0(\log(2+k)+\log T_k).
$$
这里 $v_*$ 是该文固定的充分大参数，使 $\log Z_R(v_*)\ge cT_k$。取 $C_0$ 充分大，使 (4) 右侧一致有界。故仍至少有 $c'\sqrt{T_k}$ 枚根落在
$$
       \boxed{\qquad
         |\operatorname{Im}w|\le C/\log T_k,\qquad
         |\operatorname{Re}w|\le C\!\left(1+
                    \frac{\log\log(4+R)}{\log T_k}\right).
       \qquad}                                                         \tag{5}
$$
特别若自由流二阶矩一致有界，且对每个固定实紧区间，其某个固定复邻域内的零点数沿全列有界，那么任意 $\epsilon>0$ 都有 $T_k=O_\epsilon((1+k)^\epsilon)$。否则取赶上某个正幂的纪录步，(5) 的实部有界而虚部趋零，违反假设。尚未将这个慢增长断言提升到全尺度一致上界。
