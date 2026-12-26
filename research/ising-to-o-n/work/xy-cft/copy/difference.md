# 两枚相邻热长的形式误差

**研究推导，待复核。** 本页在[正振子的磁高斯](oscillator.md)所用的单一质量空间中工作。真实质量记为 $H$，参照质量记为 $A$。下列论证只用[重建一次嵌入](../modulus/rebuild.md#同一枚标签的质量谱)的参照一次空间及其[半径谱序](../modulus/rebuild.md#有限传播给整个一次半径谱序)，允许 $A$ 只在较小的闭子空间中稠定。总半径平方 $Q=R^2$ 在该子空间中约化。$0<d<1/4$，记
$$
       w_t=c_A^{-1}e^{-tA}\gamma,\qquad
              c_A=\|e^{-A}\gamma\|>0,\qquad \|w_t\|=t^{-d/2}.
$$

## 结论

在参照一次半径 $R_1$ 上用 $J$ 表等距嵌入，$w_t=Jg_t$。取
$$
       \delta=d/2-Q[w_1],\qquad
       T_t=J R_1^2g_t-Qw_t=(t^2\partial_t+dt-Q)w_t .
$$
则 $\delta\ge0$。有
$$
 \boxed{\quad
      \left\|\psi_t\right\|^2+t A[\psi_t]\le C_d\delta\, t^{-d},
       \qquad
      \psi_t=w_t-2^d e^{-Q/(2t)}w_{2t}.
       \quad}                                                       \tag{1}
$$
特别，若 $H\le K A$ 在参照形式域上成立，$D=H-A$ 以形式与 $e^{-u Q}$ 交换，且有径向高斯的图界
$$
              \sqrt{A[e^{-uQ}v]}
                    \le\sqrt{A[v]}+C\sqrt u\,\|v\| ,
$$
则有
$$
 \boxed{\quad
       |D(v,w_s)|\le C'\sqrt\delta\,s^{-(1+d)/2}
                        \big(\sqrt{A[v]}+s^{-1/2}\|v\|\big)
                       \qquad(s>0).
       \quad}                                                       \tag{2}
$$
常数只依赖 $d,K,C$。若 $v$ 是另一枚热腿且其 $A$ 能量较小，还可交换热参数的长短，见[两热腿的积分比较](critical.md)。

## 一阶误差及其配对

按[一枚温度导数 (4)](oscillator.md#对一枚温度导数的控制)，在任一固定正紧段上有
$$
 \begin{gathered}
         \|T_t\|+\|T'_t\|\le C\sqrt\delta,\\
  |\langle w_s,T_t\rangle|+|\langle w'_s,T_t\rangle|\le C\delta .
                                                                    \tag{3}
 \end{gathered}
$$
第二行由半径差 $\mathcal E$ 的 Cauchy 不等式及该处 $\mathcal E[g_s],\mathcal E[g'_s]\le C\delta$ 得到。说明它们只需参照一次半径谱序。因物理齐性与同阈值谱序，转到对数半径，正半径部分的嵌入为平移不变、保持左半轴支撑的收缩，故给[上半平面的解析收缩向量](../atlas/causal.md#有方向的嵌入)。因此该处证明用的 Schwarz–Pick 上界同样成立。若 $\delta=0$，由同一表示及[零误差的取等](../modulus/rebuild.md#参照高斯必须取等)，有 $T_t=0$ 和 (1)。以下可设 $\delta>0$。

对 $s\in[1/2,2]$ 和 $0\le a\le1/2$，有
$$
    e^{-aQ}w_s=(1+as)^{-d}w_{s/(1+as)}
             +\int_0^a e^{-(a-b)Q}(1+bs)^{-d}T_{s/(1+bs)}\,db .
                                                                    \tag{4}
$$
对 $e^{-(a-b)Q}(1+bs)^{-d}w_{s/(1+bs)}$ 求 $b$ 导数，所得为被积函数的负值。这一步只在 $w_t\in\operatorname{Dom}Q$ 上微分。由 (3)，积分及其对 $s$ 的导数在原范数中均为 $O(\sqrt\delta)$。因此 (3) 第二行在第一槽乘 $e^{-aQ}$ 仍成立。因 $Qw_s=s^2 w'_s+ds w_s-T_s$，还有
$$
           |\langle e^{-aQ}Qw_s,T_t\rangle|\le C\delta .             \tag{5}
$$

## 形式范数中的平方量级

由伸缩，只需 $t=1$。记 $v=w_1,\ z=2^d e^{-Q/2}w_2,\ e=z-v$。由 (4) 得 $\|e\|\le C\sqrt\delta$，并且
$$
          \|\sqrt Q e\|\le C\sqrt\delta .
$$
事实上对积分用 $\|\sqrt Q e^{-uQ}\|\le C u^{-1/2}$，端点可积。由 (3)–(5)，还有
$$
    |\langle v,e\rangle|+
    |\langle Qv,e\rangle|+
    |\langle Av,e\rangle|\le C\delta .
$$
最后一项用 $Av=-w'_1$。特别 $\|z\|^2=1+O(\delta)$。

径向切开式给
$$
       A[z]=2^{2d}\Re\langle A w_2,e^{-Q}w_2\rangle+\tfrac14 Q[z].
$$
这里用 $e^{-R^2/2}$ 的导数，切开系数为导数平方的四分之一。由 $A w_2=(2d w_2-Qw_2-T_2)/4$，含 $Q$ 的两项完全抵消，故
$$
      A[z]=\tfrac d2\|z\|^2-2^{d-2}\Re\langle T_2,e^{-Q/2}z\rangle
            =d/2+O(\delta).
$$
末项配对中把 $z$ 换成 $v$ 的误差为 $O(\delta)$，余项用 (3)–(4)。又 $A[v]=d/2$，所以 $A[e]=A[z]-A[v]-2\Re\langle Av,e\rangle=O(\delta)$。这就是 (1)。径向切开式可在本页作为参照形式的条件，在[轨道积分形式](../modulus/integrable.md#当形式域变小时的乘子和传播)上由逐项切开得到。

## 每次先把高斯移回测试槽

令 $t_j=2^j s$。对任意 $n\ge1$，
$$
 w_s=\sum_{j=0}^{n-1}(t_j/s)^d e^{-(1/s-1/t_j)Q}\psi_{t_j}
                +(t_n/s)^d e^{-(1/s-1/t_n)Q}w_{t_n}.
$$
在 $D(v,\cdot)$ 中逐项将高斯移到 $v$。最后一项至多为
$$
      C (t_n/s)^d\big(\sqrt{A[v]}+s^{-1/2}\|v\|\big)t_n^{-(1+d)/2}
                  \longrightarrow0 .
$$
前面各项有同一上界再乘 $C\sqrt\delta$，由 (1) 得到。求和用 $\sum_j 2^{-j(1-d)/2}<\infty$，即得 (2)。不能先把整条长热轨道送回短时间，再一次估计 $A$ 图误差，那会把长尺度的截断费用也加在误差上。
