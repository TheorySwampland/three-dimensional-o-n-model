# 分别固定多个平面的电荷仍有指数多的低能态

取[总荷热迹](charge-entropy.md)的三维模型，$N\ge4$，$0<\beta<\infty$，横截面为面积 $A=L^2$ 的周期正方形，$L\ge4$。在 $2\le d\le\lfloor N/2\rfloor$ 个正交平面分别指定整数荷 $\mathbf q$。置
$$
       q=\sum_{i=1}^d |q_i|,\qquad j=q-\max_i |q_i|,
       \qquad 1\le q\le A,\qquad x=q/A,\quad e=E_q/A,\quad s=x^2/e .
$$
这里 $E_q=\log(\lambda_0/\lambda_q)$，由[正交平面荷合并](charge-sum.md)也是这个联合扇区的首能量。记 $N_{\mathbf q}(v)$ 为该扇区中满足 $\log(\lambda_q/\lambda)\le v$ 的本征值数，按重数计，$\mathcal H_{\mathbf q}(a)$ 为此扇区内 $(K/\lambda_q)^a$ 的迹的自然对数。以下为研究证明，待复核。

## 定理

有只依赖 $\beta,N$ 的正常数 $c,C$。若实数 $k$ 满足
$$
         k\le c E_q,\qquad ks\ge C,\qquad
                      j\ge C(ks+\sqrt k),
$$
则
$$
 \boxed{\quad
       \log N_{\mathbf q}(C k^2/q)\ge c k s,\qquad
         \mathcal H_{\mathbf q}(a)\ge c k s
                      \qquad(1\le a\le c q/k).
       \quad}                                                        \tag{1}
$$
这两个下界分别由同一份试验态得到。仅用第一个推第二个会损失一个 $s$ 因子。

例如固定 $x_0>0$，当 $x\ge x_0$ 时，只要 $j$ 大于某个常数，在该联合扇区就有
$$
           \log N_{\mathbf q}(C_{x_0} j^2/q)\ge c_{x_0}j .
$$
事实上这时 $s$ 与一同阶，$E_q$ 与 $q$ 同阶，取 $k$ 为 $j$ 的充分小固定倍数即可。也可以令 $k$ 为 $q\sqrt v$ 的小常数倍，得到
$$
 \liminf_{L\to\infty} A^{-1}\log N_{\mathbf q}(vA)
                                     \ge c_{x_0}\sqrt v              \tag{2}
$$
对每个充分小的固定 $v>0$，只须 $j\ge C_{x_0} q\sqrt v$。因而在至少两个荷各占固定比例时，[只固定总和的平方根下界](charge-entropy.md#五在一个能量区间中直接计数)保留到每一份这样的联合扇区。常数中省略了对 $\beta,N$ 的依赖。

## 一　沿一条曲线的旋转

沿用 $P=K/\lambda_q$ 和单位首态 $\psi$，后者各荷为 $(q,0,\ldots,0)$。试验态全在 $Q_1+Q_2=q$，其余指定荷均为零。下面第一、二、三轴是两列复变量上 $\mathrm{SU}(2)$ 的三个生成元，规范如[局部荷](charge-entropy.md#二局部荷的一阶与二阶读数)，第三轴为 $(Q_1-Q_2)/2$。

将逐点旋转改成同一条光滑曲线 $R(\phi)\in\mathrm{SU}(2)$ 上的 $R_i=R(\phi_i)$，$0\le\phi_i\le\pi$。若 $A(\phi)=R(\phi)^{-1}R'(\phi)$ 的范数至多为 $t$，则相应转动态仍有
$$
        \langle U_R\psi,(-\log P) U_R\psi\rangle
                        \le C_\beta t^2\sum_{i\sim l}(\phi_i-\phi_l)^2 .
                                                                         \tag{3}
$$
这里不同点的旋转未必对易，不能直接用逐点逆矩阵来抵消一阶项。

取第二条曲线 $S$ 满足 $S(0)=I,\ S'=-S A$。对任意 $u,v\in[0,\pi]$，
$$
         \|R(u)^*R(v)+S(u)^*S(v)-2I\|
                             \le t^2 |u-v|^2 .
$$
确实关于 $v$ 的导数为 $(R(u)^*R(v)-S(u)^*S(v))A(v)$，模至多为 $2t^2|u-v|$。用 $W_R$ 表示被共轭的横向作用，约定用 $R_i$ 作用到自旋。于是 $2W-W_R-W_S\le C_\beta t^2\mathcal E(\phi)$。在[对数能量证明 (3)](charge-entropy.md#一逐块旋转的对数能量)中用 $W_S$ 替代 $W_{-\theta}$ 即证 (3)。

## 二　相同倾角

令 $b=\lfloor\sqrt k\rfloor$，每个横向排入 $b$ 个边长 $l=\lfloor L/b\rfloor$ 的方块，共 $b^2\asymp k$ 个。由 $c_\beta x^2\le e\le C_{\beta,N}x$、$k\le c E_q$ 和 $ks\ge C$，可保证 $k\gg1$、$l$ 充分大及 $l^2 e\ge1$。在块 $D$ 取[独立转角的内外窗](charge-entropy.md#三独立小转角和熵) $g_D,f_D$，前者支在中央半块，后者在那里为一、靠边为零，二者格点能量均有固定上界。

记 $R_i(u)$ 为第 $i$ 轴上转角 $u$ 的群元，这一段的 $i$ 指生成元。取
$$
    t^2=ks/q,\qquad
         R(\phi)=R_3(\phi)R_2(t)R_3(-\phi) .
$$
$t^2=x k/E_q\le c$，且曲线满足 (3) 所需的导数界，允许绝对常数。各块独立公平取符号 $\sigma_D$，令 $\phi=\pi\sum_{\sigma_D=-1}f_D$。在各内窗上得到沿第二轴的 $\pm t$ 转角，所有位置的第三轴与自身旋像夹角都为 $t$。记转动态平均为 $\rho$。有
$$
 \boxed{\qquad
          S(\rho)\ge c_1ks,\qquad
          \operatorname{Tr}\rho(-\log P)\le C_1 s k^2/q .
        \qquad}                                                      \tag{4}
$$
能量用 (3)。熵仍在块 $D$ 上测 $\Pi_D J_1(g_D)$，$\Pi_D$ 是[局部次数截断 (6)](charge-entropy.md#二局部荷的一阶与二阶读数)。由该文 (10)–(11) 的前一个比值，当前符号的条件均值差平方与二阶矩上界之比至少为
$$
        c'\frac{t^2 x^2 l^4}{x l^2+x/e+t^2 e l^4}\ge c'' s .
$$
确实 $l^2\asymp A/k$ 且 $x/e=q/E_q\le C q/k$。同一二分熵差逐个取条件并相加即得 (4)。

相同倾角另给出第二平面荷的集中。以 $\operatorname{Tr}(\rho\,\cdot)$ 读取，有
$$
      m:=\mathbb E Q_2=q\sin^2(t/2),\qquad
             \operatorname{Var}Q_2\le C_2 ks .                      \tag{5}
$$
事实上移回转角后，$Q_2$ 在总荷 $q$ 上变成
$$
       q/2-\cos(t)J_3(\mathbf1)
          +\sin(t)\{J_1(a)+J_2(b')\},
$$
其中 $a,b'$ 是方位角的余弦、正弦，允许固定符号，$\mathcal E(a)+\mathcal E(b')\le C k$。前两项作用于 $\psi$ 恰给 $m\psi$，因为系数在全层相同。后两项均值为零，范数平方按[升降和式 (4)](charge-entropy.md#二局部荷的一阶与二阶读数)至多为 $C t^2(q+k x/e)$，这就给 (5)。没有使用第三轴的未截断局部二阶矩。

## 三　荷的移动与重数

在任一固定的正本征值空间上，若两个整数荷 $a,b$ 满足 $a>b$，其重数不大于将它们换为 $a-1,b+1$ 后的重数，所有其它指定荷保持不变。确实作用于这两列复坐标的全层 $\mathrm{SU}(2)$ 保持转移及其余各荷。写 $J_\pm=J_1\pm\mathrm i J_2$，则
$$
             \|J_-v\|^2-\|J_+v\|^2=(a-b)\|v\|^2 .
$$
这里用 $[J_+,J_-]=2J_3$，可直接在两个复坐标及共轭坐标上验证。因而走向较平均的一步有单射。不要求两荷非负。置换平面和逐平面反号不改重数。

令 $h=\min(j,\lfloor q/2\rfloor)$。只要 $|r|\le h$，则 $(q-r,r,0,\ldots,0)$ 的重数至多为 $\mathbf q$ 的重数。在 $r<0$ 时先移至 $(q,0,\ldots,0)$。对 $0\le r\le h$，首坐标至少为目标绝对值的最大值。具体地把目标绝对值降序排列。若第二坐标也已超过目标第二坐标，两个过量坐标可逐次给后面缺少者，否则只用第一坐标补所有缺额。每次给出者的当前值严格大于接收者，直到达标。由上面的一步单射即得。这里 $h\ge j/3$ 对 $q\ge2$ 成立。

## 四　截取荷和能量

先取 $D=\mathbf1_{\{|Q_2|\le h\}}$。也可再同时要求 $-\log P\le C_3 k^2/q$，两个谱投影对易。两种取法下均能令
$$
           \delta:=\operatorname{Tr}((1-D)\rho)\le \delta_0 s
$$
其中 $\delta_0>0$ 可任意预先选小。事实上 $h\ge C(ks+\sqrt k)/3$，可使 $h\ge2m$，再用 (5) 得 $4C_2ks/h^2\le\delta_0 s/2$。能量项由 (4) 取 $C_3$ 充分大即可。

记 $\rho_D=D\rho D/(1-\delta)$。与[总荷计数 (12)](charge-entropy.md#五在一个能量区间中直接计数)相同，因 $\operatorname{rank}\rho\le2^{b^2}$，
$$
            (1-\delta)S(\rho_D)\ge c_1ks-\log2-\delta k\log2 .
$$
再按 $Q_2$ 的精确整数值消去交叉项。若各值概率为 $p_r$、归一化块为 $\rho_r$，则
$$
      S(\rho_D)\le H(p)+\sum_r p_r S(\rho_r),\qquad
                H(p)\le C+\tfrac12\log(1+ks).
$$
确实 $\sum p_r(r-m)^2\le C_2 ks/(1-\delta)$，与整数上的概率质量正比于 $\exp(-(r-m)^2/(1+ks))$ 的分布比较即得。故先取 $\delta_0$ 小，再使 $ks$ 的固定下界足够大，有
$$
               \sum_r p_r S(\rho_r)\ge c_4 k s .                   \tag{6}
$$
这里损失只随 $ks$ 的对数增长，对只有很少电荷分到第二平面的情况也适用。

有能量截断时，每个 $S(\rho_r)$ 至多为第三节所给目标计数的对数，故得 (1) 第一式。只截荷时，在每块上用[对数和变分](charge-entropy.md#三独立小转角和熵)，热迹也可逐本征值按第三节放大。因此
$$
 \begin{aligned}
 \mathcal H_{\mathbf q}(a)
 &\ge\sum_r p_r\{S(\rho_r)-a\operatorname{Tr}(\rho_r(-\log P))\}\\
 &\ge c_4ks-a C_1 s k^2/(q(1-\delta)).
 \end{aligned}
$$
这给 (1) 第二式。整个过程没有把不同荷的简并首态重复计入指定的联合扇区。

## 五　变密度的临界应用

在[能量带](charge-band.md)的 Wick 反设下，固定 $4/3<\alpha<2$，$q=\lceil L^\alpha\rceil$。对所有满足 $j\ge\epsilon q$ 的荷分配，$\epsilon>0$ 固定，仍有[总荷热迹的超界频率](charge-entropy.md#四临界尺度)，即对任意固定 $M<\infty$，
$$
  \underline d\left\{\ell:\ L=2^\ell,\quad
     \inf_{\mathbf q:\,\|\mathbf q\|_1=q,\ j\ge\epsilon q}
                 \frac{L^2\mathcal H_{\mathbf q}(L)}{q^{3/2}}>M
                 \right\}\ge\sigma .
$$
这里取 $0<\epsilon<1/2$ 即可，$\sigma$ 同能量带 (1)。取 $k=c' q/L$，$c'$ 充分小。由[单步下界 (5)](charge-entropy.md#二局部荷的一阶与二阶读数)，$E_q\ge c q^2/A$，所以 $k/E_q\to0$，且 $s$ 有界。若 $E_q<\eta q^{3/2}/L$，则 $ks>c' q^{3/2}/(\eta L^2)$，趋于无穷。于是 (1) 适用，乘上 $L^2/q^{3/2}$ 后得到 $c c'/\eta$，固定充分小的 $\eta$ 即可。未在临界模型中证明能排除此增长的上界。
