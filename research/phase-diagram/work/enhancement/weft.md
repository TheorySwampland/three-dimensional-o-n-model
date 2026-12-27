# 原表普通桥避开独立抽取的真角盒

研究推导，待复核。取[原表角图](shoal.md)及[空间平均的两张辅助报告](spray.md#相隔两端的辅助报告可以贴住真角)。本页用 $R$ 作外部大长度，$N=R/r$ 充分大，$r$ 二进且 $r\ge R^{1/2}$。设 $D$ 为内外半径在 $[R,4R]$、厚度至少 $RN^{-\beta}$ 的最大范数壳。图在壳内完整，外部可从原表删弱。取 $x,y\in Q_{C R}$ 在壳的两侧。$J$ 是已读真角区域，允许为空，要求在壳内离 $J$ 至多 $Cw$ 且不在 $J$ 的点，在半径 $t\ge w$ 的任一盒内至多用 $C'(t/w)^2$ 座半径 $w$ 的盒覆盖。这里 $w=\lceil RN^{-3\beta}\rceil$；固定多片有界 Lipschitz 图张成的边界即满足要求。

## 计划及结论

取确定的 $d$，满足
$$
            \log_N(b_r/b_R)+\varepsilon \le d<3/2 ,
$$
$\varepsilon>0$ 固定。设 $0=x_0<x_1<\cdots <x_f<1$ 是固定有限档位，$x_f$ 指最后一档的值。用步长 $r$ 的立方格网，各正档网格边长 $s_j=r\,2^{\lfloor x_j\log_2N\rfloor}$，彼此嵌套，首档小格边长 $r$。取 $0<\sigma<x_1/4$。在直径 $O(R)$、含 $D$ 的确定大盒中取完整顶档格盒，按其所含全部首档格数均匀抽取一小格。大盒可先外扩至顶档网格，首档格数 $\asymp N^3$。独立重复 $\lceil N^d\rceil$ 次。每个槽按以下规则预筛选。

* 顶档盒与 $D^c\cup J$ 保持至少 $3w$ 距离。
* 对每个 $j\ge1$，所选的第 $j-1$ 档子格的中心距第 $j$ 档母盒壁至少 $2s_j N^{-\sigma}$。下文取 $\sigma$ 小于全部档差的四分之一。

通过者给出以首档格心为中心、半径 $r$ 的全部真角。以 $A$ 表这些真盒的并。格心可取相邻的一个格点。所有可能中心处半径 $10rN^{x_f}$ 的盒在
$$
       U=\{i\in D:\operatorname{dist}(i,D^c\cup J)>w\}.
$$
若 $\beta$ 足够小，对任意固定 $K>0$，
$$
       \boxed{\qquad
        \frac{1}{R^6g_R}\sum_{x,y}E_{\rm 计划}
                      \mu_{xy}^a\{\gamma\cap(A\cup J)=\varnothing\}
                       \le C_K N^{-K}.
              \qquad}                                               \tag{1}
$$
$\mu_{xy}^a$ 是本图的带半径普通桥。这里不需要逐端相对本图二点的上界。稀释时可另将位置冲突的**整份计划**按概率收费，在 (1) 本身不删去这些计划。

## 两端放在同一体积平均里

写
$$
        \mathcal M=(R^6 g_R)^{-1}\sum_{x,y}\mu_{xy}^a,\qquad
                           M_t=t^3 b_t .
$$
$\mathcal M(1)\lesssim1$，用[磁窗 (4)](spray.md#一个根的换根归纳)在全图上估计。令 $D'$ 是 $D$ 的中间一半。$E$ 为 $D'$ 内距任一正档网格壁不超过 $4s_j N^{-\sigma}$ 的集合，则 $|E|\lesssim R^3N^{-\sigma}$。有小固定 $\eta>0$，先按 $\sigma,\varepsilon$ 选取，再取 $\beta$ 充分小，使除去 $\mathcal M$ 质量 $O_K(N^{-K})$，
$$
       \boxed{\quad
            T_E\le N^{-2\eta}M_R,\qquad
            \max_C T_C\le N^\eta M_r .
               \quad}                                              \tag{2}
$$
$C$ 遍历碰到 $D'$ 的首档小格。下述估计可将 $D'$ 扩至原壳中间三分之二。

取 $m$ 充分大的固定奇数。对距两端群至少 $a$、边长 $a$ 的盒 $B$，$R^{1/2}\le a\le R/2$，有
$$
       \int T_B^m\,d\mathcal M
           \lesssim_m (R/a)^2 M_a^m .                              \tag{3}
$$
距离可以是小固定倍，只须相应地把下文初层的分离距离取小。先取二进 $a$，其它情形用固定多盒覆盖。盒各轴等分 $L$ 份，$L$ 为待定大二次幂。以子盒边长 $l=t/L$ 为本步分离下限，当前盒长 $t$。在 $m$ 次时间里，若标记两两分离至少 $l$ 的总质量不足一半，则对某一子盒其时间至少是当前盒的 $c_m$ 倍。确实独立按时间抽两点，距离小于 $l$ 的概率至多是最大子盒比例的 $27$ 倍，再取并。故
$$
     \int T_{B_t}^m\,d\mathcal M
       \le C_m\sum_{B_l\subset B_t}\int T_{B_l}^m\,d\mathcal M
            +C_{m,L}(R/t)^2 M_t^m
                        \qquad(l\ge R^{1/8}).                       \tag{4}
$$


末项按[交替切口](../../../ising-to-o-n/work/non-gaussianity/branch/cumulant.md#带符号的格点恒等式)把每枚分离标记化为二荷，两端各为一枚普通荷，按顺序求和，补满到整张角图。于本页所有应用，两个端群也互距至少 $a$。先把 $B_t$ 中每枚标记、每枚端点按边长 $c l$ 的小格放大求和区域，$c$ 固定充分小，仍留分离下限 $l/2$。与[二次时间上盖](reef.md#二次时间只需两处二荷)相同，[多份磁词 (4)](shale.md)放在极小场 $h=R^{-B_0}$，再用[真实分离 (2)](spar.md)、低表单调及角 Ginibre，给每个小格积 $C_m b_l^m g_l$ 的平均上盖。求和并除以 $R^6g_R$ 至多 $C_{m,L}(R/t)^2M_t^m$。这里不须先控制任意两枚弱端的相对高阶矩。

用 $(R/t)^2M_t^m$ 为单位，相邻两层的首项系数至多
$$
                   C_m L^{5-(3/2+\delta)m}.
$$
$m$ 充分大，再取 $L$ 充分大使其至多 $L^{-m}$。底层 $t\asymp_L R^{1/8}$ 直接用 $T_{B_t}\le C t^3$，该层归一化上界至多 $C_{m,L} R^{3m/16}$，而传回 $a$ 要乘 $O_{m,L}((R^{1/8}/a)^m)$。因此得到 (3)。于固定倍放大盒仍成立。按 $O(N^3)$ 个首档格和 (3) 直接有 (2) 的第二式。

为处理禁区，取 $0<\lambda_0<\sigma/4$，$l\asymp R N^{-\lambda_0}$。按分离与否作同一划分，近项用覆盖 $E$ 的 $O((R/l)^3)$ 座 $l$ 盒及 (3)。远项先把 $E$ 放大到各点所在的半径 $R^{1/8}$ 的小格。各档禁区的厚度远大于此长度，因 $r\ge R^{1/2}$、$x_1>\sigma$，故体积上盖仍成立。于是
$$
    \int T_E^m\,d\mathcal M
       \lesssim_m (R/l)^5 M_l^m
                       +(R/l)^2(R^3N^{-\sigma} b_l)^m .
$$
取 $0<\eta<\min(\lambda_0/4,\varepsilon/4)$。两项经 Markov 并增大 $m$，即得 (2)。这里和下面 $\beta$ 都可预先取到远小于 $\eta$。

## 穿过中带的时间下盖

令 $V=\{i\in D':\operatorname{dist}(i,J)>8w\}$。则
$$
      \mathcal M\{\gamma\cap J=\varnothing,\
                        T_V\le N^{-\eta}M_R\}\lesssim_K N^{-K}.       \tag{5}
$$
先看在 $D'$ 中间三分之一的全部访问点离 $J$ 至多 $12w$ 的路。若又避开 $J$，则在此中段限制为厚 $O(w)$ 的薄层。直接删掉此段其余点作上盖。按[局部覆盖的漏斗 (8)](../../../ising-to-o-n/work/xy-cft/separated/plate.md#一段漏斗)，在本张表上有上盖
$$
         C(R/w)^3 m_{1,w}^x(x)\,m_{1,w}^y(y)\,
                                      \exp(-cN^{2\beta})
$$
于每对端点，$m^x$ 指中心为 $x$ 的完整原表硬壁磁化。确实两次用到的小接线在宽度 $w$ 的固定倍率，按[定表接线](shoal.md)给幂 $\gamma>1/2$。该证明的中心壳用 $O((R/w)^3)$ 片，总计数的两端只在首末各用一次全正磁化，改为带实际半径的均值即可。对两端分开求和，改用边长 $w/8$ 的格胞及共同近壳，按[硬端格胞 (3)](shoal.md)给 $C R^6g_w$，其中 $g_w/g_R$ 为 $N$ 的固定幂。故该项可略。

其余避开 $J$ 的路在该中段有一点离 $J$ 超过 $12w$。取 $\lambda=\eta/4$，$3\beta<\lambda/4$，再要求 $3\beta<1-x_f$。由该点走到距离 $w$ 外，至少命中 $c w/s$ 座网格盒 $B$，$s\asymp RN^{-\lambda}$ 二进，其较大固定倍 $B^*$ 都包含在 $V$ 内。只取满足完整距离的这些盒。令
$$
    F(t)=\int\mathbf1_{\{\gamma\cap J=\varnothing\}}e^{-tT_V}
                               \,d\mathcal M,\qquad
               t_*=N^{-\lambda/2}/M_s .
$$
依[保留局部完整的删圈 (3)](../../../ising-to-o-n/work/xy-cft/fractal/protect.md#先读一条普通桥)，在 $V\setminus B^*$ 上用时间势 $t$，在 $J$ 上取趋于无穷的时间势。在各份未改动 $B$ 所需完整区的余图用[两弱端命中 (1)](harbor.md)的第二项，故
$$
       \int_{\mathcal P(B)}e^{-tT_V}\,d\mathcal M_J
          \lesssim M_s^{-1}\int T_{10 B}e^{-t T_{V\setminus B^*}}\,
                                                       d\mathcal M_J .
$$
$\mathcal M_J$ 指只保留避开 $J$ 的部分。删圈的保护只用[两色多簇](../../../ising-to-o-n/work/xy-cft/risk/jointarms.md#两端隔开时)单根及固定比例小接线，适用性同[截断穿越](wharf.md#不用格距一的环)。


恢复指数时在 $tT_{B^*}\le1$ 部分至多付 $e$，其余由 (3) 支付 $C_m(R/s)^2(t M_s)^{m-1}$。对所有 $O(N^{3\lambda})$ 个盒求和，除以最少命中数，按有界重叠及 $z e^{-z}\le C e^{-z/2}$ 得
$$
    F(t)\le C\frac{N^{-\lambda+3\beta}}{tM_s}F(t/2)
                                      +C_H N^{-H}
                     \qquad(0<t\le t_*)
$$
于任意预先固定的 $H$，只须 $m$ 足够大。已经支付的薄层部分可同时纳入最后一项。自 $t_*$ 起作固定次对半，前面系数至多 $N^{-\lambda/8}$ 于 $N$ 充分大。$F(0)$ 有界，次数可依所需 $K$ 取大。因 $M_R/M_s\lesssim N^{3\lambda}$，有 $t_* M_R\lesssim N^\eta$。这就证得 (5)。

## 按命中格计数

由 (2)、(5)，除去至多 $O_K(N^{-K})$ 的质量，每条避开 $J$ 的路有至少
$$
         c N^{-2\eta} M_R/M_r
              = c N^{3-\log_N(b_r/b_R)-2\eta}
$$
座相异首档小格在 $V\setminus E$ 被访问。访点距两端带沿、$J$ 都足够远，且曾避开四倍格壁禁区，因此每一座的中心都通过预筛选。任一槽选中这些中心的概率至少为所计个数除以 $C N^3$。所选半径 $r$ 的真盒包含相应访点。槽彼此独立，所以被全部漏掉的概率至多 $\exp(-c N^{\varepsilon-2\eta})$。对 $\mathcal M$ 积分得到 (1)。此计划可在每个槽中先给定通过与否和当前母格位置，仍保留在合格子格中均匀选择的自由度。
