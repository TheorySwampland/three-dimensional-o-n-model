# 二荷盒和只有对数大小时的磁化率限制

研究推导，待复核。取三维最近邻零场铁磁 XY 自由态，固定 $\beta_\chi\le\beta\le\beta_c$。$G,K$ 是一荷、二荷点积，$X_R,Y_R$ 为二者在 $Q_R$ 中的和，$A$ 为普通单臂一访，$g,k$ 表示相应轴向值。$|\cdot|$ 取最大范数。

## 结论

对任意半径子列，
$$
       \boxed{\qquad
             Y_R=O(\log R)\quad\Longrightarrow\quad
                             X_R=R^{3/2+o(1)} .
       \qquad}                                                       \tag{1}
$$
假设和结论都只在所取子列上，未对其后的二荷增长另作假设。特别地，
$$
        \liminf_R\log_R X_R>3/2
               \quad\Longrightarrow\quad
                 Y_R/\log R\longrightarrow\infty .
$$
这是[大荷二信号的尺度密度](../../../ising-to-o-n/work/embedding/association/peak.md#结论)的一种无 Wick 假设的推论。所用的新输入是[两个交点附近的双臂耗尽](encounter.md#结论)，它使某些尺度上两条独立普通桥很少相交。证明也给出这些尺度上的分离四点满足 Wick 分解。不把临界非高斯性当成输入，尚未排除 $X_R=R^{3/2+o(1)}$ 的情形。

## 记号与可用比较

令 $r_j=2^j$，取固定 $0<\lambda<1/2$，记
$$
 \begin{aligned}
    D_j&=r_j^{-3/2} X_{r_j},& w_j&=r_j^3 k(r_j),&
           M_j&=\max_{i\le j}2^{-\lambda(j-i)}\sqrt{w_i},\\
    \alpha_j&=r_j^{3/2}A(r_j e_1),&
       t_j&=A(r_j e_1)/g(r_j),&
       \tau_j&=\alpha_j/D_j.
 \end{aligned}
$$
$X_{r_j}/r_j$ 从头创历史纪录的指标称为磁纪录，允许平手。将[磁纪录比较 (4)、(5)](../../../ising-to-o-n/work/embedding/association/peak.md#两个磁化率纪录之间)写为
$$
 \begin{aligned}
   G(x)&\asymp g(r_j)\asymp X_{r_j}/r_j^3
              &&(c r_j\le|x|\le C r_j,\ j\text{ 为磁纪录}),\\
   t_j&\asymp\tau_j,qquad t_j\ge c_0 2^{i-j}t_i
              &&(i<j\text{ 均为磁纪录}).
 \end{aligned}                                                       \tag{2}
$$
在第二行仅需充分大的磁纪录。又有
$$
              \alpha_j\lesssim M_j,\qquad
             \sum_{j=0}^n M_j^2\lesssim Y_{r_n} .                    \tag{3}
$$
前者由[近腿界](../../../ising-to-o-n/work/embedding/association/residence-power.md#结论)，后者将最大值放成几何和再换序。特别是若 $Y_{r_n}=O(n)$，则 (3) 也给 $\sum_{j\le n+c}M_j^2=O_c(n)$，因为 $k$ 不增。

## 分离的两条普通链

沿任一趋于无穷的磁纪录 $n$ 且 $M_n$ 有界，置 $R=r_n$。取两根独立的普通桥，或一根普通桥和一条普通单臂，所有有限端点在 $Q_{C R}$ 内且互距至少 $cR$，$0<c<C$ 固定。则
$$
                \Pr\{\text{两条链有共同点}\}\longrightarrow0 .        \tag{4}
$$
先用[普通桥触面界 (1)](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#混合界)，桥跑到 $Q_{L R}$ 外的概率至多为 $C_c/L$，其中 $L>4C+4$。确实每面用镜像两点除以原点积，再用[轴向尺度下降](../../../ising-to-o-n/work/continuity/prediction.md#结论)及 (2)。取其中一根有限桥即可把共同点限在 $Q_{L R}$ 中，最后令 $L\to\infty$。

固定 $L$，先算该盒中 $\sum_v\mathbb ET_v\,\mathbb E T'_v$ 的上界。若 $v$ 到本链最近有限端的距离 $d$ 在 $[2^j,2^{j+1})$，$0\le j\le n$，则
$$
                        \mathbb E T_v\le C_{c,L}2^{-3j/2} M_j.
$$
单臂用 $\mathbb E T_v=A(v-a)/2$。桥用 $H_{ab}(v)/(2G(a-b))$，在[近腿估计 (1)](../../../ising-to-o-n/work/embedding/association/residence-power.md#结论)中远腿距 $v$ 为固定倍 $R$，可由 (2) 约去相应的 $X_R/R^3$。当 $d$ 为任意固定倍 $R$ 时同一上界可直接取 $j=n$，用 $M_{n+k}\le C_k M_n$。$d=0$ 则用一。由于至少一条链的所有有限端离 $v$ 不小于 $cR/2$，总和至多
$$
 C_{c,L} R^{-3/2}M_n\left(1+\sum_{j\le n}2^{3j/2} M_j\right)
                       \le C'_{c,L}(1+M_n^2)
$$
由 $M_j\le2^{\lambda(n-j)}M_n$。若只计离任一端距离小于 $\delta R$ 的点，$0<\delta<c/4$，同样的计算给出 $O_{c,L}(\delta^{3/2-\lambda})+o(1)$，这里用 $M_n$ 有界。共同点事件的概率至多为相应总时间乘积和期望的固定倍数，由两条步列给定后的单点时间下界。其余点应用[交点聚集 (2)](encounter.md#结论)，扩大后的盒和仍有界且离外端最小距离趋于无穷（扩大前使用此距离），所以交点概率趋零。先送 $n$ 再送 $\delta\downarrow0,L\uparrow\infty$，得 (4)。

任取四个这样的分离端点，(4) 还给
$$
  c(a+b-x-y)=\big(1+o(1)\big)
          \big[G(a-x)G(b-y)+G(a-y)G(b-x)\big].                     \tag{5}
$$
上界用普通配对。下界在两种端点指派下各自先取独立桥，保留完全无共同点的部分。按[两条开迹和真空比](../../../ising-to-o-n/work/large-charge/twotrail.md#真空比的乘性下界)，两根支撑不交时没有单点阶乘损失，合并后的权至少为两条独立链的积。按指派相加即可。所有有限端的无相交比较可先在有限盒做，再由固定端链的完成性送自由极限。

## 固定长度的磁纪录间隙

对任意固定 $m,B_0<\infty$，有一个**不依赖于这两参数**的 $c_1>0$，使
$$
          t_n\ge c_1 t_i\quad
   (i<n\text{ 为磁纪录},\ n-i\le m,\ M_n\le B_0,\ i\ge i_0(m,B_0)).
                                                                      \tag{6}
$$
取 $R=r_n$，$L=r_i$，$x=R e_1$，$L/8\le |j|\le L/4$。在 $o\to x$ 及 $j\to\infty$ 的两条普通链上使用 (4)。如 (5) 只保留这一个端点指派，给
$$
                         a_{o+j-x}\ge (1-o(1))G(x).
$$
确实可先用 $j\to b$ 的有限桥，把是否相交限在一大固定窗口，再令 $b\to\infty$。有限的 $o\to x$ 桥跑出窗口的概率可任意小，另一份在固定窗有普通臂的极限，且 $G(j-b)/G(b)\to1$。这些操作在送 $R$ 以前完成。另一方面，对这样的 $j$ 均匀平均，[带背景开迹的平均 (4)](../../../ising-to-o-n/work/embedding/association/finite-loss.md#平均窗口)给出
$$
                 \operatorname{Avg}_j a_{o+j-x}
                           \le C A(x)/\tau_i .
$$
最后用 (2) 即得 (6)。这里 $m,B_0$ 只影响互不相交概率何时达到 $1/2$。

## 长间隙只计到外半径的常数倍

对两个相邻的充分大磁纪录 $s<t$，令 $d=t-s$，取固定充分大的整数 $c_2$，记
$$
             B_{s,t}=1+\max_{s-6\le j\le t+c_2} M_j .
$$
则
$$
              \left(\log\frac{t_s}{t_t}\right)_+
                \le C\big[1+\log(1+d)+\log B_{s,t}\big] .           \tag{7}
$$
这是[任意长平台比较](../../../ising-to-o-n/work/embedding/association/transit.md)去掉远尾的版本。给出所需修改及推导。$d<8$ 已由 (2) 成立。对 $d\ge8$，$s\le l\le t-3$，有
$$
  1\le C\left[
         \frac{t_t}{\tau_l}
           +\alpha_{l-4}\sum_{j=0}^{l+2}2^{-3(l-j)/2}\alpha_j
           +\sum_{j=l}^{t+c_2}\alpha_j^2\right].                    \tag{8}
$$
确实，[有限普通桥的损失 (1)、(3)](../../../ising-to-o-n/work/embedding/association/finite-loss.md#平均窗口)用 $L=r_l,R=r_t$，在 $o\to x$ 的桥上，$R\le|x|\le2R$，沿时间读另一根远腿的非负损失，单份总损失不超过一。凡超出 $Q_{2^{c_2-3}R}$ 的部分可直接由桥出盒概率控制。与 (4) 开头相同，此概率至多 $C 2^{-c_2}$，可在平均后直接吸收到左边。在保留的区域用该文近项和较粗的尾项，具体地，近项 $A_{\lfloor L/16\rfloor}\sum_{Q_{4L}} A$ 给 (8) 中间项。远项用 $a_{3w-o-j}\le2A(w)A(w-j)$ 和两平方平均，只需把半径放至多两倍，得到 (8) 最后一项。这一步保证不要求 $t+c_2$ 以后有任何增长界。

令 $B=B_{s,t}$，$N=1+d$。在 $l\ge s$ 时 (8) 近项中的几何和至多为 $CB$，因为 $j<s$ 时 $\alpha_j\le C 2^{\lambda(s-j)}M_s$。取小常数 $\epsilon>0$，在 $[s-4,t+c_2]$ 中找最大的 $k$ 使 $\alpha_k\ge \epsilon/(N B)$。若不存在，在 (8) 用 $l=s$，两项可吸收，给 $t_t\ge c\tau_s$。若 $k\ge t-7$，则 $\alpha_t\ge c(N B)^{-C}$。其中 $k\ge t$ 用 $A$ 轴向不增，$t-7\le k<t$ 用[一访局部下界 (1)](../../../ising-to-o-n/work/embedding/association/dwell-ratio.md#结论)，只移动至多七个指标且 $M_k\le B$。其余情形取 $l=k+5$，则 $\alpha_{l-4}<\epsilon/(N B)$，尾项也小，可得 $t_t\ge c\tau_l$，而同一局部下界给 $\alpha_l\ge c(NB)^{-C}$。因为在相邻磁纪录之间 $D_j\le C D_s$，含 $j=t$ 时用固定倍数的盒和上界，且 $\alpha_s\le C B$，三种情形都给 (7)。

## 总下降量

现在仅设沿一列 $n\to\infty$ 有 $Y_{r_n}\le C_* n$。取 $m\ge8$ 固定。把直到 $n$ 的相邻磁纪录间隙分为长度大于 $m$ 和其余两部分。长间隙共有 $k\le n/m$ 个。由 (3) 及区间延长常数以后仍有有界重叠，
$$
           \sum_{\rm 长} B_{s,t}^2\le C_{*}' n .
$$
所以由 (7)、对数凹性和 $\sum_{\rm 长}d\le n$，总正损失至多 $C_{*}''(n/m)\log(2m)$，$k=0$ 时计为零。具体是用 $C k\log(2+C_{*}'n/k)$，它随 $k$ 增加。

在每串连续短间隙中，按顺序尽量合并使每块总长度不超过 $m$。相邻两块的合长大于 $m$，故共 $O(1+n/m)$ 块，包括长间隙所造成的断点。固定 $B_0$ 后，除去固定开头，有 $M_t\le B_0$ 的各块可用 (6)，此时每块只付一次固定正损失。其余块的右端点互异，由 (3) 知至多 $C_{*}'n/B_0^2$ 个，每块由 (2) 付 $O(m)$。把开头的固定代价并入后，若 $b$ 是不超过 $n$ 的最后一个磁纪录，就有
$$
     \limsup_n \frac{\log(1/t_b)}n
              \le C_{*}''\left[\frac{\log(2m)}m+\frac{m}{B_0^2}\right].
$$
先送 $B_0$ 再送 $m$ 到无穷，故 $t_b\ge e^{-o(n)}$。由 (2)、(3)，$D_n\le D_b\le C\sqrt n\, e^{o(n)}$。这里磁纪录无穷多可由[镜面下界](../../../ising-to-o-n/work/xy-threshold/mirror.md#直接推论)保证。

对下界，也需要控制内尺度。上面的总正损失估计同样适用于任何 $n'\le n$ 的最后磁纪录，代价仍至多全段正损失，若 $n'$ 切断一块短间隙，用 (2) 另付 $O(m)$。于是
$$
 \max_{j\le n} D_j\le e^{o(n)},\qquad
 \sum_{l\le r_n}l g(l)\le C \sum_{j\le n}2^{j/2}D_j
                                  \le 2^{n/2} e^{o(n)} .
$$
后一式可直接用 $g(2^j)\le C X_{2^j}/2^{3j}$。代入[镜面下界 (1)](../../../ising-to-o-n/work/xy-threshold/mirror.md#定理) $r_n g(r_n)\sum_{l\le r_n}l g(l)\to\infty$ 得 $X_{r_n}\ge 2^{3n/2}e^{-o(n)}$。最后向下取最近二进半径并用固定倍率盒和比较，证明 (1)。
