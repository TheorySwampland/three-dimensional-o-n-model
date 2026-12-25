# 用一列真实时间块实现有号格距平均

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。由[整面算子估计](sandwich.md)，把[双倍磁阶的有号平均](../average.md)实现为同一格点态上一个固定强度的乘法比较。不同尺度的磁词之间允许有相互作用，不需要乘积律或热迹条件。以下的有界误差是无条件的，反向比较仍须证明。

## 所有二进尺度上的可和误差

取 $R_j=2^j$。令 $F_j$ 为任意固定次数以内的实或复偶磁词，各腿在 $M_j\asymp R_j$ 的单位下取[有界窗或正距点](sandwich.md#未取格距极限的结论)，支在 $Q_{M_j}$。可取绝对系数和有界的任意组合。写 $\mu_j=\mathbb E F_j$。所有几何常数和次数上界固定。可增大一次常数 $C_0$，取
$$
   L_j=\lceil C_0 R_j^2\rceil,\qquad B_j=B_{L_j}(F_j),\qquad
                          U_j=A^{2L_j}.
$$
$A$ 为真整面的一步正转移，$\Omega=1$。则
$$
   |\mu_j|\le C,\qquad
   \|B_j-\mu_j U_j\|\le C 2^{-j/3}.                                  \tag{1}
$$
第一式由 Wick 配对。用[反射下界](../../os/reflection.md) $X_M\ge c M^{4/3}$ 及[全列普通幂](../../large-charge/magneticpower.md) $g(t)\le C t^{-1-\epsilon}$，得
$$
       S(M_j,L_j)\le C M_j^{5/3}L_j^{-1-\epsilon}.
$$
故 (1) 由整面估计的式 (1) 直接得到。此处不挑选非高斯锚点。若取任意 $L_j\asymp R_j^B$，$B>5/3$，右端也可换成 $C 2^{-j(B-5/3)}$，所以容许任意给定的固定次幂损失。

还可在前 $N$ 个尺度使用同一份低能状态。令 $E_N$ 为 $-\log A$ 在 $[0,1/L_N]$ 的谱投影，$\rho_N$ 是该带上任一正迹一算子。对 $j\le N$ 有
$$
      \left|\operatorname{Tr}(\rho_N B_j)-\mu_j\right|
               \le C(2^{-j/3}+L_j/L_N).
$$
故任意这样的读数替换对前缀有号总和只作 $O(1)$ 的改动，包括每个格距取不同的状态。这条估计也适用于有号微分窗。

## 一个乘法公式

以下要求 $\mu_j\ge0$。对任意有限尺度集 $J$、任意排列和 $0\le t_j\le T$，写
$$
       Z_J(\mathbf t)=
           \left\langle\Omega,\prod_{j\in J}\exp(t_j B_j)
                                                  \Omega\right\rangle .
$$
在这里 $\exp(t_j B_j)$ 是**转移块**的指数。即在尺度 $j$ 连排 $n_j$ 个长度 $2L_j$ 的块，各在中央插入一枚 $F_j$，权为 $t_j^{n_j}/n_j!$，允许 $n_j=0$。所有尺度的块在同一时间轴上首尾相接。按整面 Markov 性，幂级数每项正好是这一列原格磁词的联合期望。固定尺度表时展开绝对收敛。

有
$$
    \left|e^{-\sum_{j\in J}t_j\mu_j}Z_J(\mathbf t)-1\right|
        \le \exp\left(C_T\sum_{j\in J}2^{-j/3}\right)-1 .             \tag{2}
$$
事实上 $C_j=e^{-t_j\mu_j}\exp(t_j\mu_j U_j)$ 是保持 $\Omega$ 的收缩。由 (1) 和指数的积分差式，
$$
        \|e^{-t_j\mu_j}\exp(t_j B_j)-C_j\|\le C_T 2^{-j/3}.
$$
逐项展开乘积，只留全取 $C_j$ 的项，其余总范数给 (2)。这说明只要起点越过某个固定门槛，误差已可小于任意预设正常数，且与块数无关。

若 $F_j$ 是格点余弦 $\cos(k\cdot\theta)$ 的非负线性组合，则更有
$$
   \boxed{\quad
        0\le\log Z_J(\mathbf t)-\sum_{j\in J}t_j\mu_j
                    \le C_T\sum_{j\in J}2^{-j/3}.
         \quad}                                                       \tag{3}
$$
因为这类读数乘积仍是同类，由[余弦正关联](../../infrared/scale.md#自由态与两个方向的反射)逐次分开最后一个因子，联合矩不小于各均值的乘积。故逐项下界求和给 $Z_J\ge\exp(\sum t_j\mu_j)$，上界用 (2)。单个余弦可有负值，正性用在联合期望上。

## 接到非高斯场

固定 $m$。用[平均式 (1)](../average.md#一个可在原格计算的量)的 $4m$ 个互异位置 $Y$，取原格实读数
$$
    F_{j,Y}=\left(\frac{R_j^3}{X_{R_j}}\right)^{2m}
         \cos\!\left(\sum_{i\le 2m}\theta_{[R_j y_i]}
                        -\sum_{2m<i\le4m}\theta_{[R_j y_i]}\right).
$$
这里 $X_R$ 按点积二点计。均值恰为该文 $S_{j,4m}(Y)$。固定避开碰撞和原点、反演不变的有界开集 $O_m$，闭包也避开这些集合。一致的 $C_0$ 与几何常数可用于 $Y\in O_m$ 及其反演 $IY$。最初有限个尺度若有取整碰撞，只需扩大 (1) 的常数。令 $Z_N(t,Y)$ 为上述前 $N$ 项、所有 $t_j=t$ 的一个标量，写 $w_d(Y)=\prod_i |y_i|^{-2d}$。则
$$
     \frac1N\log\frac{Z_N(1,Y)}{Z_N(w_d(Y),IY)}
          =L_{\{1,\ldots,N\},d}(Y)+O_m(1/N)                           \tag{4}
$$
在 $1/2\le d\le1$ 及 $Y\in O_m$ 上一致。故只要对无界多个 $m$ 有
$$
      \liminf_N\min_{1/2\le d\le1}
        \frac1N\int_{O_m}\left[\log
            \frac{Z_N(1,Y)}{Z_N(w_d(Y),IY)}\right]_+dY=0 ,
$$
就得到[同一份真实非高斯共形子列](../average.md#从有号平均选出一条真格距子列)。允许不同磁阶选择不同前缀。没有在指数插入后再取小参数导数。一个直接的未解比较是把分子的一串时间块换为分母的块，使总倍率至多为 $\exp(o(N))$。各个块内的反演会改变内部腿距，(3) 的正关联本身没有给这个方向。

## 截断到确定的有限表

还可在 (4) 中令每个 $n_j\le M$。记 $e_M(t)=\sum_{k=0}^M t^k/k!$，将 $\exp(t_j B_j)$ 换成 $e_M(t_j B_j)$。用 $e_M(t_j\mu_j U_j)/e_M(t_j\mu_j)$ 作比较收缩，逐项差界仍由同一个指数级数控制。下界仍可逐项使用正关联。因此 (3) 对应的主项换为 $\sum_j\log e_M(t_j\mu_j)$，误差界不变。每个 $M=M_N\to\infty$ 均使 (4) 的误差为 $o(1)$，因 $t_j\mu_j$ 一致有界。故各个比较可以只取有限个物理块，最大重复次数允许任意慢地增加。
