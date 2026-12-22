# 整层平均在面积以下全部增长时距的条件布朗极限

取三维最近邻单位球面模型，$2\le N<\infty$，固定有序点 $\beta$。用[扩散系数定理](coefficient.md)的周期真空柱、$A=L^2$、$m>0$、$\rho=m^2/A_T$、$M_k$。置
$$
         n_k=M_k/|M_k|,\qquad P_n=I-nn^{\mathsf T},
$$
零向量处任取，事件概率为零。$\mathcal F_k$ 是截至 $k$ 的全部层。以下为研究推导，待复核。

## 结论

取任意整数 $j=j_L\ge1$，$j=o(A)$，令
$$
   Z_L(t)=\sqrt{A/j}\,(M_{\lfloor jt\rfloor}-M_0),
                 \qquad t\ge0 ,
$$
在整数层时刻之间线性插值。令 $\sigma_n$ 为 $n^\perp$ 中的均匀单位方向律。对任意固定 $\lambda\ge0$，
$$
 \boxed{\quad
    \limsup_L\ \mathbb E\int
       \big|\mathbb E[e^{\mathrm i\lambda v\cdot Z_L(1)}
                                      \mid\mathcal F_0]\big|^2\,d\sigma_{n_0}(v)
                \le e^{-A_T\lambda^2} .
       \quad}                                                         \tag{1}
$$
这一步不限制分量数，也允许 $j$ 固定。特别有
$$
          \liminf_L\mathbb E|P_{n_0}Z_L(1)|^2\ge (N-1)A_T.
$$

若 $j\to\infty$，则对于每个 $D<\infty$，
$$
 \boxed{\quad
 \mathbb E\sup_{|u|\le D}
   \left|\mathbb E[e^{\mathrm i u\cdot Z_L(1)}\mid\mathcal F_0]
           -e^{-A_T |P_{n_0}u|^2/2}\right|^2\longrightarrow0 .
 \quad}                                                              \tag{2}
$$
给定 $\mathcal F_0$，$Z_L$ 的律在任意紧时间区间的连续路径空间上，按有界 Lipschitz 距离依概率趋近 $\sqrt{A_T}P_{n_0}B$ 的律，$B$ 为独立的标准 $N$ 维布朗运动。给定第零层，可同时读前后两段，极限用两份独立布朗运动。这里用[有序压强幂界](../ordered/thermal.md)在全部分量数验证[热迹条件](frequency.md#热迹条件与结论)。由此在 $1\ll j\ll A$ 无须先固定 $j/A$ 再把它送零，见[前一短时极限](chord.md#结论)。

## 一　在一张平面上增加角频率

写 $a=\sqrt{A/j}\to\infty$。取一对单位正交向量 $e,f$，以 $p$ 记它们张成的有向平面，取平面投影 $P_p$。对单位 $n$ 令
$$
     s_p(n)=|P_p n|,\quad
     \phi_p(n)=\arg(n\cdot e+\mathrm i n\cdot f),\quad
     v_p(n)=\frac{(n\cdot e)f-(n\cdot f)e}{s_p(n)} .
$$
$s_p=0$ 处不使用。固定 $0<\epsilon<1/2$，取光滑 $0\le\chi\le1$ 支在 $s>1-\epsilon$，在一的邻域等于一。写 $w=\mathbb E\chi(s_p(n_0))^2>0$，它与 $L,p$ 无关。取 $\lambda>0$，$q$ 为最接近 $m\lambda a$ 的整数。用第 $q$ 荷测试
$$
                   F=\chi(s_p(n_0))e^{\mathrm i q\phi_p(n_0)} .
$$
它只读第零层。沿 $j$ 步的谱乘子为 $e^{-jE}$。因为 $q\to\infty$，$q=o(A)$，由[有限截面小偏移下界 (5)](spectrum.md#一有限截面自身的真空)，支撑上
$$
                      jE\ge j E_q\ge d-o(1),\qquad
                      d=A_T\lambda^2/2 .                             \tag{3}
$$
这只用一个平面的体化学势二次系数。

记 $P$ 为平稳转移，$\Phi_L(u)=\mathbb E[e^{\mathrm i u\cdot Z_L(1)}\mid\mathcal F_0]$。对于固定 $p,\epsilon$，
$$
 P^jF=e^{\mathrm i q\phi_p(n_0)}\chi(s_p(n_0))\,
           \Phi_L(\lambda v_p(n_0)/s_p(n_0))+o_{L^2}(1).             \tag{4}
$$
事实上 $|M_0|\to m$，且[层差界 (3)](coefficient.md#一时间频带与无限格)给 $Z_L(1)$ 的一切固定阶矩一致有界。故在非零截断的区域，角差模 $2\pi$ 选最短代表，乘 $q$ 后与 $\lambda v_p(n_0)\cdot Z_L(1)/s_p(n_0)$ 相差依概率趋零。两端的截断之差同样趋零。取指数后均方逼近，再条件期望即得 (4)。

由 (3)，$\|P^jF\|_2^2\le w e^{-2d+o(1)}$。在 (4) 中将平面标架按 Haar 平均。给定 $n_0$，$s_p(n_0)$ 和 $v_p(n_0)$ 独立，后者的律是 $\sigma_{n_0}$，由固定 $n_0$ 的正交群作用即知。误差对标架一致，由旋转对称性成立。将等式除以 $w$ 后，$s$ 只在 $(1-\epsilon,1]$，用
$$
        |\Phi_L(u)-\Phi_L(u')|
                 \le |u-u'|\mathbb E[|Z_L(1)|\mid\mathcal F_0]
$$
即可先送 $L\to\infty$ 再送 $\epsilon\downarrow0$，得 (1)。$\lambda=0$ 显然。由 $|\mathbb E e^{\mathrm i X}|^2\ge1-\operatorname{Var}X$ 并对方向取平均，令 $\lambda\downarrow0$ 得二阶下界。

## 二　谱下界何时取等

以下 $j\to\infty$，在[全部层差二阶矩 (2)](coefficient.md#定理)成立的范围。由第一节下界，
$$
        \mathbb E(n_0\cdot Z_L(1))^2\longrightarrow0 .
                                                                         \tag{5}
$$
将 $j$ 换为 $\lfloor tj\rfloor$ 时对任意固定 $t>0$ 同样成立。整体正交不变给 $Z_L(t)$ 在给定 $n_0$ 后的切向二阶矩矩阵是 $P_{n_0}$ 乘一个与 $n_0$ 无关的数。此数趋于 $t A_T$。

仍用第一节同一个 $F$，记 $\xi_L$ 为其在能量 $jE$ 上的谱概率，除以 $w$ 归一。对固定 $t>0$，
$$
 \limsup_L\int (1-e^{-t x})\,d\xi_L(x)
                         \le \frac{td}{(1-\epsilon)^2}.               \tag{6}
$$
左端的 $t$ 可换为 $\lfloor jt\rfloor/j$，因为两乘子在 $x\ge0$ 上一致接近。于是积分等于 $\mathbb E|F(s_{\lfloor jt\rfloor})-F(s_0)|^2/(2w)$，这里 $s_i$ 临时表示层构形。按 (4) 的取条件期望前的角差逼近，再用 $1-\cos u\le u^2/2$ 和上述切向二阶矩，得到 (6)。

$\xi_L$ 在加入无穷远点的紧化上的每个极限支在 $[d,\infty]$，令 $t\downarrow0$，(6) 排除无穷质量且给出第一矩至多 $d/(1-\epsilon)^2$。故
$$
    \limsup_L\frac1w\|P^jF-e^{-d}F\|_2^2
             \le d\big[(1-\epsilon)^{-2}-1\big],
$$
因 $x\ge d$ 时 $|e^{-x}-e^{-d}|^2\le x-d$。按第一节的标架平均并送 $\epsilon\downarrow0$，得到
$$
       \mathbb E\int |\Phi_L(\lambda v)-e^{-d}|^2 d\sigma_{n_0}(v)
                   \longrightarrow0 .
$$
对有限个半径同时成立。在条件一阶矩至多 $K$ 的事件上，球内函数有一致 Lipschitz 常数；若某方向误差大于固定正数，则某个固定小球冠内误差也有正下界。所有同半径球冠的测度相同，$N=2$ 时用两个原子。取半径细网，再用一致一阶矩放开 $K$，得切向球内一致结论。最后由 (5) 补回法向，即得 (2)。

## 三　条件路径律

在每个有限时间网格上，对相邻时刻的增量使用 (2) 和平稳性，时距乘上相应的 $j$ 后取整。由[层差次高斯估计 (3)](coefficient.md#一时间频带与无限格)，有限时间内各起始方向均与 $n_0$ 相差趋零。故从后往前作条件期望时，可把各步特征函数因子中的投影都换成 $P_{n_0}$，误差在一次均值趋零。得到联合增量条件特征函数的同一收敛。

同一层差估计给线性插值过程的一致四阶增量界 $C|t-s|^2$，从而无条件律紧。条件律作为随机概率测度也紧。具体地选一列紧集使各集外无条件概率至多 $\delta 2^{-2l}$，由 Markov 不等式，同时将各集外条件概率压至 $2^{-l}$ 的失败概率至多 $\delta$。任一条件律和 $n_0$ 的联合聚点在可数稠密时刻及参数上的特征函数已经确定，故条件律几乎必然是对应方向的投影布朗律。该律对方向弱连续，得所述距离收敛。前后两段的结论用真空链的可逆性和给定当前层的条件独立即可。
