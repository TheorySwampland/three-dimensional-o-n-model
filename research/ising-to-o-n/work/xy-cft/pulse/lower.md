# 真实平面上三次底荷的单侧振幅下界

**研究推导待复核。** 用[三次底荷的大盒振幅 (1)–(2)](cube.md#结论)，保留该处的原格和 $0<a_*<\infty$。把物理长度单位再乘上正整数 $n$，在先前极限之后沿自由超滤令 $n\to\infty$。$P$ 不动，所以新单位下仍取得同一场。以下写 $[\,\cdot\,]$ 表包括这一步的全部超积，$\lim$ 表相应标量极限。令
$$
                    T=M/a_*,\qquad
                  t=\frac8{|B_1|}T=\frac6\pi T .
$$
$B_1$ 是欧氏单位球。以 $p_\Pi$ 表原格整张时间零面的真角概率。$\Omega$ 的原格概率代表为常数一。完整物理空间 $\mathcal K$ 嵌入这些概率二阶空间的超积，角正锥取[逐格的正部](../cofinal/polar.md#实正锥与乘法)。使用的标记 $Z_\epsilon$ 放在时间**负侧**，其热向量落在 $\beta=\bar\chi$ 荷，如[两壁混合 (4)](../pairball/mix.md#在任一子事件上只留同一物理荷)。取正侧并将制备反射可交换共轭标签。

## 结论

写
$$
          \psi_{(x,-h)}=(2h)^{-3}U(x)L_h v_\beta ,
             \qquad h>0,\ x\in\mathbb R^2 .
$$
对负半空间任一紧内长方体 $A$，记
$$
                   W_A=\frac1{|B_1|}\int_A\psi_z\,d^3z .
$$
积分按二阶向量。对任意原格面上非负实代表 $w$，$[w]=W_A$，有
$$
   \boxed{\qquad
              \lim\|(w-t)_+\|_{L^2(p_\Pi)}=0 .
          \qquad}                                                   \tag{1}
$$
这里 $w$ 及 $t$ 都可逐指标改变。对任意二阶一致有界的非负面读数 $g$，即使 $[g]$ 不在 $\mathcal K$ 中，仍有
$$
         \lim t E g\ \ge\ \langle [g],W_A\rangle .                   \tag{2}
$$
特别若 $[g]=h\in\mathcal K_\beta$，在两孔图 $\mathcal K=L^2(q)$ 有
$$
      \boxed{\qquad
          \lim t E g\ \ge\ \int h W_\beta\,dq,\qquad
              W_\beta=\frac1{|B_1|}\int_{B_1} e^{z\cdot P}v_\beta\,d^3z .
             \qquad}                                               \tag{3}
$$
右端允许无穷。$P$ 在指数内表示三个球图升算子。若 $t$ 在各行各自的格距极限中是同一个有限数，即可将逐行磁角代表及概率原样代入，本页不要求这些行共形。与[各行不动时的振幅比](../fixed/ratio.md)相比，此处尚未得到任意 $h$ 上共同截幅后的等号。

## 负半空间中的小盒

先把 $A$ 放在高度 $-h$ 满足 $h_0\le h\le h_1$ 的条带内，$h_0>0$。取有理 $s>0$，足够小。放下半宽 $s$ 的有限批闭立方盒 $Q_s(z_j)$，中心在 $A$ 内，互有严格正隙。以 $0<\theta<1$ 为每个小盒自己的平均范围，记 $F_j$ 为[同一盒的正标记](cube.md#任意严格内点的混合式) $F_{ns,n z_j}^\theta$。这里 $(ns)^3$ 同 $Z_\epsilon$ 的单位同步。具体地，在旧单位用制备 $Z_\epsilon$，新单位的点制备为 $n^3 Z_\epsilon$，因而原格函数 $F_j$ 不变。新的点宽为 $\epsilon/n$，固定 $n$ 时仍趋零。远点仍先在各固定 $n,s$ 上送无穷。按[同一单位的缩点比较 (4)](../pairball/median.md#逐时刻的正分布与共同的比较)，在迭代超滤内可同样用新单位的标准点。于是
$$
               [E(F_j\mid\Pi)]
                = \frac{s^3}{|Q_{\theta s}|}
                          \int_{Q_{\theta s}(z_j)}\psi_z\,d^3z .     \tag{4}
$$
这是在面预测前用真壁分隔。先取有限和，用[单点热向量 (2)](../fixed/board.md#结论)及空间平移，余项由固定正热隙的导数界给出。也可用小壁预测的[一阶位移估计 (4)](cube.md#任意严格内点的混合式)结合[整面纯化 (1)–(2)](../pairball/purify.md#结论)取得二阶逼近。

给 $\epsilon_0>0$，取
$$
                 D_j=\{1<F_j\le(1+\epsilon_0)T\}.
$$
则
$$
        \lim\| E[F_j\mathbf1_{D_j^c}\mid\Pi]\|_2
                \le C_{h_0}s^3 e_\theta+
                                 C_{h_0,\theta}s^{3+\kappa},        \tag{5}
$$
某个 $\kappa>0$，$e_\theta\to0$ 当 $\theta\uparrow1$，可依赖 $\epsilon_0$，与 $s,z_j$ 无关。确实对小壁的 $W=s^{-3}F_j\mathbf1_{D_j^c}$，按[严格内点混合的证明](cube.md#任意严格内点的混合式)，$m_s(W)\le C_\theta s^{-3}$。其在热时间 $\ge Bs$ 的向量只在 $\beta$ 荷，最低系数为
$$
                \lim \mu_{ns}^\theta(D_j^c)
$$
（壁及测试平移回原点）。故[底能以外的正隙 (5)](../pairball/mix.md#在任一子事件上只留同一物理荷)给 (5)，其中第一项的常数来自固定的单位底态热范数，不依赖 $\theta$。该系数至多取为
$$
      e_\theta=\limsup_{R\to\infty}\mathop{\rm Lim}
                         \mu_R^\theta\{F_R^\theta>(1+\epsilon_0)T\},
$$
因 $F_j\le1$ 部分至多付 $E G_{ns}$，逐固定 $n$ 为零极限。由大盒集中，$e_\theta\to0$。

## 互斥误差在整面二阶范数中仍小

对 $j\ne k$ 有
$$
              \lim\|E[F_j\mathbf1_{D_k}\mid\Pi]\|_2=0 .             \tag{6}
$$
以 $\vartheta$ 表关于零面反射。平方左端在每个原格上恰是
$$
            E[F_j(\vartheta F_j)\mathbf1_{D_k}
                                  \mathbf1_{\vartheta D_k}]
                 \le E[F_j(\vartheta F_j)\mathbf1_{D_k}] .
$$
三个小壁互离，均可在自由盒内以一份固定正隙的外删权上盖。确切地，在三份略放大的立方盒边沿同时切断，所选盒彼此不交，[固定比例分片的删边比较](../smoothing/collar.md#两次拆边的同点相乘)给联合密度的三权乘积上界。两份 $F_j$ 各有相应的外删一阶上界，按[平均标记的交叉权](cube.md#任意严格内点的混合式)即可。剩余的 $D_k$ 在真律下概率至多 $E F_k\to0$，用[自由盒反向一致可积](../smoothing/box.md#定理)得 (6)。盒数、间隙及 $\theta$ 均先固定，(6) 不需要相对小量。

将 $D_j$ 缩为 $D_j^*=D_j\setminus\bigcup_{k\ne j}D_k$，(5) 仍成立。逐格有
$$
                   \sum_j F_j\mathbf1_{D_j^*}\le(1+\epsilon_0)T .
$$
乘任意允许的非负面读数 $g$。用 (4)–(6) 后取极限，若 $\sup\|g\|_2\le1$，则
$$
 (1+\epsilon_0)\lim T E g\ \ge\,
    \left\langle [g],
          \sum_j\frac{s^3}{|Q_{\theta s}|}
                                \int_{Q_{\theta s}(z_j)}\psi_z\,d^3z\right\rangle
                -C_A e_\theta-C_{A,\theta}s^\kappa .               \tag{7}
$$
这里盒数至多 $C_A s^{-3}$。按边长 $2s(1+\delta)$ 的网格在 $A$ 内铺盒，$\delta>0$，先送 $s\downarrow0$。热向量在该区域按二阶范数一致连续，故和式趋于 $[8(1+\delta)^3]^{-1}\int_A\psi_z\,d^3z$。再送 $\delta\downarrow0$、$\theta\uparrow1$ 和 $\epsilon_0\downarrow0$。由 $t$ 的定义，得到 (2)。取 $g=(w-t)_+/\|(w-t)_+\|_2$，分母为零时取零，则 $E g(w-t)=\|(w-t)_+\|_2$，故 (2) 给出 (1)。

## 对所有非负测试的截幅

按[单侧积分 (2)–(3)](orthant.md#半空间映到球内)，在 $L^2(q)$ 中 $W_A\uparrow W_\beta$ 当 $A$ 递增穷竭半空间。该函数在 $\beta$ 荷上严格正、有限，见[保球权 (1)](../fixed/weight.md#积分与保测变换)。因此 (2) 给出 (3)。对 $[g]=h\ge0$ 及 $c>0$，还有整面超积中的序不等式
$$
                   [g\wedge ct]\ \ge\ h\wedge c W_\beta .          \tag{8}
$$
事实上先用 (1) 得右端改 $W_A$ 的式子，随后用 $h$ 的二阶支配送 $A$ 至半空间。于是
$$
           \lim_{c\to\infty}\lim\|(g-ct)_+\|_2=0
                                      \quad(h\in\mathcal K_\beta).
$$
若各行的 $t$ 在行内格距极限中固定有限，且 $\mathcal K_\beta$ 落在逐行磁空间的超积，这就是[振幅分档 (1)](packet.md#同一荷上的同一份尾)的 $c_\beta(t)=1$。若只在原格取代表，同样给出原格概率下的上截断结论。此处 (8) 是下界，不排除 $[g\wedge ct]$ 中还有额外的部分。
