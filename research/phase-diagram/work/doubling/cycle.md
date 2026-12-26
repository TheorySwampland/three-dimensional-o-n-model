# 有序柱上绕圈分拆的时间尺度与热响应

研究推导，待复核。三维零场最近邻，固定 $N\ge2$，$\beta$ 在有序紧区间 $J$。偶宽 $L$ 的正方形周期横截面，$B=L^2$，整数时间周期 $l$，$u=l/B$。记 $\lambda$ 为转移首值，$E_m$ 为一个平面第 $m$ 荷的相对首能量。

用[定荷绕圈](../../../ising-to-o-n/work/continuity/charge-cycle.md#结论)的实配对展开。每条圈先任意定向，时间绕数为 $w$。令 $\nu$ 为全部非零 $|w|$ 组成的分拆，$A=|\nu|=\sum|w|$，$K_j$ 为分拆内 $j$ 的出现数，$k(\nu)=\sum_jK_j$，
$$
                      z_\nu=\prod_j j^{K_j}K_j! .
$$
只指定一个活动平面，每圈独立抽取一个标签，赋给它 $+|w|,-|w|,0$ 的概率分别为 $1/N,1/N,1-2/N$。所有贡献之和为平面荷 $Q$。本页的 $\nu$ 在分色前读取，$A\ge|Q|$。

## 结论

存在 $\epsilon,c,C>0$，对所有充分大的偶宽以及
$$
       1\le m\le\epsilon\sqrt L,\qquad
                  u(m+1)\ge C\log(m+2)                               \tag{1}
$$
有以下估计，常数可以依赖 $J,N$。给定 $Q=m$ 后，
$$
 \boxed{\begin{aligned}
    \mathbb P(A>m\mid Q=m)&\le C e^{-c u(m+1)},\\
    \mathbb E\left[\prod_j(K_j)_{\underline{b_j}}\ \middle|\ Q=m\right]
        &=\prod_j j^{-b_j}+O(e^{-c u(m+1)})
                  &&\left(\sum_j j b_j\le\min(m,N-2)\right).
 \end{aligned}}                                                       \tag{2}
$$
下标为下降阶乘，$b_j$ 是非负整数。在 $A=m$ 上，所有绕圈都在活动平面且绕数符号为正。当 $m\le N$，整个分拆都有
$$
 \boxed{\qquad
        \mathbb P(\nu=\mu\mid Q=m)=\frac1{z_\mu}+O(e^{-c u(m+1)})
                                      \qquad(\mu\vdash m).
       \qquad}                                                       \tag{3}
$$
所以这些固定荷在 $l/B\to\infty$ 时已给出均匀置换的完整循环律。另如 $N\ge3$，$l$ 取固定正倍面积，$m\to\infty$ 且 $m\le\epsilon\sqrt L$ 时，全部绕数绝对值之和等于所给荷的概率趋一，恰绕一次的圈的平均数趋一。与[任意荷的固定截面结论](../../../ising-to-o-n/work/continuity/charge-cycle.md#结论)相比，(2)–(3) 只在有序内部、部分读数上使用较短时间。这里没有以远长于面积的时间代替所有情形中的先取时间极限。

### 真实能量

令 $Z_{\rm sel}$ 为下列任一未归一化配分，以原零场配分中的真实权重求和。

* 指定 $Q=m$，可附加 $A=m$，还可乘 (2) 中的阶乘乘积。
* $m\le N$ 时只指定无色分拆 $\nu=\mu\vdash m$。也可再指定 $Q=m$。

若 (1) 中进一步取 $u(m+1)/\log L\to\infty$，则对每个固定 $r\ge1$，允许按 $r$ 减小 $\epsilon$ 后，有 $b>0$ 使得
$$
  \boxed{\quad
     \frac{B}{l\,m(m+N-2)}
           \partial_\beta^r(\log Z_{\rm sel}-l\log\lambda)
                  =-\partial_\beta^r\frac1{2\rho}+O(L^{-b}).
  \quad}                                                            \tag{4}
$$
$\rho$ 为体刚度。首阶左侧的 $\beta\partial_\beta\log Z_{\rm sel}$ 即相应乘权下的全部边副本数均值。这里还未确定该均值与真空层均值乘 $l$ 之差的符号。

## 无色表和扭转迹

写 $Z[\nu]$ 为只指定该无色分拆的配分，$a_\nu=N^{-k(\nu)}Z[\nu]/\lambda^l$，$M_j=\sum_{\nu\vdash j}a_\nu$。对 $g\in O(N)$，在时间接缝用 $g$ 扭转一层，有
$$
      Z_g/\lambda^l=\operatorname{Tr}(gP^l)
        =\sum_\nu a_\nu\operatorname{Tr}
                             (g^{\otimes|\nu|}\sigma_\nu) .            \tag{5}
$$
$\sigma_\nu$ 是循环型为 $\nu$ 的任一置换。确实每个绕圈把原来的 $N$ 换为 $\operatorname{tr}(g^{|w|})$，各圈相乘正是张量迹。实正交变换的负幂与正幂同迹。级数由普通正配分支配。$M_j$ 也等于在 $Q=A=j$ 时的配分除以 $\lambda^l$，因为所有非零绕数圈都只能选正标签。因此若 $T_j$ 是 $P^l$ 在指定平面第 $j$ 荷的迹，则 $M_j\le T_j$。

用[全部偶宽](even.md)的[首副本和谱隙](filter.md#结论)，一致性见[紧区间谱隙](cap.md#只需补空间的谱隙下界)。每一阶球谐首副本只含绝对值不大于该阶的荷，最高正荷重数一。对 $l\ge4L$ 及任意 $j\ge1$，
$$
  0\le T_j-e^{-lE_j}
        \le \sum_{k>j}C(k+1)^{N-2}e^{-lE_k}
               +C L^{(N-1)/2}\exp[-c_0 l/L-lE_j/2] .                 \tag{6}
$$
事实上首副本之外留 $L$ 步取总迹，一半时间用 $E_j$，剩余至少四分之一用补空间谱隙。这里的 $c_0>0$ 可按 $J$ 选定。

取 $\epsilon$ 充分小。由[首能量的统一估计](window.md#结论)、[荷凸性](../../../ising-to-o-n/work/continuity/charge-face.md)及[虚角下界](../../../ising-to-o-n/work/phase-diagram/flux.md#二顶部凸性与下界)，
$$
             E_m\le c_0/(2L),\qquad
             E_{m+s}\ge E_m+c_1(m+1)s/B\qquad(s\ge1).
$$
后式用 $E_{m+1}-E_m\ge E_{m+1}/(m+1)$。下文所需的尾界为
$$
 \begin{aligned}
    e^{lE_m}T_m &=1+O(e^{-c u(m+1)}),\\
    e^{lE_m}\sum_{s\ge1}D_s M_{m+s}
          &\le C e^{-c u(m+1)},\\
    D_s&=
       \begin{cases}
         [2N(m+s+1)]^{s+2N},&s\le m,\\
         (m+s+1)^{2N}N^{m+s},&s>m .
       \end{cases}
 \end{aligned}                                                       \tag{7}
$$
确实 $\log D_s\le C_N s\log(m+2)$，代 $M_j\le T_j$ 后用 (6) 逐项作几何和，(1) 中的 $C$ 取充分大。对补空间项，$e^{lE_m/2}$ 的损失由 $e^{-c_0 l/L}$ 支付，余下的同一几何界可用一半速率。$l/L=uL$ 在 (1) 下至少是正倍根号宽度，故亦支付全部宽度的固定多项式。

若 $A=m+s$ 而 $Q=m$，相对全部为正的标签，至多有 $s$ 个绕圈改变标签。给定分拆后相对权至多是 $(1+N(m+s))^s$ 与 $N^{m+s}$ 中的较小者。由 (7)，即使再乘 (2) 中至多 $(m+s)^{N-2}$ 的阶乘读数，其在 $s>0$ 的相对质量仍为 $O(e^{-c u(m+1)})$。这给 (2) 首行和
$$
                         e^{lE_m}M_m=1+O(e^{-c u(m+1)}).
$$

## 由内部类型读取置换特征标

给定杨图 $\alpha\vdash m$，前两列高度之和不超过 $N$。记 $W_\alpha$ 为其置换群不可约表示，特征标为 $\chi_\alpha$，$R_\alpha$ 为在 $m$ 阶无迹张量中与它相配的 $O(N)$ 类型。由[每一个类型的次数](degree.md#每一个类型都能读满其次数)，它一定存在且首次出现次数为 $m$，无迹张量中的对应部分正是 $W_\alpha\otimes R_\alpha$。全张量中该部分的重数不增加，因为无迹空间的正交补由含一个收缩配对的低阶张量生成。

对 (5) 以 Haar 概率取 $R_\alpha$ 的特征标系数。左边为该类型的重数空间上的转移迹，等于
$$
        \mathbf1_{\alpha=(m)} e^{-lE_m}
                         +O(L^{(N-1)/2}e^{-c_0 l/L}).
$$
所有首副本之外用统一隙。右边 $|\nu|<m$ 时为零，$|\nu|=m$ 时为 $a_\nu\chi_\alpha(\sigma_\nu)$。$|\nu|=m+s$ 时的系数除去 $a_\nu$ 后绝对值不超过 $R_\alpha$ 在此张量幂中的重数。总可用 $N^{m+s}$，还可用
$$
                \binom{m+s}s(s-1)!!\,\dim W_\alpha
                  \le (m+s)^s\dim W_\alpha
                      \qquad(s\ \text{为正偶数}).
$$
奇差的重数为零。为见偶差的界，把任一 $R_\alpha\to V^{\otimes(m+s)}$ 的等变映射先延拓成从 $V^{\otimes m}$ 出发的等变映射，$V=\mathbb C^N$，输入端取一份指定的 $R_\alpha$。用同一 Haar 配对论证，输入各槽不能互配，留出 $s$ 个输出槽互配，其余只作置换。对固定留槽和配对，限制到该副本的置换映射所张空间维数至多为 $\dim W_\alpha$。

若 $\alpha$ 的首行长度至少 $m-t$，$t\le N$，则 $\dim W_\alpha\le m^t$，因为有首行子群的不变向量，可由至多 $m^t$ 个陪集生成。因此由 (7)，
$$
 \boxed{\quad
        e^{lE_m}\sum_{\nu\vdash m}a_\nu\chi_\alpha(\sigma_\nu)
               =\mathbf1_{\alpha=(m)}+O(e^{-c u(m+1)}).
       \quad}                                                       \tag{8}
$$
当 $m\le N$，所有杨图都允许。由有限群特征标正交性反演，得到
$$
              e^{lE_m}a_\nu=z_\nu^{-1}+O(e^{-c u(m+1)}).
$$
$A=Q=m$ 时恰用 $a_\nu$，(7) 归一后得到 (3)。

## 短循环

取 $t=\sum j b_j\le\min(m,N-2)$。令 $\tau$ 是 $t$ 个标号上的置换，有 $b_j$ 个 $j$ 循环。在从 $t$ 个标号到 $m$ 个标号的所有单射上，左边作用 $\sigma$，右边作用 $\tau^{-1}$。所得置换矩阵之迹为
$$
                \prod_j j^{b_j}(K_j(\sigma))_{\underline{b_j}},
$$
因为固定的单射逐个循环选像并选起点。左边出现的所有 $S_m$ 类型均有首行长至少 $m-t$。确实若第一行更短，每个单射的 $m-t$ 个未用标号中必有两个在同一列，列反对称化消去这份单射，故该型的杨投影为零。前两列高度之和因此至多 $2+t\le N$。在上述迹的特征标展开中，系数为右作用在各重数空间上的迹，绝对值之和至多 $m^t$，平凡型的系数为一。应用 (8)，在 (1) 中增大 $C$ 以支付这个多项式，用 (7) 处理 $A>m$ 即得 (2) 次行。

## 对真实参数求导

上述每个被选配分都满足
$$
         R(\beta)=Z_{\rm sel}/(\lambda e^{-E_m})^l
                        = c_{\rm sel}+O(e^{-c u(m+1)}),
$$
其中常数在单独的无色分拆时为 $N^{k(\nu)}/z_\nu$，同时指定荷时改为 $1/z_\nu$，阶乘读数时为 $\prod j^{-b_j}$。这些常数一致有正下界。取稍大有序紧区间。$Z_{\rm sel}$ 关于 $\beta$ 的幂级数系数非负，故对任意固定 $r$，
$$
        0\le \partial_\beta^r Z_{\rm sel}(\beta)
              \le r!(lB)^r Z_{\rm sel}(\beta+1/(lB)).
$$
上移后的首值幂与原值之比有界，因为 $\lambda e^{-E_m}$ 在所给范围与 $\lambda$ 一致可比，而原转移导数的范数至多 $3B\lambda$。分母的各阶对数导数有 $(lB)$ 的多项式粗界。具体地，真空部分用[真空压强 (5)](window.md#由幂次长宽比先确定真空导数)，荷的部分用[首能量 (2)](window.md#结论)。因此 $R$ 的各固定阶导数都有 $(lB)$ 的多项式粗界。$u(m+1)/\log L\to\infty$ 时，零阶误差小于 $(lB)$ 的任意固定负幂。一维实插值后，$\log R$ 的各固定正阶导数仍小于任意固定负幂。再用同一首能量估计即得 (4)。
