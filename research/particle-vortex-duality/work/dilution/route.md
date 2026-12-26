# 正平台上的单点运输和闭路阈值

**研究推导，待复核。** 用[第二重放大](window.md#实际单点的第二重缩放)的原 GG 费用，$t$ 固定。记
$$
      h=h_*(t)=\lim_{b\to\infty}m_b/b,\qquad
      m=\tfrac12\sum_i|b_i|,\qquad
      D=\min_\pi\sum_{i,j}\pi_{ij}|x_i-x_j|.
$$
$h$ 是[连续大荷的单位质量](../current/width.md#结论)，也是物理恒磁源零区的半径。$i$ 取正荷，$j$ 取负荷，$\pi\ge0$ 的行和为 $b_i$、列和为 $-b_j$。$D$ 即总质量 $m$ 的两份原子测度之间的 $W_1$，不再除以 $m$。置
$$
              I_T(v)=\mathcal I_{\rho_T}(V),\qquad v(x)=T^2V(Tx).
$$

## 结论

有
$$
                    \frac{\min I_T}{T}\longrightarrow hD .         \tag{1}
$$
特别在 [GG 单点实验](window.md#测度的读法)的固定 $T$ 输入下，$- \log\Xi[1]$ 除以 $T L^3$，先作内层取限再送 $T\to\infty$，得到 $h(D-m)$。这个减项来自同模反号、距离 $TL$ 的单位对。

若 $h>0$，同次序下的未归一测度 $\Xi$ 和归一配分下的 $Y$ 在强缓增分布上有速度 $T L^3$ 的好大偏差，费用分别为
$$
             h\big(\|v\|_{\rm TV}-m\big),\qquad
             h\big(\|v\|_{\rm TV}-D\big).                            \tag{2}
$$
定义域为 $\operatorname{div}v=\rho$ 的有限向量测度，其余为无穷。对两枚荷 $b,-b$，归一后指数集中到从正端直向负端、强度 $|b|$ 的线段流。

对实 Schwartz 窗 $F$，取[闭路读数 (5)](window.md#实窗半径的闭路读法)的 $r(F)$ 及有向路径费用 $D_{h,F}$。在 $r(F)\le h$ 时记
$$
           D_F=\min_\pi\sum_{i,j}\pi_{ij}D_{h,F}(x_i,x_j).
$$
则
$$
      \boxed{\quad
        \lim_{T\to\infty}\lim_{\rm in}\frac1{T L^3}
                     \log\Xi[e^{T L^3Y(F)}]
        =
         \begin{cases}
             hm-D_F,&r(F)\le h,\\
             +\infty,&r(F)>h .
         \end{cases}
         \quad}                                                     \tag{3}
$$
$r(F)<h$ 时，按此窗改权再概率归一，好率为 $h\|v\|_{\rm TV}-v(F)-D_F$。边界处只给对数矩。式 (1)、(3) 也适用于 $h=0$，此时 (3) 的有限情形只剩闭路积分全为零的窗。

## 运输和定标

由[平台为闭球](../current/large.md#结论)及凸共轭，
$$
        A(z)\ge h|z|,\qquad
                    \lim_{s\downarrow0}A(su)/s=h|u|.
$$
故 $d_T/T\to h$，$h>0$ 时 $B_T(u)\to |u|$。由[有限部分](spine.md#允许测度集中)，$E_{|\cdot|}(v)=\|v\|_{\rm TV}-2m$，而 $H_T/T\to 2mh$。后者直接对各端积分用 Cesàro。于是 $I_T/T$ 等紧 $\Gamma$ 收敛到 $h\|v\|_{\rm TV}$。

对 $r(F)\le h$，有
$$
    \inf_{\operatorname{div}v=\rho}
          \{h\|v\|_{\rm TV}-v(F)\}=D_F,                             \tag{4}
$$
左侧只取有限向量测度。上界取任意最优计划，对每条边取费用逼近下确界的有限长曲线，再按计划权重相加有向线元。反向在有限线性规划取对偶向量 $\lambda_i,\nu_j$，满足 $\lambda_i+\nu_j\le D_{h,F}(x_i,x_j)$。令
$$
              \psi(x)=\min_j(D_{h,F}(x,x_j)-\nu_j).
$$
有 $\psi(x_i)\ge\lambda_i$ 对正荷成立，$\psi(x_j)\le-\nu_j$ 对负荷成立。如[闭路判别](window.md#实窗半径的闭路读法)，$\psi$ 全局 Lipschitz，且 $|F-d\psi|\le h$ 几乎处处。卷积加对数截断使之成为光滑紧支势，约束右边加 $o(1)$，点上值允许共减常数。因此 $h\|v\|_{\rm TV}-v(F)\ge\sum b_i\psi(x_i)$，不小于该对偶值。即得 (4)。

取零窗给最小变差 $D$，故 $h>0$ 时有 (1) 和 (2)，其中参考表的 $D$ 恰为 $|b_i|$。对一对反荷，取由正端指向负端的单位向量 $n$。以线性函数 $n\cdot x$ 乘半径 $R$ 的截断后送 $R\to\infty$，得
$$
                  \int n\cdot dv=|b|\,|x_+-x_-|.
$$
最优场因此必须沿 $n$ 且不反向。两份这样的解之差是沿 $n$ 导数为零的有限标量测度乘 $n$，只能为零。概率归一后用好大偏差即得所称指数集中。

## 取等时需要内球的一致界

对于 $T$ 充分大，第一重坐标中的单位球两两互离。若 $I_T(v)<\infty$，令 $\Delta_i$ 为每个单位球内扣除同心径向费用的极限。由[非负球壳增量及 (4)](../match/part.md#非负的球壳增量)，
$$
    \Delta_i\ge0,\qquad
    \int_{|y-Tx_i|<1}|V|\,dy\le C_i(1+\sqrt{\Delta_i}).
$$
该估计在单位球可直接用[点核扰动 (3)](../localcost/growth.md#点核内的扰动)。外部用 $A(V)\ge h|V|$。若 $h>0$，得
$$
          I_T(v)\ \ge\ h T\|v\|_{\rm TV}
                              +\tfrac12\sum_i\Delta_i-C .           \tag{5}
$$
此处 $C$ 与 $T$ 和场无关。代入 (4) 得 $r(F)\le h$ 时
$$
       \inf_v\{I_T(v)/T-v(F)\}\ge D_F-C/T.
$$
反向取 (4) 的任意有限费用试场，用未倾斜的 $\Gamma$ 上逼近，窗读数连续。故包括 $r(F)=h$ 在内都有收敛。若 $r(F)>h$，任意倍数的超额闭路使同一上逼近给出下确界趋于负无穷。固定 $T$ 的对数矩输入即给 (3)，严格内区的概率率由[共同紧性](window.md#测度的读法)。

最后若 $h=0$，$I_T(v)\ge0$ 对充分大 $T$ 成立，且 $H_T=o(T)$、$d_T=o(T)$。对任意固定紧支、点外光滑、端部纯径向场，$E_{B_T}$ 一致有界，由[精确分解 (1)](window.md#实际单点的第二重缩放)得 $I_T(v)=o(T)$。故 (1) 成立。若 $r(F)>0$，可在试场上加一份远离诸端点的光滑无散紧支场使 $v(F)$ 任意大。确实取正积分闭路，略移动后卷积其有向线元即可。若 $r(F)=0$，$F=d\phi$，光滑势可减去无穷远共同常数后取 Schwartz。沿各射线积分得到快降，半径 $R$ 球上振荡至多 $\pi R\sup_{|x|=R}|F(x)|$ 使常数一致。于是每个场均有 $v(F)=-\rho(\phi)$，而 $D_F=\rho(\phi)$，式 (3) 也成立。
