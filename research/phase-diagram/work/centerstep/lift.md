# 单点强度固定的近对角标记

**研究推导，待复核。** 沿用[弱标记表](thin.md)的图、$H^0,H^S,S,q_i,u$。以下独立地从 $S$ 再抽一份子集。每个点至多留一枚，可以改成共同强度的普通指数场。关键是先在抽样中把仿射系数作可预测的微调，使所有自旋读数同时成为鞅。非对角项需把本点贡献先扣掉再取高矩。

## 结论

在[弱标记表 (1)–(2)](thin.md#结论)取
$$
       s=L^{-a},\qquad 0<a<\xi<c<\epsilon-a .
$$
固定 $b_0=1/4$。按独立概率 $1-\exp(-q_i/b_0)$ 选入 $i\in S$，所得表为 $R$。记
$$
       b=u b_0,\qquad 0\le u\le1.
$$
以 $f(H)$ 表示单个单位球面上在场 $HY$ 下的磁化，取唯一的 $H=H(b)\ge0$ 满足 $N f(H)=b$。在原图上分别使用下列权并归一，
$$
      W_1=\prod_{j\in R}(1+bY_j),\qquad
      W_2=\exp\left(H(b)\sum_{j\in R}Y_j\right).
$$
用 $m_x^k(u),T_{ij}^k(u)$ 表示相应的磁化、横向核，$k=1,2$。弱指数场表的磁化记为 $m_x^S(u)$。

以趋于一的概率有 $|R|\asymp L^3 h_0$，且对**同一张表**同时有
$$
 \boxed{\quad
     \sup_{0<u\le1}\max_{i\in S}\,
          u\sum_{j\in R\setminus\{i\}}T_{ij}^k(u)\le L^{-\xi},
        \qquad k=1,2 .
            \quad}                                                  \tag{1}
$$
对所有 $x\in Q_L$ 及所有满足 $m_x^S(u)\ge s^{1/4}$ 的 $u$，
$$
       \boxed{\qquad |m_x^k(u)-m_x^S(u)|\le C s ,
                         \qquad k=1,2 .\qquad}                     \tag{2}
$$
为避免在强标记自身读出一阶跳跃，(2) 对原磁化作了下限。下文在反向场段说明这一限制的用法。(1) 的非对角和包括尚在候选表内但最后没有标记的接收点。

## 在首次到达时冻结

先固定 $u>0$。写 $v_i=u q_i$，在 $S$ 上放独立的指数时钟 $\tau_i$，速率 $\lambda_i=q_i/b_0$。按时间 $0\le t\le1$，令 $A_t=\{i:\tau_i\le t\}$，故 $R=A_1$。给原图施加
$$
       \exp\!\left(\sum_{i\in S} v_i[1-(t\wedge\tau_i)]Y_i\right)
          \prod_{j\in A_t}(1+b_jY_j).
$$
相对于当前的归一化自旋律记 $m_i=\langle Y_i\rangle$，$T_{ij}=\langle X_i X_j\rangle$。在 $j$ 到达时，按跳前的 $m_j$ 决定此后一直使用的系数
$$
                  b_j=\frac{b}{1-b m_j}\in[b,1/3].
$$
非负性由给定绝对值后的符号展开。任何固定有界读数 $F$ 在到达时有跳量
$$
       \Delta_j\langle F\rangle=
             \frac{b_j}{1+b_jm_j}\operatorname{Cov}(F,Y_j)
                       = b\operatorname{Cov}(F,Y_j).
$$
而在相邻两次到达之间，连贯变化的导数为
$-\sum_{j\notin A_t}v_j\operatorname{Cov}(F,Y_j)$，这里和下文时钟求和均限 $S$。因 $\lambda_j b=v_j$，这些平均在时钟滤过下都是鞅。每份 $u$ 可有不同的 $b_j$，时钟本身始终相同。

将用如下三个已知估计，均允许指数场和仿射标记并存。由[带标记的平方根比较](../oneaxis/sample.md#供给区的横向响应)、
[仿射权接合 (2)](../oneaxis/knob.md#接合)和[最后一轴比较](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)，
$$
 \begin{gathered}
    |\Delta_k T_{ij}|\le2 b\sqrt{T_{ij}T_{ik}T_{jk}},\qquad
    |\Delta_k m_x|\le b T_{xk},\qquad
    T_{ij}\ge c_1 T_{ix}T_{xj}.
 \end{gathered}                                                     \tag{3}
$$
任何非负和的 $T$ 在一次到达时至多改变固定倍数，因为条件于 $X$ 正交补后的符号二点非负，乘入的单点因子在 $[2/3,4/3]$ 内。另由[旋转恒等式](../oneaxis/marks.md#固定标记时的微分)，若一处有非负指数场 $a_i$ 及仿射系数 $d_i\in[0,1/2]$，则
$$
   m_x=\sum_i a_i T_{xi}+\sum_i d_i
          \left\langle\frac{X_xX_i}{1+d_i Y_i}\right\rangle
           \asymp\sum_i(a_i+d_i)T_{xi}.
                                                                    \tag{4}
$$
最后一步同样用符号二点非负。

## 保住初始的行和

对 $x\in Q_L$、$i\in S$，记
$$
             G_x=\sum_{j\in S} v_j T_{xj},\qquad
        U_i=\sum_{j\in S\setminus\{i\}}v_j T_{ij}.
$$
两者都是非负鞅。起初 $G_x=m_x^S(u)$，$U_i\le s L^{-c}$。取
$$
                 \xi<d'<d<c,\qquad M=s L^{-d},
$$
到有 $U_i\ge M$ 时停下。在停前 $G_i\le2s$。由 (3) 和 Cauchy，
$$
       |\Delta_k U_i|^2\le4 b^2 U_i T_{ik}
                       \sum_{j\ne i}v_j T_{jk}.
$$
当 $k=i$ 时末因子就是 $U_i$，其它情形至多 $2s$。故在停前
$$
          \sum_{k\notin A_t}\lambda_k |\Delta_k U_i|^2
                     \le C s U_i^2 .                               \tag{5}
$$
取固定 $p\ge2$。对 $U_i^p$ 写出跳跃的 Taylor 余项，一次项按鞅性消掉。因每一跳至多改变固定倍数，余项速率至多 $C_p s U_i^p$。积分及 Gronwall 给停后过程每一时刻的 $p$ 次矩至多 $C_p(s L^{-c})^p$。于是停止概率至多 $C_p |S| L^{-p(c-d)}$。这里和后面的 $p$ 都可以取得足够大，使失败概率小于任意预定的多项式负幂。各步也可先在严格小于越界时间的区间写补偿积分，最后加入越界的一跳。

## 已用标记的行和

还需在停前处理
$$
           V_i=\sum_{j\in A_t\setminus\{i\}} b T_{ij}.
$$
(4) 给 $V_i\le C$。在 $k$ 到达时，把跳量拆成旧和的变化 $D_k$ 以及新增的 $B_k=\mathbf1_{k\ne i} b T_{ik}(t)$，后者取跳后值。旧和的连续变动和跳跃仍抵消，$V_i$ 的漂移速率恰是 $\sum\lambda_k B_k$。由 $v_k\ge u s/4$ 及 (3)，
$$
 \begin{aligned}
    &0\le B_k\le C L^{-d},\qquad
           \sum_{k\notin A_t}\lambda_k B_k\le C U_i\le C M,\\
    &|D_k|^2\le4b^2 V_i T_{ik}
                  \sum_{j\in A_t\setminus\{i\}}b T_{jk}.
 \end{aligned}
$$
当 $k=i$ 时末因子是 $V_i$，否则按 (4) 至多 $C$。设 $Z_i=V_i+L^{-d}$，则
$$
       \sum_{k\notin A_t}\lambda_k |\Delta_k Z_i|^2
           \le C (s V_i^2+M V_i+M L^{-d})\le C s Z_i^2.
$$
这一回 $Z_i$ 的漂移至多 $C M\le C s Z_i$，单跳改变仍是固定倍以内。与 (5) 相同的 $p$ 次矩估计给出
$$
          \max_{i\in S}V_i(1)\le L^{-d'}                           \tag{6}
$$
的失败概率至多为上面的停止概率加 $C_p |S|L^{-p(d-d')}$。

## 根磁化的误差

固定 $x$ 使 $G_x(0)\ge s^{1/4}/2$。除上面的停止条件外，在 $|G_x-G_x(0)|\ge s^{1/4}/4$ 时停止。在此之前 $s^{1/4}/4\le G_x\le2$。由 (3)，
$$
     U_k\ge c_1 T_{xk}(G_x-v_kT_{xk}),\qquad
                    T_{xk}\le C M/G_x .
$$
由 Cauchy，$|\Delta_k G_x|^2\le4 b^2 G_x T_{xk}G_k$，故跳幅至多 $C s$，平方补偿速率至多 $C s G_x^2\le C s$。对 $m_x$，由 (3) 跳幅至多 $C M/s^{1/4}$，平方补偿速率至多
$$
            \sum_{k\notin A_t}\lambda_k b^2 T_{xk}^2
                       \le C M .
$$
用有界跳幅的指数鞅界，除前面的停止概率外，$G_x$ 新增越界概率至多 $2\exp(-c_2 s^{-1/2})$，而 $|m_x(1)-m_x(0)|>s$ 的概率再加至多 $2\exp(-c_2 s^2/M)$。确实若跳幅界为 $J$，平方补偿积分界为 $V$，则鞅变化量绝对值超过 $r$ 的概率至多 $2\exp(-c_2r^2/(V+rJ))$。与[离散情形](cell.md#随机次序)一样，对 $\pm\lambda$、$0\le\lambda J\le1$ 用 $e^z-1-z\le C z^2$ 补偿跳跃，扣去 $C\lambda^2$ 倍的平方补偿积分后取指数即得上鞅。这里 $s^2/M=L^{d-a}$，故可以对全盒取并界。

## 去掉自适应修正

在上述成功事件中，任一 $j$ 到达前，还没有自身的标记。用 (4) 及 (6) 的停后高矩界，得其跳前 $m_j\le C(s+L^{-d'})\le C s$。这里可对 $V_j$ 的首次越界也停止，同样的 $p$ 次矩证明把 (6) 换成全时间上确界。因此 $|b_j-b|\le C s b$。终点每个已用点的残余指数场也至多 $u s\le4 b s$，未用点无场。

沿直线去掉这些残余并把所有系数调至 $b$。对接收点 $x$，变化率绝对值至多
$$
                       C s b\sum_{j\in R}T_{xj}\le C s m_x,
$$
由 (4)、实场协方差支配及[仿射权的微分式](../oneaxis/marks.md#固定标记时的微分)。因而对 (2) 只多付 $C s$。对每个 $i\in S$，在这条直线上另看撤去 $i$ 本身所有权后的磁化 $r_i$。它也满足同一相对变化率界，并且沿途有
$$
                r_i\asymp b\sum_{j\in R\setminus\{i\}}T_{ij}.
                                                                    \tag{7}
$$
这是对撤权图用 (4)，再以固定倍把核换回原图。在起点 $r_i\le C L^{-d'}$，故在终点也有同样的界，得到 $W_1$ 的 (1)。

先把以上证明用于 $[0,1]$ 上间距不超过 $L^{-10}$ 的网，失败概率的幂选得充分大。网间只需对 $W_1$ 和原弱指数场作估计，磁化、横核对 $u$ 的导数均至多 $C L^3$，包括 $u=0$，(1) 左边的各行导数至多 $C L^6$。于是 (1) 保留 $O(L^{-d'})$，(2) 在所列门槛上成立。时钟的选中数按独立 Bernoulli 和的期望及方差得 $|R|\asymp L^3h_0$，因 $L^3h_0\ge L^{2a}$。

## 一起改成真实场

在所有 $j\in R$ 同时沿[保持首阶球谐的单点路径 (4)](../oneaxis/match.md#从仿射标记到指数场)从 $W_1$ 走到 $W_2$，记公参数为 $w\in[0,1]$。每点的权正比于 $e^{w H(b)Y}(1+\alpha(w)Y)$，其中 $0\le\alpha\le b$ 且 $wH(b)+\alpha(w)\asymp b$，因而 (7) 一直成立。令 $J=\max_{i\in S} r_i$。只改 $j$ 时，上引 (4) 给磁化变化率至多 $C b^2 r_j T_{xj}$。这里已用固定倍比较换回未撤权的核。总和后有
$$
                   |\partial_w m_x|\le C b J m_x .
$$
在已撤去位置 $i$ 的图上再用一次。撤去 $j$ 后的 $j$ 点磁化至多 $C r_j$，因为再撤去 $i$ 处的非负指数场和仿射因子只会减少未归一磁化分子，分母只付固定倍。分子的不减性来自展开后各坐标的偶次矩非负，奇次项逐点为零。因而
$$
              |\partial_w r_i|\le C b J r_i,
                  \qquad |\partial_w J|\le C b J^2
                        \quad\text{几乎处处}.
$$
起点 $J\le C L^{-d'}$，故全程都是这个量级。对磁化总共再付 $O(L^{-d'})=o(s)$。由 (7) 即得 $W_2$ 的 (1)–(2)。事实上上面所有步骤也允许把 $b_0$ 预先换成任意更小的固定正数，常数相应变化。

## 固定强度处的反向斜率

在[弱标记表末段](thin.md#对反向场段的用法)的异常假设下，存在 $d_0>0$、$\delta>0$ 及 $h_0$，使 (1) 成立时还可同时有
$$
       m_x^k(1)\ge L^{-d_0},\qquad
        \left.u\partial_u m_x^k(u)\right|_{u=1}
                     \le-\delta m_x^k(1),\qquad k=1,2 .
                                                                    \tag{8}
$$
这里 $d_0$ 可任意预先指定得足够小，$\delta$ 允许依赖它。确实沿该文的截断论证选 $h_0$，使弱表在 $u=1$ 的磁化至少为 $2L^{-d_0}$ 并有固定比例的负对数导数，取 $d_0<a/4$。因 $|u\partial_u m_x^S|\le m_x^S$，在 $[1/2,1]$ 上 (2) 全部适用。弱指数场和仿射权的磁化关于 $\log u$ 的二阶导数有常数界，见[射线解析估计](../oneaxis/sample.md#由格点压强得到全段误差)。$W_2$ 先以 $H$ 为变量使用同一估计，再用 $H(b)$ 在此段的光滑性。用步长 $\sqrt s$ 的左差分得一阶导数误差 $O(\sqrt s)$，即得 (8)。

特别在 **$H=H(b_0)$ 为固定常数** 的普通场图上，$H\sum_{j\in R}P_{xj}$ 也至多是 $-c_3 m_x$，因 $H/(b_0 H'(b_0))$ 是固定正常数。这里 $x$ 不在 $R$，因为弱表中所有候选点的起始磁化至多 $2s$。这将反向场条件移至每点同一固定强度、其余供给点的横向核行和趋零的一张真场表。尚不能由行和上界逐项推出根响应非负。
