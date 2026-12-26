# 强平行场中三次谐波的条件均值只付一次附加维数

**条件推导，待复核。** 在三维 $\beta_\chi$ 自由 XY 取[不可见场](random.md)的假设，沿同一份分离聚点。写
$$
    h=\Delta,\quad y=D_2,\quad a=p-y\in(0,3/2),
    \quad A_l=\sqrt{g_l},\quad
    c_l=\sqrt{k_3(l)},\qquad c_l/c_R\le C(R/l)^p\quad(1\le l\le R).
$$
$Z,Y,T$ 分别用 $A_R,b_R,c_R$，二点单位按轴距一。用 $s,\epsilon$ 表**物理**长度，$0<s\le\epsilon<1$，记 $m=\lfloor sR\rfloor$。对任一位置 $x$，在全格加第一色非负场 $\lambda$，支撑有限，
$$
         0\le\lambda_i\le(m^3 A_m)^{-1},\qquad
        \lambda|_{x+Q_{\lfloor\rho R\rfloor}}=0                       \tag{1}
$$
其中 $\rho>0$ 可任意小，但先固定。令 $L=\lfloor\epsilon R\rfloor$。则
$$
 \boxed{\quad
 \begin{aligned}
   \limsup_R b_R^{-1}
      \sup_{\lambda,\xi}|\langle z_x^2\mid\xi\rangle_\lambda|
                      &\le C s^{-y},\\
   \limsup_R c_R^{-1}
      \sup_{\lambda,\xi}|\langle z_x^3\mid\xi\rangle_\lambda|
                      &\le C s^{-y}\epsilon^{-a}.
 \end{aligned} \quad}                                                \tag{2}
$$
$\xi$ 为 $x+\partial Q_L$ 的任意角度表。常数与 $s,\epsilon,\rho$ 无关。二荷不需要 (1) 的空孔。若仅在自然半径 $s$ 用无场远端界，三荷会有 $s^{-p}$ 的费用；此处大盒只在二荷单位上受强场放大。

## 两类场和一枚普通负腿

平移到 $x=0$。由[外角比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)只须给盒界加趋于无穷的正场 $H$。以下先取有限 $H$，把 $\lambda$ 限于盒内，记 $W=H+\lambda$。在半径 $L/4$ 内，
$$
                      \langle z_i\rangle_W\le C A_m .
                                                                    \tag{3}
$$
按[实际场端配对](../crown.md#正场中的实际配对)把一腿到场分成只保留 $H$ 及只保留 $\lambda$ 两部分上界。分别用[第一荷全正边界](../crown.md)及[齐次磁化](../amplitude/natural.md#去掉对数)。固定 $s,\epsilon$ 后由正规变化控制 $A_{L/2}/A_m$ 的上极限，常数一致。

取小的固定 $\eta$，$r=\lfloor\eta m\rfloor$，置
$$
                 I=\{r e_1,2r e_1,3r e_1\}.
$$
用 $C_W$ 表带场的复磁矩，令 $B=C_W(2x)$。对 $u\in I$ 有
$$
                 C_W(2x-u)\le C b_r A_m+ C A_m B.              \tag{4}
$$
事实上若 $u$ 的腿到场，先抽此路并用 (3)，余下两荷给 $B$。若直接接 $x$，另一 $x$ 腿到场，按该腿到 $H$ 或 $\lambda$ 分别保留相应一种场。到 $H$ 的可放大成完整 $C_H(2x-u)$，用[外部场 (1)](../amplitude/face.md)及 $W_{\lfloor L/2\rfloor}\lesssim A_m$。到 $\lambda$ 的放大成齐次场的相同磁矩，用[齐次场真实端 (1)](../amplitude/planar.md)。其中 $\eta$ 取得充分小，使 $C A_m\le\epsilon_0 A_r$。

这里两条所引界的常数均可在 $\eta$ 充分小时统一。把 $W$ 接到同一自由点，在 $2x$ 与 $x-u$ 的两表间从差方向的 $x$ 出发交换，到场只有一个位置、两种标号，得
$$
          B\, C_W(x-u)\le 2 C_W(x) C_W(2x-u).
$$
分母 $C_W(x-u)\gtrsim A_r^2$ 由 Ginibre 去场。由 (3)、(4) 及 $A_m/A_r\to\eta^h$，此后凡 $\eta$ 充分小都有
$$
                 B\le C b_r,\qquad C_W(2x-u)\le C b_r A_m.         \tag{5}
$$
固定一份 $\eta$ 后用 $b_r/b_R\to(\eta s)^{-y}$ 得 (2) 第一式。

## 三荷和辅助端

对 $J\subset I$ 写 $V(J)=C_W(3x-\sum_{u\in J}u)$，令
$$
                  N_j=A_r^{-j}\max_{\#J=j}V(J),\qquad
                        N=\max_{0\le j\le3}N_j.
$$
则
$$
                      N\le C (N_2+N_3).                            \tag{6}
$$
这里常数同样可对小 $\eta$ 统一。确实取两个不同的 $v,w\in I$，以 $C_W(2x-v-w)\gtrsim b_r A_r^2$ 作分母，见[分离三点](../../embedding/association/harmonic-bridge.md#结论)。在该表与 $V(\varnothing)$ 间从差方向的 $x$ 出发，终点只能是场端，得
$$
      V(\varnothing) C_W(2x-v-w)\le 3B V(\{v,w\}).
$$
与 $V(\{u\})$ 使用同一交换，取 $v,w$ 不同于 $u$，则
$$
       V(\{u\}) C_W(2x-v-w)
         \le 2C_W(2x-u)V(\{v,w\})+B V(I).
$$
用 (5) 即得 (6)。

处理 $N_2,N_3$。若一枚辅助腿直接接场，指定该腿，按实际配对先抽到场的路，余下放宽，除以 $A_r^j$ 后代价至多 $C A_m N/A_r$。否则全部辅助腿都接至 $x$，对 $j=3$ 可以整体去场，所得贡献由[不可见条件](factor.md)为 $o(c_R)$，这里及下文均先固定 $\epsilon,s,\rho,\eta$。

在 $j=2$ 时，记两枚辅助腿为 $u,v$。若 $x$ 处最后一枚腿直接接到 $\lambda$，从各条路的配分比去场，此部分除 $A_r^2$ 前至多为
$$
                 \sum_w \lambda_w C(3x-u-v-w).
$$
由 (1) 的空孔及[不可见的碰撞延拓](crossing.md#碰撞和无穷远)，单个矩一致为 $o(c_R A_R^3)$。因为 $\lambda$ 已限于盒内，$\sum\lambda_w\lesssim_{\epsilon,s} 1/A_R$。故除以 $A_r^2$ 后为 $o(c_R)$。

## 只剩一片场时反射整个近团

剩余一腿直接接到 $H$。把盒界分成有界多片 $S$，直径不超过 $L/100$。按该腿所到的片分类，撤去其它场，包括全部 $\lambda$，并在该片场中放宽实际配对，故只须估计
$$
                        C_{H|_S}(3x-u-v) .
$$
在最大坐标方向距 $x$ 为 $\lfloor L/2\rfloor$ 的整面作反射 $\vartheta$，**两枚辅助腿和 $x$ 同侧**。由[单片混合压强 (2)](../crown.md#一片正场的反射代价)及反射 Cauchy，
$$
       C_{H|_S}(3x-u-v)^2
                 \le C C(3x-3\vartheta x-u-v+\vartheta u+\vartheta v).
$$
右侧为无场矩。除以 $c_R^2 A_R^4$ 取极限，用[全部混合矩分解](factor.md#任意多端的分解)，得到
$$
        B_*(x-\vartheta x)
         \left\langle Y(x)\bar Y(\vartheta x)
          \bar Z(u)\bar Z(v) Z(\vartheta u) Z(\vartheta v)\right\rangle,
       \qquad B_*(x-\vartheta x)\le C\epsilon^{-2a}.
$$
此式内全部点名改指极限物理位置，$B_*$ 是[附加场的二点](random.md#结论)。纯磁矩中六点互距至少固定倍 $\eta s$，分别条件化到半径 $r/10$ 的小盒上，用[第一、二荷边界界](../crown.md)，有上界 $C(\eta s)^{-2y-4h}$。故
$$
        \limsup_R C_{H|_S}(3x-u-v)/(c_R A_r^2)
                             \le C\epsilon^{-a}(\eta s)^{-y}.
$$
合并 (6) 和上述分类，先按 $C\eta^h<1/2$ 固定 $\eta$ 以吸收 $N$，再代此式及 $o(c_R)$ 界，得 (2) 第二式。此步必须保留整团的反射平方，仅对 $x$ 取反射会损失 $(\epsilon/s)^a$。
