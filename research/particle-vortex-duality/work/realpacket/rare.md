# 只用中性真空检验局部换荷的一个障碍

**研究推导，待复核。** 沿用[局部换荷的重叠](detect.md#两种读数)，固定非零整数 $b$。取真实齐次 GG 的可微或指定单侧真空，质量可随 $R$ 留在一段实紧集。对纯单极只假定
$$
                    S_b(r)\le C(R/r)^p S_b(R),\qquad 1\le r\le R .
                                                                    \tag{1}
$$
这里不读任何带四个外荷的核。真空上的中性对偶代数为
$\mathfrak B(D)=\mathfrak A_v(D')'$，由[真实线性热磁网](../lattice/wedgeall.md#真空楔对偶)确定。固定一只小双锥 $D$，再固定一个空间位移 $z$，使 $D$ 和 $D+z$ 严格类空分离。物理读数用 $RD$ 和 $Rz$，平移自同构记为 $\tau$。

## 结论

若沿一列 $a_R(D)\to0$，即 $RD$ 中有界局部升荷与归一热平滑单极的最大重叠消失，则有中性真空投影 $P_R\in\mathfrak B(RD)$ 及固定 $c>0$ 使
$$
           \boxed{\begin{aligned}
                 p_R&=(\Omega,P_R\Omega)\to0,\qquad p_R\ge c S_b(R),\\
       (\Omega,P_R\,\tau_{Rz}(P_R)\Omega)&\ge c\,p_R .
           \end{aligned}}                                          \tag{2}
$$
两枚投影对易，后式表示在一个盒里检出后，另一盒检出**同一事件**的条件概率仍有正下界。位移与盒径之比可预先取任意大，$c$ 允许依赖此比值。

所以在一对固定的类空分离小盒上，若每列真空概率趋零的投影均满足
$$
          \frac{(\Omega,P_R\tau_{Rz}(P_R)\Omega)}{p_R}\to0 ,
                                                                    \tag{3}
$$
则 (1) 就足以得到[有非零重叠的光滑局部换荷](detect.md#两种读数)，并有[压强下界](once.md#结论)和[分离流谱检验](response.md#结论)。这里可以只检查 $p_R\gtrsim S_b(R)$ 的列，且条件须在子列上也成立。此处未证明真实中性真空满足 (3)。固定一份投影后再送距离无穷的聚簇，并不给 (3)。

## 保留一个有限的幅度区间

在 $RD$ 内部严格更小的一盒中，取实时间涂抹单位为 $S=S_b(R)$ 的单极
$$
             A=\int g(u)f(x)S^{-1/2}
                           e^{iuK}\mathcal M_b(Rx)e^{-iuK}\,d^2x\,du ,
                                  \qquad K=RH.
$$
两窗非负、积分一，时间窗 $g$ 取 Gevrey 阶 $1<\beta<2$。按[原实时间构造](charge.md#点场及其闭包)取闭包。存在固定 $c_0,C_0>0$ 使
$$
 \begin{aligned}
          |(A\Omega,\tau_{Rz}(A)\Omega)| &\ge c_0,\\
          \|A\Omega\|+\|A^*\Omega\|&\le C_0,\qquad
                          \|A^*A\Omega\|\le C_0/\sqrt S .
 \end{aligned}                                                      \tag{4}
$$
第一式在两个窗中心的配对为 $S_b(|z|R)/S$，由 (1)、单调性及[对数凸性](once.md#一个与小盒分离的读数)有共同正下界。小窗内两点实时间配对由以 $z$ 为欧氏时间方向的正隙延拓给出，时间差只在横向平移中取虚值。由[谱锥](../mass/addition.md#尖锥常数)和 (1)，内紧集的一阶导数有共同上界。取固定足够小窗即得。第二式前两项以及 $\|e^{c K^{1/\beta}}A\Omega\|\le C$ 用[二点能带和](once.md#一个与小盒分离的读数)。

末项只作粗估计。对 $\sqrt S A^*$ 用[带差分部 (6)](../lattice/real.md#共同的实时间测试域)，在 $K$ 的单位能带 $j,k$ 间至多
$$
             C\exp(C\sqrt{1+j+k}-c|j-k|^{1/\beta}) .
$$
原物理能带上界在能量 $(1+j+k)/R$ 处使用，对质量紧段一致，见[短时板界](charge.md#点场及其闭包)。对输入 $A\Omega$ 有上面的带号衰减，故双和有限。这没有把 $A^*A\Omega$ 的范数当成一致有界。

令 $A=U|A|$，用 $E_i=\mathbf1_{[2^i,2^{i+1})}(|A|)$、$F_i=UE_iU^*$、$A_i=A E_i$，$i\in\mathbb Z$。这些谱投影都中性，在中性扇区属于上述对偶代数，见[中性归属](../lattice/chargefield.md#中性部分)。取 $B$ 为任一固定大常数，再令
$$
                     2^J\le B/\sqrt S<2^{J+1}.
$$
由 (4) 的最后一项，去掉左向量中 $i>J$ 的谱段，误差范数至多 $C_0/B$。对 $i<m$ 的全部谱段，合成的左算子范数至多 $2^m$。固定 $m$ 时它与右向量的配对趋零，按[小重叠消失 (3)–(4)](detect.md#小重叠产生投影)，那里允许测试端的任意固定平移。故可先选 $B$ 使误差配对小于 $c_0/4$，再取 $m=m_R\to\infty$ 足够慢，使
$$
         \left|\sum_{m\le i\le J}
                      (A_i\Omega,\tau_{Rz}(A)\Omega)\right|
                                                          \ge c_0/2 .
                                                                    \tag{5}
$$
若区间为空，所述消失假设已与 (4) 矛盾。

## 两端模长的同时读数

以 $\omega$ 表真空期望，$X'=\tau_{Rz}(X)$。写 $q_i=\omega(E_i)$、$p_i=\omega(F_i)$，则
$$
               \sum_i 4^i(q_i+p_i)\le C_0^2 .
$$
每份 $A_i$ 把 $E_i$ 送入 $F_i$，范数至多 $2^{i+1}$。两盒的有界场元[强交换](../lattice/wedgeall.md#结论)，因而 $A_i^* A_j'$ 的输入支撑在 $F_i E_j'$，输出支撑在 $E_i F_j'$。得到
$$
     |(A_i\Omega,A_j'\Omega)|
            \le 4\,2^{i+j}
                      \sqrt{\omega(F_i E_j')\,\omega(E_i F_j')}.
                                                                    \tag{6}
$$
当 $i>j+l$ 时，用 $\omega(F_i E_j')\le p_i$、$\omega(E_i F_j')\le q_i$；当 $j>i+l$ 时用另一端。两部分对所有 $i,j$ 的总和至多 $C C_0^2 2^{-l}$。固定 $l$ 充分大后，由 (5)，
$$
      \sum_{\substack{m\le i\le J\\|j-i|\le l}}
             4^i\big(\omega(F_i E_j')+\omega(E_i F_j')\big)
                                                           \ge c_1>0.
                                                                    \tag{7}
$$
这里的无穷展开合法，因为两端模长各自正交，且 (6) 的远段界和近段的加权和界都绝对可和。

令 $L_i$ 为 $|j-i|\le l$ 的 $E_j,F_j$ 之和除以 $2(2l+1)$，则 $0\le L_i\le1$。不同盒对易，(7) 蕴涵
$$
           \sum_{m\le i\le J}4^i\omega(L_i L_i')\ge c_2,\qquad
           \sum_i4^i\omega(L_i)\le C_2 .
$$
先丢掉 $\omega(L_i)<\varepsilon S$ 的指标，第一和损失至多
$C\varepsilon S\,4^J\le C\varepsilon B^2$。固定 $\varepsilon>0$ 足够小，剩下至少一个 $i$ 满足
$$
              c_3\,\omega(L_i)\le\omega(L_i L_i'),\qquad
             \varepsilon S\le\omega(L_i)\le C_2\,4^{-m}\to0 .
$$
取 $P_R=\mathbf1_{(c_3/4,1]}(L_i)$。由不同盒对易，
$\omega(L_i L_i')\le\omega(P_R P_R')+(c_3/2)\omega(L_i)$，而
$\omega(P_R)\le4\omega(L_i)/c_3$，得 (2)。
