# 真三荷的三枚磁腿在绝大多数共同纪录上同形

**研究推导，待复核。** 在三维最近邻零场单位球面、固定有限整数 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)取原温度周期热力学极限 $\pi$，假定磁四点 Wick 反设 W。沿用[近远桥](../rise/transit.md#结论)的 $G(x,y)=\pi[z_x\bar z_y]$、$g_r,b_r,k_r,d_r$。以下用真实三荷二点 $k_r$，不假设 $k_r g_r/b_r^4$ 或 $d_r$ 有正底。

## 结论

取 $r_j=L^j$，$L$ 为固定二次幂。取一列下标 $\mathcal J$，例如[同时刷新](../rise/transit.md#把二荷比也计入纪录)的下标。对 $R=r_j$ 及固定充分大的 $C$，记
$$
 \begin{aligned}
    \mathcal H_{R,C}&=\{h\ge0:\ \operatorname{supp}h\subset
       \{R/C\le |i|_\infty\le CR\},\
          h_i\le C/(R^3 g_R),\ G(0,h)=1\},\\
    M(h)&=\pi[z_0^3\bar z_h^3]/6,\qquad
    B_R=\sqrt{k_R}/g_R^{3/2}.
 \end{aligned}
$$
假设所选尺度有以下三个性质。

* 有共同的 $3/2<\rho<2,\ 0<\sigma<6$ 使 $b_t\lesssim (R/t)^\rho b_R,\ k_t\lesssim(R/t)^\sigma k_R$ 对 $1\le t\le R$ 成立。
* 对每个固定 $C$ 有 $M(h)\asymp_C B_R$，$h\in\mathcal H_{R,C}$。
* 对每个 $\epsilon>0$ 和所选的 $r\le R$ 有 $B_R/B_r\lesssim_\epsilon(R/r)^\epsilon$。

在上述同时刷新处，前两项见[真实投影 (1)](../rise/transit.md#结论)，末项由[共用内档表 (1)](../rise/range.md#任意固定阶数共用一张表)及[二荷比的单向比较](../twoplane/regular.md#结论)。第二项与概率窗版本等价，因[普通核比较](../onset/pin.md#结论)给 $G(0,i)\asymp_C g_R$。可固定 $C_0$ 使小轴盒均匀窗归一后属于 $\mathcal H_{R,C_0}$。

对任意固定 $C\ge C_0,\ \eta>0$，写 $m_j^+,m_j^-$ 为 $\mathcal H_{r_j,C}$ 上 $M$ 的最大最小值，则
$$
 \boxed{\quad
   \lim_{H\to\infty}\sup_{a\ge0}\frac1H
     \#\{j\in\mathcal J\cap(a,a+H]:m_j^+>(1+\eta)m_j^-\}=0 .
 \quad}                                                           \tag{1}
$$
因此从 $\mathcal J$ 中去掉一份上自然密度零的集合后，对每个固定 $C$ 及任意 $h_i\in\mathcal H_{R,C}$ 一致有
$$
 \boxed{\qquad
      \frac{\pi[z_0^3\bar z_{h_1}\bar z_{h_2}\bar z_{h_3}]}
           {6M(h_R^*)}\longrightarrow1 ,
             \qquad h_R^*\in\mathcal H_{R,C_0}.
 \qquad}                                                          \tag{2}
$$
这将[只余一条可变磁腿](../blocktilt/native.md#结论)的最后一条也定为 $G$，代价是删去例外下标。若原列有正对数上密度或下密度，相应性质保留。

## 允许内层的窗完全指定

给定大整数 $m$，可取 $K_m$ 使下式成立。取 $\mathcal J$ 中
$$
        j_1<\cdots<j_m<j,\qquad
        j-j_1\le H ,
$$
前后相邻差均至少 $K_m$，包括末段。$H$ 可在选完 $m,K_m$ 后任意固定。取 $R=r_j,\ s_l=r_{j_l}$ 和任意 $h\in\mathcal H_{R,C},\ h_l\in\mathcal H_{s_l,C}$。则沿任意这样的列，
$$
      \limsup_{j\to\infty}
         \frac1m\sum_{l=1}^m\left(\frac{M(h_l)}{M(h)}\right)^{1/3}
                  \le 1+o_m(1).                                  \tag{3}
$$
右边误差不依赖 $H$。这里先在有限跨度内送格距，使各层的测试与报告能直接取成指定权。

用共同的外层单位
$$
    n=R^3,\quad S=z/\sqrt{g_R},\quad K=G/g_R,\quad e_i=K(0,i),
       \quad f=g_R h,\quad f_l=g_R h_l,\quad
    A(v)=\pi[S_0^3\bar S(v)^3]/6 .
$$
于是 $e(f)=e(f_l)=1$ 且 **$A(f)=M(h),\ A(f_l)=M(h_l)$**，因两组三次的 $g_R^{-3/2}$ 恰与窗中 $g_R^3$ 相消。令 $F=f+\sum_l f_l$。对支撑并集内任意三点 $u,v,w$ 有
$$
            0\le \pi[z_0^3\bar z_u\bar z_v\bar z_w]
                 \lesssim_{C,H}\sqrt{k_R}\,g_R^{3/2}.
$$
见[单三荷转向](../blocktilt/interiorpower.md#指定的局部表)开头的两次交换。这里允许 $u,v,w$ 彼此任意接近乃至重合。确实交换中删去一枚后的二荷表只用[两团上界](../onset/pin.md#结论)，保留的两枚负腿仅需离原点有间隙。转到同侧后，负腿的反射平方中配对均跨面。三荷反射距离是固定正比 $R$，用 $k$ 的纪录。因 $\|F\|_1\lesssim_{C,H,m}1$，$A(F)\ge A(f)\gtrsim_C B_R$，有
$$
       A(F)\lesssim_{C,H,m} A(f),\qquad
       A(\delta_i,F,F)/A(F)\lesssim_{C,H,m}1
                       \quad(i\in\operatorname{supp}F).
$$
这给[多步报告 (1)](../blocktilt/adaptive.md#两种窗列)的边缘要求，无需调整内窗去选取小边缘。

在各个内窗的正支撑 $I_l$ 上取 $u_i^2=e_i f_l(i)$，各层平方和一，逐点至多 $C'/s_l^3$。对 $i\in I_l,\ t\in I_k,\ k<l$ 有
$$
   |K(i,f)-1|\le m^{-4},\qquad
   |K(i,t)/e_i-1|+K(i,t)/e_t\le m^{-4},\qquad
   \sum_{q\in I_l}u_q^2 K(i,q)/e_i\lesssim_C1.                    \tag{4}
$$
前两项只须取 $K_m$ 足够大。确实，在所选尺度 $s$ 的固定倍率壳上，普通核与 $g_s$ 可比，一步差至多 $C_C g_s/s$，由[空带乘子](../../continuity/prediction.md#跨空带的微分)取一阶及固定倍率比较。且 $g_{s_l}/g_{s_k}\lesssim s_k/s_l$ 由[六面传播](../../continuity/prediction.md#逐点的尺度比较)。末项用每层的[盒和比较](../twoplane/regular.md#结论)。以上常数独立于跨度。

沿[共同扣除窗](../blocktilt/finefan.md#共同的扣除窗)取 $\gamma=(\log m)/(2m)$，报告权 $c_i^-=\sqrt{n\gamma}\,u_i,\ c_i^+=c_i^-/e_i$，内窗外为零。二者对固定 $m,H$ 一致有界。写
$$
   \Gamma=I+(c^+ K c^-+c^- K c^+)/(2n),\qquad
   T=I-c^+\Gamma^{-1}c^-K/(2n).
$$
在正支撑上用范数 $\max_i |\xi_i|/u_i$，(4) 给
$\Gamma=I+\gamma uu^\top/2+O_C(\gamma)$，余项按此算子范数计。由对称性 $\Gamma\succeq I/2$。秩一反演及 $K(i,f)=1+O(m^{-4})$ 给
$$
         B(i)=((I-T)f)(i)
             =(1+o_m(1))\,\frac{u_i^2}{m e_i}
             =(1+o_m(1))\,f_l(i)/m \quad(i\in I_l).
$$
误差逐点相对一致。还须用[回拉 (5)](../blocktilt/finefan.md#用同一报告拉回扣除窗)
$$
      J=T^{-1}B=\frac{c^+}{2n}
           \left(I+\frac{c^+ K c^-}{2n}\right)^{-1}c^-K f.
$$
确实按 (4)，括号中矩阵距
$(D\xi)_i=\xi_i+(\gamma/2)u_i\sum_{k<l}\sum_{t\in I_k}u_t\xi_t$
至多 $O_C(\gamma)$。$D^{-1}$ 范数至多二，且 $(D^{-1}u)_i/u_i=(1-\gamma/2)^{l-1}\gtrsim m^{-1/4}$。故回拉非负，$J\lesssim_{C,m} F$，$n\|J\|_2^2\lesssim_{C,m,H}1$。

将多步报告用于基准 $F$ 和输入 $f,J$，得 $A(f)=A(Tf+TJ)\ge A(B)-o_j(A(f))$。由 $A$ 系数非负和[二元稳定式的凹性](../blocktilt/finefan.md#逐层读数)，
$$
       A(B)^{1/3}\ge (1-o_m(1))\,m^{-1}\sum_l A(f_l)^{1/3}.
$$
这就证明 (3)。

## 从平均传递到同形

若 (1) 不成立，则有 $\Delta>0$，对每个充分大的固定 $H$，任意靠后都能找到长度 $H$ 内有至少 $\Delta H$ 个违反下标的区间。事实上先取任意长的正比例区间，删去固定前缀，分成长度 $H$ 的整块并弃去余段。

取 $q>1$ 使 $(1+\eta)/q>1+\eta/2$，取 $m$ 使 (3) 的右端严格小于 $(1+\eta/2)^{1/3}$。按间距至少 $K_m$ 从违反下标中顺取至少 $\Delta H/(2K_m)$ 个，分成连续的每组 $m$ 个，末尾不足舍去。若每个后组的每个下标 $j$ 都满足
$$
                  m_j^->q\,\min_{i\text{ 属于前一组}}m_i^- ,
$$
则末组对首组的最小值比至少是 $q$ 的组数减一次幂。这与 $m_j^-/m_i^-\lesssim_{\epsilon,C}L^{\epsilon H}$ 矛盾，先取 $\epsilon$ 充分小再固定 $H$ 充分大。因此有一个 $j$ 和前一整组 $j_l$ 使 $m_{j_l}^+\ge (1+\eta)m_j^-/q$。以该组的极大窗和 $j$ 的极小窗应用 (3)，送 $j\to\infty$ 即矛盾。

最后令 $C=C_0+n,\ \eta=1/n$，对应例外集递增。取递增的门槛 $J_n$，使第 $n$ 份例外集在 $[1,j]$ 内的个数对 $j\ge J_n$ 不超过 $j/n$。在 $[J_n,J_{n+1})$ 删去第 $n$ 份，所得总删除集上密度为零。对保留列上的三枚窗及其非空子集的等权平均应用对角结论，极化得 (2)。
