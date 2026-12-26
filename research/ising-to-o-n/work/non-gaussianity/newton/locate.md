# 只读真起点和一块振幅来定位一访切口

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取周期热力学极限。本页不要求 W。若[两尺度二荷](cross.md)的指数二比较在更宽的纪录失败，则读到外臂所在块的一张平方半径表和**真起点**，足以把内盒切口定位到任意小的相对距离。反之，给该起点和两段共同涂在一块的表，定位成功率有趋零的上界。

## 两种资料

用[内外窗](defect.md#结论)的位置和单位，允许
$$
        2\le \rho<3,\qquad
        b_h\le C_0 (r/h)^\rho b_r\quad(1\le h\le r),\qquad
        X_s\le C_1 s^3 g_s,\qquad s\ge C_2r .
$$
这里 $z=s^1+\mathrm i s^2$，$G(i,j)=\langle z_i\bar z_j\rangle$，
$g_h=G(0,he_1)$，$X_h=\sum_{Q_h}G(0,i)$，
$b_h^2=\langle z_0^2\bar z_{he_1}^2\rangle$。半径 $r,s$ 为大二进数，$C_2$ 充分大。以 $\lambda$ 为 $D=Q_r$ 上的均匀概率，$F$ 为 $D'=Q_{Cr}$ 的均匀概率除以 $\sqrt{g_r}$，$W$ 为 $3s e_1+Q_{s/100}$ 上的均匀概率除以 $\sqrt{g_s}$，$C$ 固定充分大。写
$$
          u=g_s/g_r,\quad v=b_s/b_r,\quad A_0=b_r\sqrt u.
$$

在大偶周期图按未归一测度 $T(\lambda)\,d\mu_{FW}$ 抽[普通桥](../traceaxis/active.md#普通链的绝对时间)，在加权时间中选一枚切口。真起点为 $a$，切口位置为 $I$，从 $a$ 到切口、从切口到终点的两段实际时间表为 $S,T$。总质量由[弱端时间 (4)、(5)](../twoplane/weak.md#第二端放到固定倍数的大胞)可比于 $A_0$，下文用归一概率。给定整条桥，在余图 $\mathbf1-S-T$ 抽取一个 $d$ 维块的实际平方半径 $b_0$，其中
$$
                         2\le d\le \min(4,N-1).
$$
比较 $b=b_0+T$ 和 $\tilde b=b_0+S+T$。取充分大的固定奇数 $k$，写
$$
    \theta=\frac{k-2}{k-1},\qquad
    e=\frac{v^{\theta/4}}{\sqrt u},\quad
    \gamma=\frac{3\rho/2-3+3/(2k)}2,\qquad
    \sigma=3-\rho-3/k>0.
$$
对 $1/r\le t\le1$，有只读 $(a,b)$ 及独立随机数的 $\widehat I$ 使
$$
  \boxed{\begin{aligned}
    \limsup_{\rm vol}\Pr\{|\widehat I-I|_\infty>tr\}
                            &\lesssim_k e\, t^{-\gamma},\\
    \limsup_{\rm vol}\sup_{J=J(a,\tilde b)}
           \Pr\{|J-I|_\infty\le tr\}
                            &\lesssim_k t^\sigma .
  \end{aligned}}                                                    \tag{1}
$$

第二行同样允许独立随机数，甚至允许给出尚未标记的整条真桥。因此若 $v=o(u^{2+\eta})$，$\eta>0$，取 $k$ 充分大，则 $e\to0$。两种联合资料 $(a,I,b)$ 与 $(a,I,\tilde b)$ 的总变差距离在先取热力学下极限后趋于一。此处 $I$ 还可以先只读到固定精度。即任给 $\delta>0$，可先取有限格胞分区，只保留 $I$ 的格胞编号，使上述距离的下极限至少为 $1-\delta$。取格胞直径至多 $tr$，用 $\widehat I$ 到该胞的距离是否超过 $tr$ 作检验，第二行把 $t$ 换成 $2t$ 即得。

## 一个有限图的重叠估计

对任意确定半径、零场、铁磁的球面图，分量数至少一，写 $K$ 为一根实轴的二点，磁读数均乘 $\sqrt2$。给定非负窗 $p,q,F$，有
$$
       \left(\sum_a F_a \min\{K(a,p),K(a,q)\}\right)^2
                        \lesssim K(F,F) K(p,q).                    \tag{2}
$$
事实上，在[逐点停报 (1)](../onset/clock.md#逐点停报给出无平方和代价的反平均值界)第二个不等式中，取
$d_a=F_a/(K(a,p)+K(a,q))$，零除取零。分子开根后至少是本式左侧开根后的一半，分母至多 $K(F,F)$。只剩符号时用[一维补块](../onset/clock.md#一维补块)即可。

## 保留两组分离切口

在初始球面图中给定 $d$ 维块的平方振幅 $b$，用 $\mathbb E$ 表此表在初图的原律平均。两块条件独立，在本块、补块的球面图上分别记 $G_b,K$ 为上节规范的二点。写
$$
       P_i=\lambda_i G_b(i,W),\qquad P_E=P\,\mathbf1_E .
$$
按[两条不同色的桥](../traceaxis/color.md#一份公共的底层测度)读切口两侧，第一段给补块，第二段给本块，则 $(a,i,b)$ 的未归一律正是
$$
                      F_a K(a,i)P_i\,d\mathbb P(b) ,               \tag{3}
$$
其中 $\mathbb P$ 为初图的振幅律。含真点重合的情形也按实际时间切口读取。令 $E,J\subset D$ 为距离至少 $tr$ 的两组位置。下面证明
$$
       \limsup_{\rm vol}\mathbb E K(P_E,P_J)
                          \lesssim_k b_r^2 v^{\theta/2}t^{-2\gamma}.
                                                                     \tag{4}
$$

在本块中另给定一个二维平面的实际平方半径 $b'$。若 $d=2$，便取 $b'=b$。否则这个平面的条件圆周核 $G_{b'}(i,W)$ 随 $b'$ 逐项不减，由 Ginibre 和显式腿长可知。而给定 $b$ 后的 $b'$ 律有[格条件](../../continuity/permanent.md#对较高维度的推论)，因为余下仅一维或二维，零半径点可去掉。因此
$$
     G_b(i,W)G_b(j,W)\le
       \mathbb E[G_{b'}(i,W)G_{b'}(j,W)\mid b].
$$
$K$ 保持原补块不动。给 $G_{b'}(i,W)G_{b'}(j,W)$ 用[逐对双角比较 (4)](cross.md#两份平方)。对 $h\le |i-j|_\infty<2h$ 按 $\lambda_i\lambda_j$ 求和，在热力学上极限中，两个因子分别至多
$$
       C_k b_r^2 v^\theta (h/r)^{3-\rho-3/k},\qquad
       C b_r^2(h/r)^{3-2\rho}.
$$
确实 $K$ 对应另一根实轴，恢复物理矩时仍与平面正交，故该文 (5)、(7) 直接适用。$W$ 换到稍远位置并除以 $\sqrt{g_s}$ 只把两个界中的 $g_s$ 消去。两式的逐档推导只要求 $\rho<3$，这里将几何平均限在 $tr/2\le h\le 2r$ 的二进档合计，因 $\gamma>0$ 得 (4)。

在已知 $a,b$ 后取另一份独立的后验切口作 $\widehat I$。由 (3)，两份分别落在 $E,J$ 的未归一质量为
$$
      \mathbb E\sum_a F_a\frac{K(a,P_E)K(a,P_J)}{K(a,P)} .
$$
分式至多是两分子因子的较小者。按 (2)、(4) 及 $\mathbb E K(F,F)\lesssim 1$，由 Cauchy 及归一化得该概率的热力学上极限至多 $C_k e t^{-\gamma}$。所用磁窗界由[宽纪录的普通增长](../twoplane/regular.md#结论)给出。

在实空间用边长 $tr/2$ 的随机平移格网，取每胞中心边长为原边长 $9/10$ 的小盒，独立等概率染成两色，分别归入 $E,J$ 并限于 $D$。两组相距至少 $tr/20$。任意相距大于 $tr$ 的两点，以固定正概率依序落入两组。确实单点落在小盒的概率为 $(9/10)^3>1/2$，两点用并集界，若都入选则属于不同胞。对网格和着色取平均即得 (1) 首行。若 $tr/20<1$，互异点的距离下界仍可用一。

## 共同涂色

给出整条真桥和余图表后，$\tilde b$ 已经确定，切口在 $D$ 内按时间抽样。预测在 $tr$ 以内的未归一质量因此至多
$$
     |D|^{-1}\int \max_x T_{D\cap(x+Q_{\lceil tr\rceil})}
                                         \, d\mu_{FW}.
$$
按[弱腿分格](../twoplane/weak.md#分格自洽)保留第 $j$ 层的和。设 $L$ 为该文固定充分大的分格比，$h\asymp r/L^j\ge 1$，$D$ 分成边长可比于 $h$ 的子胞 $E$。则
$$
      \limsup_{\rm vol}\sum_E\int T_E^k\,d\mu_{FW}
                  \lesssim_k\sqrt u\,(r/h)^3
                              \big[h^3 b_r(r/h)^\rho\big]^k .
$$
确实使用[近端允许在放大盒内的版本](../twoplane/weak.md#第二端放到固定倍数的大胞)，以 $W$ 为弱端，$F$ 计入近端求和。该文递推的非齐次项除以 $|D'|\sqrt{g_r}$ 后至多为
$C_{k,L} \sqrt u\, r^3 h^{3(k-1)} [b_r(r/h)^\rho]^k$，底层的 $O_{k,L}(\sqrt u\,r^3)$ 也由此支付，因为 $r^\rho b_r\gtrsim1$。从底层反推到所需层即可，几何收敛条件仍是 $L^{k(3-\rho)-3}>C_k$。

选 $h$ 可比于 $tr$，每个所测小盒只遇有界个子胞，故最大值的 $k$ 次矩被这一层的和乘常数控制。零次质量至多 $C\sqrt u$，由 Hölder 后除以 $|D|$ 及 $A_0$ 即得 (1) 第二行。

[内臂的振幅比较](reveal.md#真实臂的两种读法)允许只保留有限分区的起点。这里给预测器的却是整枚真起点。要用 (1) 排除这类跨距，还须给出在保留这枚资料时两种振幅读数的重叠，或另证起点可以先作有限分区。
