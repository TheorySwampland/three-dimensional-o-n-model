# 近乎定长的磁窗给任意弱端的真实时间损失

**有限图推导，待复核。** 沿用[近乎定长的磁窗](rigid.md)，此处限定为零场铁磁 XY 图列，初始实际平方半径记作 $a$。仍只假设该页 (1)，即 $W=z_F,\ Q=\sum_i v_i z_i^2$ 满足
$$
             \langle |W|^2\rangle,\quad
             \langle |W|^4\rangle,\quad
             \langle Q\bar W^2\rangle,\quad
             \langle |Q|^2\rangle \longrightarrow1 .
$$
记 $G_{ij}=\langle z_i\bar z_j\rangle$，$V(f,h)=f^{\mathsf T}G h$，$P_i(h)=V(i,h)$。$T_v$ 为该页的一访映射，$u=2T_v F$。

## 结论

设 $U=F+u$。也可在此窗上再加非负窗，只要求
$$
          V(U,U)\le C,\qquad
          \|U-r(U) F\|_V\to0,\qquad r(h)=V(h,F).
$$
基本选择由[定长磁窗 (2)](rigid.md#结论)满足。可以只按初图选定点集 $R$，使得
$$
                     r(U\mathbf1_{R^c})\to0 .
$$
设 $Z=U\mathbf1_R$。给定任意固定 $b>0$，以下对所有 $0\le h\le Z,\ r(h)\ge b$ 及任意非负弱端 $w$ 同时成立。图列中从充分大处起，
$$
  \boxed{\begin{aligned}
      &V(w,h)\asymp_{b,C} V(w,Z),\\
      &\int(1-e^{-t v T^\gamma})\,d\mu_{w,h}
                 \ge c_{b,C}\min(t,1)V(w,h)\qquad(t\ge0).
  \end{aligned}}                                                      \tag{1}
$$
这里 $\mu$ 是[普通桥](../traceaxis/active.md#普通链的绝对时间)，$T^\gamma$ 是其真实时间表。特别有
$\mu_{w,h}\{v T^\gamma\ge c_{b,C}/2\}\ge(c_{b,C}/2)V(w,h)$。可取 $h=F\mathbf1_R$。也能取[逐点下解 (3)](rigid.md#结论)的一枚 $f\le u\mathbf1_R$，在该页最后的迭代中把上障碍换成 $u\mathbf1_R$ 即可。

证明先将所需普通终点各行的分布修到接近同一概率，再在加势的删圈过程上逐份使用一访下界。所有常数只需由 (1) 前的矩条件及 $b,C$ 控制。既不要求 $V(w,h)$ 有固定正底，也不限制 $w$ 的磁范数。

## 一张普通核的绝对误差

置 $p_i=P_i(F)$。有
$$
                \boxed{\quad
                 \sum_{i,j}U_i U_j\,|G_{ij}-p_i p_j|\to0 .
                 \quad}                                               \tag{2}
$$
对固定 $s>0$ 加场 $s\Re W$，记 $m_i=\langle z_i\rangle_s,\ G^s_{ij}=\langle z_i\bar z_j\rangle_s$。由角度 Ginibre，
$$
               G^s_{ij}\ge G_{ij},\qquad G^s_{ij}\ge m_i m_j .
$$
第一式用余弦随场不减，第二式用两个余弦的协方差非负及两个正弦的乘积期望非负，也可直接用[独立荷源](rigid.md#在实场下比较两种横向读数)的异号 Rayleigh。由[角平均 (7)](rigid.md#固定实场时的两个加权近似)，
$$
        \sum_{ij} U_i U_j(G^s_{ij}-G_{ij})\to0,\qquad
        \sum_i U_i |m_i-c_1(s)p_i|\to0 .
$$
前式取荷零的 $|z_U|^2$，后式按差的符号取子窗。故
$$
      \sum_{ij}U_i U_j\,(c_1(s)^2p_i p_j-G_{ij})_+\to0 .
$$
先送图列，再令 $s\to\infty$，有 $c_1(s)\to1$。又 $V(U,U)-r(U)^2\to0$，给出 (2)。特别地，对任何 $0\le h\le U$，
$$
            \|h-r(h) F\|_V=o(1),\qquad
      \sum_i v_i\,|2 B_i(h,h)-2 r(h)^2 B_i(F,F)|=o(1).            \tag{3}
$$
第一式展开平方用 (2)，第二式同[逐点下解 (11)](rigid.md#留下一个逐点下解)，根据差的符号取子集即可。这里及下文的一致性允许窗、子集、弱端随图改变。

## 普通行与任意弱端

由 (2) 可取趋零的 $\eta>0$，使
$$
 R=\left\{i:p_i>0,\ \sum_j U_j |G_{ij}-p_i p_j|
                                          \le\eta p_i\right\}
                 \quad\text{满足}\quad r(U\mathbf1_{R^c})=o(1).
$$
故 $i\in R,\ 0\le h\le U$ 时有 $|P_i(h)/p_i-r(h)|\le\eta$。取 $C_0$ 固定充分大，则 $P_i(Z)\le C_0 p_i$ 于 $R$。

以下 $q\le a$ 是任一逐点减小的平面平方半径，给各读数加上标或下标 $q$。对任意 $0\le d,l\le Z$ 及 $w\ge0$ 有
$$
 \left(\sum_{i\in R} d_i V_q(w,i)\frac{P_i^q(l)}{p_i}\right)^2
       \le 4 C_0 V_q(w,l)
                  \sum_{i\in R}d_i V_q(w,i)\frac{P_i^q(d)}{p_i}.
                                                                    \tag{4}
$$
这是[双副本的行估计 (3)](row.md#双副本给终端集的限制)的带权形式。在 $q$ 图上双副本开迹由 $w$ 到 $l$，按访问指示乘 $q_i d_i/p_i$ 求和。一访的未归一均值是左侧开根项，二访上界为
$$
          4\sum_{ij} d_i d_j
                   \frac{V_q(w,i)G^q_{ij} P_j^q(l)}{p_i p_j}.
$$
由 Ginibre，$P_j^q(l)\le P_j(Z)\le C_0 p_j$。因此 Cauchy 给 (4)。这里的开迹只用于证明端点的代数比较，不用于加势。

在 $q=a$ 取 $d=Z,\ l=h,\ r(h)\ge b$，得 (1) 第一行。反过来取 $l=Z$，此处只用 $r(Z)\ge1$ 对充分大的图成立。约去 $V(w,d)$，即有
$$
                  V(w,d)\le C_1 (r(d)+\eta)V(w,Z)
                               \quad(0\le d\le Z).                    \tag{5}
$$
当 $V(w,d)=0$ 时同样成立。

## 删圈后仍有大的方向

用[两根轴同时加势的删圈](../replica/packet.md#每一层的确切质量)得到时刻 $t$ 的图 $q=q_t$，即按 $v_i\,d\mu_{ii}^{q_t}$ 的速率抽取根闭迹并扣实际时间。定义
$$
  \Delta_1=V(Z,Z)-V_q(Z,Z),\qquad
  \Delta_2=B_v(h,h)-B_v^q(h,h).
$$
对每个初图上选定的 $h$，这两项逐份非负，由条件角图的 Ginibre。对 $h\le Z$ 及 $0<t\le1$ 一致有
$$
         \mathbb E \Delta_1\le C t,\qquad
         \mathbb E\Delta_2\le C t^{1/3}.                            \tag{6}
$$
第一式由删圈恒等式给 $\mathbb E\Delta_1\le t B_v(Z,Z)$，后者系数由磁四阶和二荷二阶一致上控。第二式为
$$
         \mathbb E\Delta_2
             =\int b_\gamma(1-e^{-t b_\gamma})\,d\mu_{h,h},
                              \qquad b_\gamma=v T^\gamma .
$$
由[混合桥的截断 (4)](../replica/orthogonal.md#混合桥的时间不会丢到大值)，$\int(b_\gamma-L)_+\,d\mu_{h,h}\le C L^{-1/2}$，只需 $\langle|Q|^2\rangle,\ V(h,h)$ 的上界。在 $b_\gamma\le2L$ 部分用 $2t L B_v(h,h)$，其余至多 $2 C L^{-1/2}$，取 $L=t^{-2/3}$。

令
$$
       E_q=\{i\in R: v_i B_i^q(h,h)\ge b^2 u_i p_i/4\},\qquad
       l=u\mathbf1_{E_q}.
$$
由 $2v_i B_i(F,F)=u_i p_i$、(3) 及删圈后的一访逐点不增，
$$
            (b^2/4)\,r(u\mathbf1_{R\setminus E_q})
                                         \le \Delta_2+o(1).
$$
故若 $\Delta_2$ 小于按 $b$ 选取的一固定正数，则 $r(l)\ge1/2$，因为 $r(u)\to1$。且在 $E_q$ 上由 $P_i^q(h)\le C_0 p_i$ 有
$$
              T_v^q h\ge \frac{b^2}{4C_0}l
$$
逐点成立，零分母且 $l_i>0$ 不合 $E_q$ 的定义。

再置
$$
            D_q=\{i\in R:P_i(Z)-P_i^q(Z)\le p_i/8\},\qquad
            d=h\mathbf1_{D_q}.
$$
则 $r(h-d)\le 8\Delta_1$，由 (5)、(1) 第一行及角度单调性，
$$
         V_q(w,d)\ge V_q(w,h)-C_b(\Delta_1+\eta)V(w,h).
$$
当 $r(l)\ge1/2$ 时，在 $D_q$ 有
$$
          P_i^q(l)\ge P_i(l)-(P_i(Z)-P_i^q(Z))
                         \ge (1/2-\eta-1/8)p_i\ge p_i/4 .
$$
这是因为 $Z-l\ge0$。在 (4) 中用刚选出的 $d,l$，得 $V_q(w,l)\ge c V_q(w,d)$。按[核上符号](circuit.md#非线性映射)，
$$
       2 B_v^q(w,h)\ge V_q(w,T_v^q h)\ge c_b V_q(w,d).
$$
若 $\Delta_2$ 超过上述门槛，只需用 $B_v^q(w,h)\ge0$ 和 $V_q(w,h)\le V(w,h)$。

## 读回势损失

记 $A(t)=\mathbb E V_{q_t}(w,h)=\int e^{-t v T^\gamma}\,d\mu_{w,h}$。由删圈的一访恒等式、以上逐份估计与 (6)，
$$
        -A'(t)=\mathbb E B_v^{q_t}(w,h)
          \ge c_b\left[A(t)- C_b\left(\eta+t^{1/3}\right)A(0)\right].
$$
取 $t_0\in(0,1)$ 充分小且图充分大，则方括号中的扣量至多 $A(0)/4$ 于 $0\le t\le t_0$。若 $A(t)\ge A(0)/2$，在 $[0,t]$ 上积分就给 $A(0)-A(t)\ge c_b t A(0)/4$。若更小则已有固定比例的损失。由单调性延至一切 $t$ 得 (1)。

## 同一个集合适用于逐点夹住的全部图

若给定 $a_-\le a_+$，在两端图上均有本页开头的四个矩趋于一，则存在一份只按这两端选择的 $R_*$，使
$$
                V_+(F\mathbf1_{R_*^c},F)\to0 .
$$
对任何 $a_-\le a\le a_+$，(1) 的两式可同时用于 $Z_*=F\mathbf1_{R_*}$ 及 $0\le h\le Z_*$，下界条件统一取 $V_+(h,F)\ge b$。同样可将 $F$ 在 $Z_*$ 的定义中换成预定的 $U_*\ge F$，只要 $V_+(U_*,U_*)\le C$，且两端都满足 $\|U_*-r_\pm(U_*)F\|_{V_\pm}\to0$ 及 $r_+(U_*)-r_-(U_*)\to0$，其中 $r_\pm(h)=V_\pm(h,F)$。这时要求 $r_+(U_*\mathbf1_{R_*^c})\to0$。

确实按 $U_*$ 在较大图做 (2) 和行修剪。由于
$$
       \sum_i U_{*,i}\big[P_i^+(U_*)-P_i^-(U_*)\big]
                        =V_+(U_*,U_*)-V_-(U_*,U_*)=o(1),
$$
可多删 $r_+$ 质量 $o(1)$，使在剩余 $R_*$ 上
$$
          \left|P_i^a(h)/P_i^+(F)-r_+(h)\right|=o(1)
             \quad(0\le h\le U_*,\ a_-\le a\le a_+)
$$
一致成立。因此用分母 $P_i^+(F)$ 在每张中间图上直接做 (4)–(5)，得到 (1) 第一行和
$$
      V_a(w,d)\le C'(r_+(d)+o(1))V_a(w,Z_*)\qquad(0\le d\le Z_*).
$$
对任一中间图列，四个矩由角度单调性仍趋于一，$r_a(h)=r_+(h)+o(1)$ 于 $0\le h\le U_*$，且 $U_*$ 的磁范数近似也保留。用已证的单图结论于 $U=U_*+2 T_v^a F$，取得该图自己的 $R$。把 $h$ 暂换成 $h'=h\mathbf1_R$，则 $r_a(h-h')=o(1)$，故 $r_+(h-h')=o(1)$。由上式与第一行，$V_a(w,h')\ge(1-o(1))V_a(w,h)$，而 $r_a(h')\ge b/2$。在 $h'$ 上应用单图 (1) 的第二行，势损失随终窗逐点不减，得到 $h$ 的同一结论。若一致性失败可取相应中间图列即得矛盾。

这里的删点按普通二点质量支付。尚未给出未删整窗上的任意弱端比较，也未得到随剂量趋大而保留率趋零的界。
