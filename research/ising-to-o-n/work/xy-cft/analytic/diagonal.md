# 平移后一起预测的真壁算子在任意固定矩只剩一阶费用

**研究推导，待复核。** 三维自由临界 XY，取[实际参照](mobile.md)的 $q$ 侧及全格真律 $\mu$。设 $Q$ 无非磁三次正底。各处真壁半径取 $u_j=\epsilon S_j$，$\epsilon>0$ 固定，记
$$
           m_{j,p}(X)=\|X\|_{L^p({\rm free}(Q_{4u_j}))}
$$
用于 $u_j$ 壁的读数。下文内外盒均按中心取整。取足够大的固定奇数 $M$，使 $1/M<\epsilon/16$，并假定段内 $M\mid S_j$。可以取 $M=b$，段首向内一档。写 $s_j=S_j/M$。给定 $k\ge1,\ B=b^k$，置
$$
       \mathcal T_{j+k:j} X=
            E_\mu\left[\sum_{e\in J_B}\vartheta_{s_j e} X
                                     \ \middle|\ \partial Q_{u_{j+k}}\right].
$$
各子壁严格在父壁内，故右端为逐步相同操作的合成，包含不同位置的平移。这里每个位置用同一份 $X$。

## 高矩估计

对任意 $1<p<\infty$，有固定 $k=k(p)$，使对所有满足[有限群对称](mobile.md#场模板及移动投影)的有界真壁读数 $X$，
$$
 \boxed{\quad
       m_{j+k,p}(\mathcal T_{j+k:j}X)
             \le \tfrac12 m_{j,p}(X)
                    +C_{p,k} m_{j,1}(X)
                    +C_{p,k}e^{-c_p H}\|X\|_\infty .
       \quad}                                                      \tag{1}
$$
$H$ 为所用真壁到访问右端的最短深度。常数不依赖时刻及读数。也可将二分之一换成预定正数后选 $k$。由此可在已选定报告通道和倍率 $b$ 后提高 $p$。不要求 $X$ 已中心化。

先给两端矩的估计。取 $3<\alpha<\alpha'<D(Q)$，符号见[带高度的投影 (3)](../trial/rate.md#带高度误差的投影)。$k$ 充分大时，可对 $u_j$ 壁另取真投影 $P$，含真空，满足
$$
 \begin{aligned}
     \|P X\|_\infty&\le C_B m_{j,1}(X),\\
      m_{j+k,1}\big(\mathcal T_{j+k:j}(1-P)X\big)
            &\le B^{3-\alpha}m_{j,1}(X)+C_B e^{-c H}\|X\|_\infty .
 \end{aligned}                                                       \tag{2}
$$
确实对每个位置先用该投影在本中心传至约 $B u_j/16$ 的壁。其四倍盒留在父壁内，随后用条件 Jensen 及[固定比例切口](../stress/volume.md#一张切口的代价)转到父壁，只付与 $B$ 无关的常数。首段以 $\alpha'$ 为幂，吸收取整和固定倍费用。所引证明允许预取充分大的整倍率再定模板精度，$P$ 不必等于[低层递推](signal.md)中的 $P_j$。各处的平移量小于父壁半径的 $1/32$，故常数一致。$X$ 有界的高度余项在 (2) 内合计一次。$P$ 的内制备若在壁内，按给定该壁的预测代替，在两式中均有效。

写 $T=\mathcal T_{j+k:j}(1-P)$。对整数 $w\ge2$，
$$
        m_{j+k,w}(T X)^w
                 \le C_w B^3 m_{j,w}(X)^w
                             +C_{w,B}m_{j,1}(X)^w .                \tag{3}
$$
这里第一项的常数与 $k$ 无关，可以依赖 $b,M,\epsilon$。投影项按 (2) 首行列入末项。其余项用父自由律下的条件 Jensen，因给出父壁后内核相同。按固定数目的颜色划分 $e$，同色四倍子盒两两不交，颜色数只依赖 $\epsilon,M$。对每种颜色分别展开
$$
            E_{{\rm free}(Q_{4u_{j+k}})}
                            \left(\sum_e|\vartheta_{s_j e}X|\right)^w .
$$
只有一个位置的项至多 $C B^3 m_{j,w}(X)^w$。涉及 $t\ge2$ 个不同位置且重数为 $l_1,\ldots,l_t$ 的项，按[同时删边](../transmission/finite.md#一份真场上的多盒)至多
$$
       C^t \prod_{a=1}^t m_{j,l_a}(X)^{l_a}
             \le C^t m_{j,w}(X)^{w(w-t)/(w-1)}
                            m_{j,1}(X)^{w(t-1)/(w-1)} .
$$
每项最高矩次数严格小于 $w$。选依赖 $B,w$ 的小参数用 Young，使这部分的最高矩总费用不超过 $m_{j,w}(X)^w$，其余付给末项，合并颜色得 (3)。

## 分幅

设 $a=m_{j,1}(X)>0$，$w>p$。对每个 $v\ge a$，取
$$
       X_>=X\mathbf1_{\{|X|>\delta v\}},\qquad X_\le=X-X_>,
                           \qquad \delta=B^{-\alpha/(w-1)} .
$$
分幅后仍有原对称。对 $T X_>$ 用一阶 Markov 及 (2)，对 $T X_\le$ 用 $w$ 阶及 (3)，各以 $v/2$ 为门槛。尾积分 $p\int v^{p-1}\Pr(|TX|>v)\,dv$ 只需到 $C_B\|X\|_\infty$，$v<a$ 的费用不超过 $a^p$。于是
$$
 \begin{aligned}
   m_{j+k,p}(T X)^p
    &\le C_{p,w}
        (B^{3-\alpha}\delta^{1-p}+B^3\delta^{w-p})\,m_{j,p}(X)^p\\
    &\quad+C_{B,p,w}a^p+C_{B,p,w} e^{-c H}\|X\|_\infty^p .
 \end{aligned}                                                       \tag{4}
$$
这里对一阶项积分 $\int_a^{|X|/\delta}v^{p-2}|X|\,dv$，对高阶项积分 $\int_{\max(a,|X|/\delta)}^\infty v^{p-1-w}|X|^w\,dv$。在 (3) 的末项仍保留 $a$ 作上盖，故其积分有限。一阶高度误差在有限上端截止。若 $a=0$，直接由正向切口得结论。

两项共同的 $B$ 幂为
$$
                    3-\alpha\frac{w-p}{w-1}.
$$
对任意固定 $p$，先取 $w$ 充分大使它严格负，再取 $k$ 大。把 $\mathcal T_{j+k:j}P X$ 按 (2) 首行补回，即得 (1)。这里需要有高于三的幂，若只给任意三以下的幂，上式在 $w\to\infty$ 时仍不够。

## 私人项

取[私人递推](carrier.md#两种位移集合)中的 $B_j=\mathfrak Q_{j+1}G_j$ 和自由范数 $\|V\|_{j,p}$，后一记号指 $\sum_c|V_c|$ 在 $Q_{r_2 S_j}$ 自由律下的 $p$ 阶。对任一整数 $p\ge2$，同样有某个固定 $k$ 使
$$
                 \|B_{j+k:j}V\|_{j+k,p}
                      \le\tfrac12\|V\|_{j,p}+ C_{k,p}\|V\|_{j,1}.
                                                                    \tag{5}
$$
实际选通道时取 $b$ 足够大，使 $\kappa=C_F b^{h-3}$ 有 $b^3\kappa^2<1$，可行因为 $h<3/2$。由[逐位替换的上盖](gain.md#略高的固定矩)，逐处用零和得
$$
        \sum_c |(B_j V)_c|
                     \le \kappa\,\mathfrak Q_{j+1}
                                  \sum_{e\ {\rm used}}\sum_c|\vartheta_{S_j e}V_c| .
$$
所用子位均严格在父盒信号内。逐步取上盖后，包含关系使各次壁预测按塔式合并。因而 $k$ 步的上界是一次终端壁预测乘 $\kappa^k$，被预测的是至多 $b^{3k}$ 个不同位置的原始绝对和，每个位置只计一次。用 (3) 的同一矩展开，子盒改为 $Q_{r_2 S_j}$，只读 $Q_{r_1 S_j}$，同时切口仍有余量。故最高矩的系数至多 $C_p (b^3\kappa^p)^k$，其余项付给一阶。取 $k$ 大即得 (5)。
